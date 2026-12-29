import ast
from html.parser import HTMLParser
import re
import shutil
import subprocess

import sqlparse
from sqlparse.exceptions import SQLParseError


MAX_CODE_LENGTH = 20000
# Node starts slowly on Render's small free instance.
NODE_TIMEOUT_SECONDS = 10
# Only comments count: "pass", "todo" and similar words are valid in real code.
PLACEHOLDER_PATTERN = re.compile(
    r'(?:#|//|/\*|<!--|--)\s*(?-i:TODO|FIXME)\b|write your (?:solution|code)|your code here',
    re.IGNORECASE,
)
HTML_VOID_ELEMENTS = {
    'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
    'meta', 'param', 'source', 'track', 'wbr',
}


class _MarkupValidator(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        if tag not in HTML_VOID_ELEMENTS:
            self.stack.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        return

    def handle_endtag(self, tag):
        if tag in HTML_VOID_ELEMENTS:
            self.errors.append(f'Line {self.getpos()[0]}: <{tag}> is a void element and must not have a closing tag.')
        elif not self.stack:
            self.errors.append(f'Line {self.getpos()[0]}: unexpected </{tag}>.')
        elif self.stack[-1][0] != tag:
            expected = self.stack[-1][0]
            self.errors.append(f'Line {self.getpos()[0]}: </{tag}> does not match the open <{expected}> tag.')
        else:
            self.stack.pop()


def _check_html(code):
    parser = _MarkupValidator()
    try:
        parser.feed(code)
        parser.close()
    except ValueError as error:
        return f'HTML parse error: {error}'
    if parser.errors:
        return parser.errors[0]
    if parser.stack:
        tag, line = parser.stack[-1]
        return f'Line {line}: <{tag}> is not closed.'
    if not re.search(r'<[a-zA-Z][\w:-]*(?:\s|>|/)', code):
        return 'No HTML elements found. Add a valid element such as <main> or <p>.'
    return None


def _strip_css_text(code):
    """Blank out comments, strings and url() bodies in one pass.

    Returns (clean_code, error). Newlines are kept so line numbers stay right.
    """
    clean = []
    position = 0
    while position < len(code):
        character = code[position]
        if code.startswith('/*', position):
            end = code.find('*/', position + 2)
            end = end + 2 if end != -1 else -1
            label, blank = 'comment', ' '
        elif character in '"\'':
            end = position + 1
            while end < len(code) and code[end] not in (character, '\n'):
                end += 2 if code[end] == '\\' else 1
            end = end + 1 if end < len(code) and code[end] == character else -1
            label, blank = 'string', '""'
        elif re.match(r'url\(\s*+[^\s"\']', code[position:position + 40], re.IGNORECASE):
            end = code.find(')', position)
            end = end + 1 if end != -1 else -1
            label, blank = 'url()', 'url()'
        else:
            clean.append(character)
            position += 1
            continue

        if end == -1:
            line_number = code.count('\n', 0, position) + 1
            return '', f'Line {line_number}: this {label} is not closed.'
        clean.append(blank + '\n' * code.count('\n', position, end))
        position = end
    return ''.join(clean), None


def _check_css_brackets(clean):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for line_number, line in enumerate(clean.split('\n'), start=1):
        for character in line:
            if character in '([{':
                stack.append((character, line_number))
            elif character in ')]}':
                if not stack or stack[-1][0] != pairs[character]:
                    return f'Line {line_number}: unexpected "{character}". Check your CSS brackets.'
                stack.pop()
    if stack:
        character, line_number = stack[-1]
        return f'Line {line_number}: "{character}" is not closed.'
    return None


def _check_css_declaration(selector, declaration):
    declaration = declaration.strip()
    if not declaration or declaration.startswith('@'):
        return None
    if ':' not in declaration:
        return f'Invalid CSS declaration in "{selector}": expected property: value;'
    prop, value = declaration.split(':', 1)
    if not re.fullmatch(r'--[\w-]+|-?[_a-zA-Z][\w-]*', prop.strip()):
        return f'Invalid CSS property name: "{prop.strip()}".'
    if not value.strip():
        return f'CSS property "{prop.strip()}" is missing a value.'
    return None


def _check_css(code):
    clean, error = _strip_css_text(code)
    error = error or _check_css_brackets(clean)
    if error:
        return error

    selectors = []
    found_rule = False
    start = 0
    for match in re.finditer(r'[{};]', clean):
        text = clean[start:match.start()]
        start = match.end()
        if match.group() == '{':
            if not text.strip():
                return 'A CSS declaration block is missing its selector.'
            selectors.append(text.strip())
            found_rule = True
            continue
        if selectors:
            error = _check_css_declaration(selectors[-1], text)
            if error:
                return error
        if match.group() == '}':
            selectors.pop()
    if not found_rule:
        return 'No CSS rule found. Add a selector followed by a declaration block.'
    return None


def _node_syntax_error(node, code, *options):
    result = subprocess.run(
        [node, '--check', *options, '-'],
        input=code,
        capture_output=True,
        text=True,
        encoding='utf-8',
        errors='replace',
        timeout=NODE_TIMEOUT_SECONDS,
        check=False,
    )
    if not result.returncode:
        return None
    diagnostic = (result.stderr or result.stdout).strip().splitlines()
    syntax_line = next(
        (index for index, line in enumerate(diagnostic) if 'SyntaxError:' in line),
        None,
    )
    if syntax_line is not None:
        return '\n'.join(diagnostic[:syntax_line + 1])
    return '\n'.join(diagnostic[:5]) or 'JavaScript syntax error.'


def _check_javascript(code):
    node = shutil.which('node')
    if not node:
        return 'JavaScript syntax checking is unavailable because Node.js is not installed.'
    try:
        error = _node_syntax_error(node, code)
        if error and re.search(r'\b(?:import|export|await)\b', code):
            # These keywords are only valid at the top level of a module.
            error = _node_syntax_error(node, code, '--input-type=module')
        return error
    except subprocess.TimeoutExpired:
        return 'JavaScript syntax check timed out. Shorten the submitted code and try again.'


def _check_sql(code):
    try:
        statements = [statement for statement in sqlparse.parse(code) if str(statement).strip()]
    except (SQLParseError, RecursionError):
        return 'This SQL is too long or too deeply nested to check.'
    if len(statements) != 1:
        return 'Submit one SQL statement at a time.'
    tokens = [
        token
        for token in statements[0].flatten()
        if not token.is_whitespace and token.ttype not in sqlparse.tokens.Comment
    ]
    if not tokens:
        return 'Enter a SQL query.'
    first_word = tokens[0].value.upper()
    if first_word not in {'SELECT', 'WITH'}:
        return 'Only read-only SELECT or WITH queries are checked here; database-changing SQL is disabled.'
    words = [token.value.upper() for token in tokens if token.ttype in sqlparse.tokens.Keyword]
    if 'SELECT' not in words:
        return 'A WITH query must contain a SELECT statement.'
    if re.search(r'\bSELECT\s+(?:FROM|WHERE|GROUP|ORDER|LIMIT)\b|\bWHERE\s*(?:;|$)', code, re.IGNORECASE):
        return 'SQL query is incomplete. Check the SELECT list and WHERE condition.'
    depth = 0
    for token in tokens:
        if token.value == '(':
            depth += 1
        elif token.value == ')':
            depth -= 1
            if depth < 0:
                return 'Unexpected closing parenthesis in SQL query.'
    if depth:
        return 'SQL query has an unclosed parenthesis.'
    return None


def validate_submission(language, code):
    """Check submitted source without executing untrusted code."""
    code = code.strip()
    if not code:
        return {'status': 'Code required', 'error': 'Write your solution before checking it.'}
    if len(code) > MAX_CODE_LENGTH:
        return {'status': 'Code too long', 'error': 'Keep submissions under 20,000 characters.'}
    if PLACEHOLDER_PATTERN.search(code):
        return {
            'status': 'Incomplete solution',
            'error': 'Replace the starter placeholder with a complete solution before checking it.',
        }

    language = language.casefold()
    error = None
    if language in {'python', 'django'}:
        try:
            ast.parse(code)
        except SyntaxError as syntax_error:
            location = f'Line {syntax_error.lineno}, column {syntax_error.offset}: '
            error = location + (syntax_error.msg or 'invalid Python syntax')
        except (MemoryError, RecursionError, ValueError):
            error = 'This code is too deeply nested to check.'
    elif language == 'javascript':
        error = _check_javascript(code)
    elif language == 'html':
        error = _check_html(code)
    elif language == 'css':
        error = _check_css(code)
    elif language == 'mysql':
        error = _check_sql(code)
    else:
        error = f'No code checker is configured for {language}.'

    if error:
        return {'status': 'Syntax error', 'error': error}
    return {
        'status': 'Syntax looks valid',
        'error': None,
        'message': 'Syntax check passed. Code is not executed here, so test the logic with the expected cases.',
    }
