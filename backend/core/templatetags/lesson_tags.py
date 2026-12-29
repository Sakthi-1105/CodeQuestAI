import re

from django import template
from django.utils.html import conditional_escape, format_html, format_html_join


register = template.Library()


@register.filter
def highlight_topic(value, topic):
    text = str(value or '')
    topic_text = str(topic or '')
    if not text or not topic_text:
        return conditional_escape(text)

    pattern = re.compile(re.escape(topic_text), re.IGNORECASE)
    pieces = []
    position = 0
    for match in pattern.finditer(text):
        pieces.append(conditional_escape(text[position:match.start()]))
        pieces.append(
            format_html(
                '<strong class="lesson-highlight">{}</strong>',
                match.group(),
            )
        )
        position = match.end()
    pieces.append(conditional_escape(text[position:]))
    return format_html_join('', '{}', ((piece,) for piece in pieces))
