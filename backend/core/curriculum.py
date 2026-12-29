CURRICULUM = {
    'python': {
        'Beginner': [
            ('Python setup and your first program', 'Run a Python file and understand how statements are executed.', 'print("Hello, CodeQuest!")\nprint("I am learning Python.")', 'Print your name and one goal on separate lines.'),
            ('Variables and basic data types', 'Store information in variables and work with strings, integers, floats and booleans.', 'name = "Maya"\nage = 18\nis_learning = True\nprint(f"{name} is {age}: {is_learning}")', 'Create variables for a product name, price and in-stock status, then print them.'),
            ('Input, conversion and arithmetic', 'Read user input, convert it to numbers and calculate a result.', 'first = int(input("First number: "))\nsecond = int(input("Second number: "))\nprint("Total:", first + second)', 'Ask for the width and height of a rectangle and print its area.'),
            ('Conditions and decisions', 'Use if, elif and else to choose what your program does.', 'score = 72\nif score >= 80:\n    print("Great work")\nelif score >= 50:\n    print("Passed")\nelse:\n    print("Try again")', 'Read a number and report whether it is positive, negative or zero.'),
            ('Loops and repeated work', 'Repeat work with for and while loops and understand range.', 'for number in range(1, 6):\n    print(number, "squared is", number ** 2)', 'Print the multiplication table for a number from 1 through 10.'),
            ('Functions and reusable code', 'Define functions, pass arguments and return results.', 'def rectangle_area(width, height):\n    return width * height\n\nprint(rectangle_area(4, 3))', 'Write a function that accepts a name and returns a greeting.'),
        ],
        'Intermediate': [
            ('Lists and sequence operations', 'Create, update and iterate over lists while using useful sequence operations.', 'scores = [72, 91, 84]\nscores.append(88)\nprint(sorted(scores))\nprint(scores[0:2])', 'Write a function that returns the largest value in a list.'),
            ('Dictionaries and structured data', 'Represent related values with dictionaries and safely access keys.', 'student = {"name": "Maya", "score": 91}\nstudent["passed"] = student["score"] >= 50\nprint(student.get("name"))', 'Store three products and prices, then calculate the total price.'),
            ('Comprehensions and clean iteration', 'Transform and filter collections with readable comprehensions.', 'numbers = [1, 2, 3, 4, 5, 6]\nsquares = [n * n for n in numbers if n % 2 == 0]\nprint(squares)', 'Create a list of lowercase words longer than five characters.'),
            ('Errors and exception handling', 'Anticipate invalid input and handle expected exceptions without hiding bugs.', 'try:\n    quantity = int(input("Quantity: "))\nexcept ValueError:\n    print("Enter a whole number.")\nelse:\n    print("Quantity:", quantity)', 'Safely divide two user-provided numbers and handle division by zero.'),
            ('Files and context managers', 'Read and write text files safely using the with statement.', 'with open("notes.txt", "w", encoding="utf-8") as file:\n    file.write("Practice every day.")\n\nwith open("notes.txt", encoding="utf-8") as file:\n    print(file.read())', 'Write three task names to a file and read them back.'),
            ('Classes and object-oriented design', 'Create classes that combine data and behavior, and initialize objects.', 'class BankAccount:\n    def __init__(self, owner, balance=0):\n        self.owner = owner\n        self.balance = balance\n\n    def deposit(self, amount):\n        self.balance += amount', 'Add a method that withdraws money only when the balance is sufficient.'),
        ],
        'Advanced': [
            ('Decorators and function behavior', 'Wrap a function to add reusable behavior while preserving its interface.', 'from functools import wraps\n\ndef announce(func):\n    @wraps(func)\n    def wrapper(*args, **kwargs):\n        print("Starting")\n        return func(*args, **kwargs)\n    return wrapper', 'Create a decorator that prints how long a function took to run.'),
            ('Generators and lazy iteration', 'Produce values on demand to process large sequences efficiently.', 'def batches(items, size):\n    for start in range(0, len(items), size):\n        yield items[start:start + size]\n\nfor batch in batches(list(range(7)), 3):\n    print(batch)', 'Write a generator that yields even numbers up to a limit.'),
            ('Context managers and resource safety', 'Use context managers to guarantee cleanup when work succeeds or fails.', 'from contextlib import contextmanager\n\n@contextmanager\ndef managed_message():\n    print("Open")\n    try:\n        yield\n    finally:\n        print("Close")', 'Use a context manager around a section that temporarily changes a setting.'),
            ('Dataclasses, typing and clear contracts', 'Model structured data and document expected types for safer code.', 'from dataclasses import dataclass\n\n@dataclass\nclass Product:\n    name: str\n    price: float\n    quantity: int = 0\n\n    def total(self) -> float:\n        return self.price * self.quantity', 'Add validation so a product cannot have a negative price or quantity.'),
            ('Asyncio and concurrent tasks', 'Run independent I/O-bound tasks concurrently with async and await.', 'import asyncio\n\nasync def fetch_label(label):\n    await asyncio.sleep(0.1)\n    return f"Loaded {label}"\n\nasync def main():\n    print(await asyncio.gather(fetch_label("A"), fetch_label("B")))\n\nasyncio.run(main())', 'Create two async tasks and collect both results with gather.'),
            ('Testing, debugging and maintainable modules', 'Separate application code from tests and verify behavior with assertions.', 'def clamp(value, low, high):\n    return max(low, min(value, high))\n\nassert clamp(12, 0, 10) == 10\nassert clamp(-2, 0, 10) == 0', 'Add tests for normal values and both boundary cases of a function you wrote.'),
        ],
    },
    'html': {
        'Beginner': [
            ('HTML document structure', 'Build a valid page with a doctype, head metadata and body content.', '<!doctype html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <title>My first page</title>\n</head>\n<body>\n  <h1>Hello, web!</h1>\n</body>\n</html>', 'Create a page with a title, a main heading and one paragraph.'),
            ('Headings, paragraphs and text meaning', 'Choose headings and text elements that describe the meaning of your content.', '<main>\n  <h1>My learning journal</h1>\n  <p>Today I built my first web page.</p>\n  <h2>What I learned</h2>\n  <p>HTML gives content its structure.</p>\n</main>', 'Write a short article with one h1, two h2 headings and paragraphs.'),
            ('Links and images', 'Connect pages with links and provide useful alternative text for images.', '<a href="https://example.com">Visit the learning site</a>\n<img src="mountain.jpg" alt="A trail leading up a green mountain">', 'Add a link to a second page and an image with descriptive alt text.'),
            ('Lists and tables', 'Present grouped items as lists and structured tabular information as a table.', '<ul>\n  <li>Plan</li>\n  <li>Practice</li>\n</ul>\n<table>\n  <tr><th>Topic</th><th>Status</th></tr>\n  <tr><td>HTML</td><td>Started</td></tr>\n</table>', 'Make a list of three goals and a table with two course rows.'),
            ('Forms and input labels', 'Collect user information with form controls and labels associated by id.', '<form>\n  <label for="email">Email address</label>\n  <input id="email" name="email" type="email" required>\n  <button type="submit">Join</button>\n</form>', 'Create a signup form with name, email and a submit button.'),
        ],
        'Intermediate': [
            ('Semantic page landmarks', 'Organize a page with header, nav, main, section, article and footer landmarks.', '<header><h1>Garden Notes</h1></header>\n<nav aria-label="Main"><a href="#plants">Plants</a></nav>\n<main><article id="plants"><h2>Herbs</h2><p>Easy to grow at home.</p></article></main>\n<footer>Updated 2026</footer>', 'Structure a blog page with a header, navigation, two articles and a footer.'),
            ('Accessible forms and validation', 'Use labels, fieldsets, helpful hints and native validation for inclusive forms.', '<fieldset>\n  <legend>Contact details</legend>\n  <label for="phone">Phone</label>\n  <input id="phone" name="phone" type="tel" aria-describedby="phone-help">\n  <small id="phone-help">Include your area code.</small>\n</fieldset>', 'Add a required password field with a hint and a grouped preferences section.'),
            ('Input Types', 'Choose HTML input types that match the information being collected and provide useful browser validation.', '<form>\n  <label for="email">Email</label>\n  <input id="email" name="email" type="email" required>\n  <label for="age">Age</label>\n  <input id="age" name="age" type="number" min="13" max="120">\n  <button type="submit">Continue</button>\n</form>', 'Build a labeled form that uses email, password, date, checkbox and radio input types.'),
            ('Audio, video and captions', 'Embed media with controls and make audio-visual content accessible.', '<video controls width="480" poster="preview.jpg">\n  <source src="lesson.mp4" type="video/mp4">\n  <track kind="captions" src="lesson-en.vtt" srclang="en" label="English">\n  Your browser does not support video.\n</video>', 'Add a video with controls, captions and fallback text.'),
            ('Metadata and search-friendly pages', 'Provide page description, viewport and social sharing metadata in the head.', '<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n  <meta name="description" content="Simple lessons for growing herbs.">\n  <title>Herb garden guide</title>\n</head>', 'Add a unique title, description and viewport metadata to an article page.'),
            ('Responsive images and figures', 'Serve appropriate image sources and pair images with meaningful captions.', '<figure>\n  <picture>\n    <source media="(max-width: 600px)" srcset="garden-small.jpg">\n    <img src="garden-large.jpg" alt="Raised beds filled with vegetables">\n  </picture>\n  <figcaption>Our garden in early summer.</figcaption>\n</figure>', 'Use a picture element to provide a smaller mobile image and a caption.'),
        ],
        'Advanced': [
            ('Reusable content with template elements', 'Define inert markup that JavaScript can clone to create repeated components.', '<template id="course-card">\n  <article class="card">\n    <h2></h2>\n    <p></p>\n  </article>\n</template>', 'Design a template for a lesson card with a title, duration and link.'),
            ('Custom elements and web components', 'Understand custom element naming and the structure of reusable web components.', 'class CourseBadge extends HTMLElement {\n  connectedCallback() {\n    this.textContent = this.getAttribute("level") || "Beginner";\n  }\n}\ncustomElements.define("course-badge", CourseBadge);', 'Create a custom element that displays a course status attribute.'),
            ('Accessible dialogs and interactive semantics', 'Use native dialog and accessible names to build modal interactions.', '<button type="button" id="open">Course details</button>\n<dialog aria-labelledby="dialog-title">\n  <h2 id="dialog-title">Course details</h2>\n  <button type="button">Close</button>\n</dialog>', 'Create a dialog with a clear title, close control and meaningful content.'),
            ('Progressive enhancement and resilient markup', 'Make content understandable and useful before optional client-side behavior loads.', '<form action="/search/" method="get">\n  <label for="q">Search lessons</label>\n  <input id="q" name="q" type="search">\n  <button>Search</button>\n</form>', 'Build a form that still works with a normal HTTP submission if JavaScript is unavailable.'),
            ('Security-conscious HTML forms', 'Use safe form methods and avoid putting sensitive data into URLs.', '<form action="/profile/" method="post">\n  <label for="display-name">Display name</label>\n  <input id="display-name" name="display_name" maxlength="60" required>\n  <button type="submit">Save profile</button>\n</form>', 'Create an account update form with sensible length constraints and explicit labels.'),
        ],
    },
    'css': {
        'Beginner': [
            ('Introduction to CSS', 'Understand how CSS rules connect selectors, declarations and visual styling in a web page.', 'h1 {\n  color: #4936b5;\n  font-size: 2rem;\n}', 'Add a stylesheet rule that changes a heading color and size.'),
            ('CSS Syntax', 'Write CSS rules with a selector, braces, property names and valid property values.', '.lesson-title {\n  color: navy;\n  margin-bottom: 1rem;\n}', 'Write a class selector with two valid declarations and apply it to an element.'),
            ('Selectors and applying styles', 'Select elements with type, class and id selectors and understand the cascade.', 'body { color: #20283a; }\n.page-title { font-size: 2rem; }\n#intro { color: #596579; }', 'Style a heading, a paragraph class and the page background.'),
            ('Colors, units and typography', 'Use readable color values, relative units and a consistent type scale.', 'body { font-family: Arial, sans-serif; line-height: 1.6; }\nh1 { color: #4936b5; font-size: 2rem; }\np { max-width: 60ch; }', 'Choose a font, line height and readable maximum text width for an article.'),
            ('The box model and spacing', 'Control content size, padding, borders and margins with the CSS box model.', '* { box-sizing: border-box; }\n.card { width: 280px; padding: 20px; border: 1px solid #ddd; margin: 12px; }', 'Create a card with padding, a border, rounded corners and outside spacing.'),
            ('Display and the Flexbox layout', 'Align and distribute items in a row or column with Flexbox.', '.nav { display: flex; align-items: center; gap: 16px; }\n.nav a { padding: 8px; }\n.actions { margin-left: auto; }', 'Build a navigation bar whose action button stays at the right edge.'),
            ('Responsive pages with media queries', 'Adapt layout and typography to smaller screens using media queries.', '.columns { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }\n@media (max-width: 640px) {\n  .columns { grid-template-columns: 1fr; }\n}', 'Make a two-column card layout stack on a phone-sized screen.'),
            ('CSS Value Types', 'Understand the numbers, dimensions, colors, keywords and functions accepted by CSS properties.', '.card {\n  width: min(100%, 42rem);\n  padding: clamp(1rem, 3vw, 2rem);\n  color: hsl(250 65% 35%);\n}', 'Style a card using a length, percentage, color and a CSS function.'),
        ],
        'Intermediate': [
            ('CSS Grid for page layouts', 'Define grid tracks, gaps and responsive columns for two-dimensional layouts.', '.course-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }\n@media (max-width: 800px) {\n  .course-grid { grid-template-columns: repeat(2, 1fr); }\n}', 'Create a course grid that becomes one column on narrow screens.'),
            ('Custom properties and theme values', 'Store repeated design values in custom properties and reuse them consistently.', ':root { --brand: #6552dc; --space: 1rem; }\n.button { background: var(--brand); padding: var(--space); }\n.card { border-color: color-mix(in srgb, var(--brand) 20%, white); }', 'Define colors and spacing tokens for a small learning dashboard.'),
            ('Pseudo-classes and component states', 'Style focus, hover, disabled and validation states without extra markup.', '.button:hover { filter: brightness(.92); }\n.button:focus-visible { outline: 3px solid #a99eff; outline-offset: 3px; }\ninput:invalid { border-color: #c43d53; }', 'Add visible keyboard focus and clear invalid-input styling to a form.'),
            ('Transitions and purposeful motion', 'Animate small state changes with transitions while respecting reduced-motion preferences.', '.card { transition: transform 160ms ease, box-shadow 160ms ease; }\n.card:hover { transform: translateY(-3px); }\n@media (prefers-reduced-motion: reduce) {\n  *, *::before, *::after { transition-duration: .01ms !important; }\n}', 'Add a subtle hover transition that turns off for reduced-motion users.'),
            ('Positioning and layered interface elements', 'Use relative, absolute and sticky positioning for badges and pinned navigation.', '.card { position: relative; }\n.badge { position: absolute; top: 12px; right: 12px; }\nheader { position: sticky; top: 0; z-index: 10; }', 'Place a level badge on a card and keep the header visible while scrolling.'),
        ],
        'Advanced': [
            ('Scalable CSS architecture', 'Organize styles into predictable components and avoid overly specific selectors.', '.course-card { border-radius: 12px; }\n.course-card__title { font-size: 1.2rem; }\n.course-card--featured { border-color: var(--brand); }', 'Refactor a page stylesheet into reusable component and modifier classes.'),
            ('Container queries for reusable components', 'Adapt components to their available container width rather than the viewport.', '.course-list { container-type: inline-size; }\n.course-card { display: grid; grid-template-columns: 1fr; }\n@container (min-width: 520px) {\n  .course-card { grid-template-columns: 120px 1fr; }\n}', 'Make a course card switch layout based on the width of its parent.'),
            ('Animations and keyframes', 'Create controlled keyframe animations and avoid motion that interferes with reading.', '@keyframes reveal {\n  from { opacity: 0; transform: translateY(8px); }\n  to { opacity: 1; transform: translateY(0); }\n}\n.panel { animation: reveal 240ms ease-out both; }', 'Animate a notification into view and provide a reduced-motion alternative.'),
            ('Contrast, focus and robust responsive design', 'Build resilient layouts and visible states that remain usable at zoom and on keyboard.', '.layout { display: grid; grid-template-columns: minmax(0, 1fr) minmax(16rem, 24rem); gap: clamp(1rem, 4vw, 3rem); }\n:focus-visible { outline: 3px solid #4936b5; outline-offset: 3px; }\n@media (max-width: 760px) { .layout { grid-template-columns: 1fr; } }', 'Audit a two-column page at 200% zoom and improve its focus and overflow behavior.'),
            ('Design tokens, dark themes and color schemes', 'Use design tokens and system color preferences to support multiple visual themes.', ':root { color-scheme: light; --surface: #fff; --text: #20283a; }\n@media (prefers-color-scheme: dark) {\n  :root { color-scheme: dark; --surface: #171a2d; --text: #f3f4fa; }\n}\nbody { color: var(--text); background: var(--surface); }', 'Add theme tokens for a card and verify text remains readable in both schemes.'),
        ],
    },
    'javascript': {
        'Beginner': [
            ('Variables and JavaScript values', 'Declare variables and recognize strings, numbers, booleans and null values.', 'const learner = "Maya";\nlet lessonsDone = 2;\nconst isActive = true;\nconsole.log(learner, lessonsDone, isActive);', 'Create variables for a course title, lesson count and completion status.'),
            ('Data Types', 'Distinguish JavaScript primitive values from objects and check types safely.', 'const title = "JavaScript";\nconst score = 92;\nconst active = true;\nlet nextLesson;\nconst course = { title, score };\nconsole.log(typeof title, typeof score, typeof active);\nconsole.log(typeof nextLesson, typeof course);', 'Create examples of string, number, bigint, boolean, undefined, symbol, null, array and object values.'),
            ('Operators and simple calculations', 'Use arithmetic, comparison and template strings to produce useful output.', 'const price = 24;\nconst quantity = 3;\nconst total = price * quantity;\nconsole.log(`Total: $${total}`);', 'Calculate the total for a basket and print a formatted message.'),
            ('Conditions and boolean logic', 'Use if/else and comparison operators to make decisions.', 'const score = 76;\nif (score >= 80) {\n  console.log("Excellent");\n} else if (score >= 50) {\n  console.log("Passed");\n} else {\n  console.log("Keep practicing");\n}', 'Use a score to display beginner, intermediate or advanced feedback.'),
            ('Functions and return values', 'Create reusable functions with parameters and returned values.', 'function greet(name) {\n  return `Welcome, ${name}!`;\n}\nconsole.log(greet("Maya"));', 'Write a function that converts minutes into seconds.'),
            ('Arrays and loops', 'Store ordered data in arrays and process each item with a loop.', 'const topics = ["HTML", "CSS", "JavaScript"];\nfor (const topic of topics) {\n  console.log(`Learn ${topic}`);\n}', 'Loop through a list of scores and calculate the total.'),
        ],
        'Intermediate': [
            ('Objects and structured information', 'Represent related data and behavior with objects and property access.', 'const course = {\n  title: "JavaScript",\n  lessons: 12,\n  isPublished: true\n};\nconsole.log(course.title);', 'Create a learner object and add a method that returns a greeting.'),
            ('Array methods and data transformation', 'Use map, filter and reduce to transform and summarize collections.', 'const scores = [42, 75, 91, 60];\nconst passed = scores.filter(score => score >= 50);\nconst labels = passed.map(score => `Score: ${score}`);\nconsole.log(labels);', 'Filter completed lessons and count how many remain.'),
            ('DOM selection and page updates', 'Find elements in a page and update their text or classes safely.', 'const button = document.querySelector("#start");\nconst status = document.querySelector("#status");\nbutton.addEventListener("click", () => {\n  status.textContent = "Learning started";\n});', 'Make a button update a status message when clicked.'),
            ('Events and form handling', 'Listen to browser events and validate form input without reloading the page.', 'const form = document.querySelector("#signup");\nform.addEventListener("submit", event => {\n  event.preventDefault();\n  const email = new FormData(form).get("email");\n  console.log("Submitted:", email);\n});', 'Show an inline message when a user submits an empty name field.'),
            ('Promises and async/await', 'Wait for asynchronous operations and handle success and failure cases.', 'async function loadCourses() {\n  try {\n    const response = await fetch("/api/courses/");\n    if (!response.ok) throw new Error("Could not load courses");\n    return await response.json();\n  } catch (error) {\n    console.error(error.message);\n  }\n}', 'Fetch a list of courses and show a useful error when the request fails.'),
        ],
        'Advanced': [
            ('Closures and lexical scope', 'Use closures to preserve private state and create specialized functions.', 'function makeCounter() {\n  let count = 0;\n  return () => ++count;\n}\nconst next = makeCounter();\nconsole.log(next(), next());', 'Create a function that returns an independent counter for each course.'),
            ('Modules and explicit dependencies', 'Split code into modules with named exports and imports.', '// progress.js\nexport function percent(done, total) {\n  return total === 0 ? 0 : Math.round(done / total * 100);\n}\n\n// dashboard.js\nimport { percent } from "./progress.js";', 'Move a progress calculation into a module and import it in a page script.'),
            ('Robust async flows and cancellation', 'Handle concurrent requests, errors and cancellation using browser APIs.', 'const controller = new AbortController();\ntry {\n  const response = await fetch("/api/lessons/", { signal: controller.signal });\n  const lessons = await response.json();\n  console.log(lessons);\n} catch (error) {\n  if (error.name !== "AbortError") throw error;\n}', 'Cancel an outdated search request when the user types a new query.'),
            ('Classes and composition', 'Use classes carefully and compose behavior around clear responsibilities.', 'class ProgressTracker {\n  constructor(total) {\n    this.total = total;\n    this.completed = new Set();\n  }\n  markDone(id) { this.completed.add(id); }\n  get percent() { return Math.round(this.completed.size / this.total * 100); }\n}', 'Extend a tracker to ignore duplicate lesson completions and handle zero lessons.'),
            ('Performance, security and browser storage', 'Avoid unsafe HTML injection, reduce unnecessary work and store only appropriate data.', 'const message = document.querySelector("#message");\nmessage.textContent = userProvidedText;\nconst settings = { theme: "dark" };\nlocalStorage.setItem("settings", JSON.stringify(settings));', 'Display user text safely and persist a non-sensitive theme preference.'),
        ],
    },
    'django': {
        'Beginner': [
            ('Django project and app structure', 'Understand the project, app, settings and URL files in a Django site.', 'django-admin startproject config .\npython manage.py startapp courses\n# Add "courses" to INSTALLED_APPS in settings.py', 'Create a project and app, then register the app in settings.'),
            ('URLs and function-based views', 'Connect a URL pattern to a view that returns an HTTP response.', '# courses/views.py\nfrom django.http import HttpResponse\n\ndef home(request):\n    return HttpResponse("Welcome to the course site")\n\n# courses/urls.py\npath("", views.home, name="home")', 'Add a /about/ route and return a simple response from its view.'),
            ('Templates and dynamic context', 'Render HTML templates and pass data from a view into a page.', 'def course_list(request):\n    courses = ["Python", "Django"]\n    return render(request, "courses/list.html", {"courses": courses})\n\n# In list.html:\n# {% for course in courses %}<li>{{ course }}</li>{% endfor %}', 'Render a welcome message and a list of course titles from a template.'),
            ('Models and the development database', 'Define a model, create migrations and save structured application data.', 'class Course(models.Model):\n    title = models.CharField(max_length=120)\n    description = models.TextField()\n\n    def __str__(self):\n        return self.title', 'Create a Lesson model related to a Course and apply migrations.'),
            ('Forms and safe POST requests', 'Process form data with Django forms and protect state-changing requests with CSRF.', 'class CourseForm(forms.ModelForm):\n    class Meta:\n        model = Course\n        fields = ["title", "description"]\n\n# In the template include {% csrf_token %} inside the POST form.', 'Build a course form that validates a title before saving.'),
            ('Django Model Field Types', 'Choose model fields for text, numbers, dates, flags, email addresses and relationships.', 'class Course(models.Model):\n    title = models.CharField(max_length=120)\n    description = models.TextField(blank=True)\n    published = models.BooleanField(default=False)\n    created_at = models.DateTimeField(auto_now_add=True)', 'Create a model with an email field, a decimal score and a foreign-key relationship.'),
        ],
        'Intermediate': [
            ('QuerySets and related model data', 'Filter, order and retrieve related rows efficiently with the ORM.', 'courses = Course.objects.filter(is_published=True).order_by("title")\nfor course in courses:\n    print(course.lessons.count())', 'Show published courses with their lesson counts and newest-first ordering.'),
            ('Authentication and access control', 'Use Django authentication helpers to require sign-in for private actions.', '@login_required\ndef my_progress(request):\n    lessons = Lesson.objects.filter(completed_by=request.user)\n    return render(request, "courses/progress.html", {"lessons": lessons})', 'Require login for a progress page and display only the current learner’s records.'),
            ('Model forms and validation rules', 'Keep validation in forms and return helpful errors to the user.', 'class SignupForm(forms.Form):\n    email = forms.EmailField()\n    password = forms.CharField(min_length=8, widget=forms.PasswordInput)\n\n    def clean_email(self):\n        return self.cleaned_data["email"].lower()', 'Reject duplicate email addresses and display field-level errors.'),
            ('Static assets and template inheritance', 'Reuse a base template and serve CSS and JavaScript through Django static files.', '{% extends "base.html" %}\n{% load static %}\n{% block content %}\n<link rel="stylesheet" href="{% static \'courses/course.css\' %}">\n<h1>{{ course.title }}</h1>\n{% endblock %}', 'Create a shared navigation bar in base.html and extend it on the course page.'),
            ('Testing views and application behavior', 'Write focused Django tests for responses, templates and database-backed behavior.', 'from django.test import TestCase\nfrom django.urls import reverse\n\nclass CoursePageTests(TestCase):\n    def test_course_list_is_available(self):\n        response = self.client.get(reverse("course-list"))\n        self.assertEqual(response.status_code, 200)', 'Test that a course detail page returns 404 for an unknown course.'),
        ],
        'Advanced': [
            ('Middleware and request lifecycle', 'Understand middleware order and use middleware for cross-cutting request behavior.', 'class RequestTimingMiddleware:\n    def __init__(self, get_response):\n        self.get_response = get_response\n\n    def __call__(self, request):\n        response = self.get_response(request)\n        response["X-App-Version"] = "1"\n        return response', 'Add a small middleware header and test that it appears on a response.'),
            ('Security, permissions and safe defaults', 'Apply CSRF, secure cookies, permission checks and output escaping consistently.', '@permission_required("courses.change_course", raise_exception=True)\ndef edit_course(request, course_id):\n    course = get_object_or_404(Course, pk=course_id)\n    # Validate submitted data with a form before saving.\n    return render(request, "courses/edit.html", {"course": course})', 'Restrict course editing to users with the change permission and keep form validation server-side.'),
            ('Query optimization and pagination', 'Use select_related, prefetch_related and pagination to avoid unnecessary queries.', 'courses = Course.objects.prefetch_related("lessons").order_by("title")\npaginator = Paginator(courses, 12)\npage = paginator.get_page(request.GET.get("page"))', 'Paginate a course catalog and avoid a query per course when showing lessons.'),
            ('JSON APIs and serialization', 'Build a small JSON endpoint with validation and deliberate HTTP status codes.', 'from django.http import JsonResponse\n\ndef course_api(request):\n    data = list(Course.objects.filter(is_published=True).values("id", "title"))\n    return JsonResponse({"courses": data})', 'Return published courses as JSON and respond appropriately to unsupported methods.'),
            ('Transactions, deployment and operational readiness', 'Keep multi-step database changes atomic and prepare configuration for deployment.', 'from django.db import transaction\n\n@transaction.atomic\ndef enroll(student, course):\n    enrollment = Enrollment.objects.create(student=student, course=course)\n    course.enrolled_count = F("enrolled_count") + 1\n    course.save(update_fields=["enrolled_count"])\n    return enrollment', 'Wrap enrollment and its related update in one transaction; move secrets to environment variables.'),
        ],
    },
    'mysql': {
        'Beginner': [
            ('Databases, tables and data types', 'Create a database table and choose suitable column types and primary keys.', 'CREATE DATABASE codequest;\nUSE codequest;\nCREATE TABLE courses (\n  id INT AUTO_INCREMENT PRIMARY KEY,\n  title VARCHAR(120) NOT NULL,\n  published BOOLEAN NOT NULL DEFAULT FALSE\n);', 'Create a students table with an id, name, email and signup date.'),
            ('Insert and read rows', 'Insert records and retrieve selected columns from a table.', 'INSERT INTO courses (title, published)\nVALUES ("Python Basics", TRUE);\n\nSELECT id, title\nFROM courses\nWHERE published = TRUE;', 'Insert two lessons and select their titles from the database.'),
            ('Update and delete safely', 'Change records with targeted WHERE clauses and understand the effect of deletion.', 'UPDATE courses\nSET published = TRUE\nWHERE id = 1;\n\nDELETE FROM courses\nWHERE id = 1;', 'Update one student by id and verify which row will be affected before deleting.'),
            ('Filtering, sorting and limiting results', 'Use WHERE, ORDER BY and LIMIT to select the rows you need.', 'SELECT title, published\nFROM courses\nWHERE published = TRUE\nORDER BY title ASC\nLIMIT 10;', 'Find the five newest published lessons using an appropriate date column.'),
            ('Constraints and reliable relationships', 'Use NOT NULL, UNIQUE and foreign keys to protect data consistency.', 'CREATE TABLE lessons (\n  id INT AUTO_INCREMENT PRIMARY KEY,\n  course_id INT NOT NULL,\n  title VARCHAR(150) NOT NULL,\n  FOREIGN KEY (course_id) REFERENCES courses(id)\n);', 'Require every learner email to be unique and relate lessons to a course.'),
        ],
        'Intermediate': [
            ('Joins and relational queries', 'Combine related tables with explicit join conditions.', 'SELECT courses.title, lessons.title AS lesson_title\nFROM courses\nJOIN lessons ON lessons.course_id = courses.id\nORDER BY courses.title, lessons.id;', 'List each course with its lessons, including courses that have no lessons.'),
            ('Aggregate functions and grouping', 'Summarize rows with COUNT, SUM and GROUP BY.', 'SELECT course_id, COUNT(*) AS lesson_count\nFROM lessons\nGROUP BY course_id\nHAVING COUNT(*) >= 3;', 'Count completed lessons per learner and show only learners with at least five.'),
            ('Subqueries and derived results', 'Use subqueries to compare rows against a calculated result.', 'SELECT title\nFROM courses\nWHERE id IN (\n  SELECT course_id FROM lessons GROUP BY course_id HAVING COUNT(*) > 5\n);', 'Find courses whose lesson count is above the average lesson count.'),
            ('Indexes and query planning basics', 'Add indexes for frequent lookups and inspect query plans before optimizing.', 'CREATE INDEX idx_lessons_course_id ON lessons(course_id);\nEXPLAIN SELECT title FROM lessons WHERE course_id = 3;', 'Inspect a query filtering by email and decide whether an index is appropriate.'),
            ('Transactions and isolation', 'Group related changes in a transaction and roll back incomplete work.', 'START TRANSACTION;\nUPDATE learner_points SET points = points - 50 WHERE learner_id = 1;\nUPDATE learner_points SET points = points + 50 WHERE learner_id = 2;\nCOMMIT;', 'Transfer points between learners and ensure both updates succeed together.'),
        ],
        'Advanced': [
            ('Normalization and schema design', 'Reduce duplicate data by separating entities and defining relationships clearly.', 'CREATE TABLE enrollments (\n  learner_id INT NOT NULL,\n  course_id INT NOT NULL,\n  enrolled_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,\n  PRIMARY KEY (learner_id, course_id),\n  FOREIGN KEY (learner_id) REFERENCES learners(id),\n  FOREIGN KEY (course_id) REFERENCES courses(id)\n);', 'Design tables for learners, courses and many-to-many enrollments without repeating learner details.'),
            ('Composite indexes and execution plans', 'Match composite indexes to filter and ordering patterns and validate with EXPLAIN.', 'CREATE INDEX idx_progress_user_course\nON lesson_progress (user_id, course_id, completed_at);\n\nEXPLAIN SELECT lesson_id\nFROM lesson_progress\nWHERE user_id = 42 AND course_id = 7;', 'Inspect a multi-condition query and choose an index order based on its predicates.'),
            ('Common table expressions and window functions', 'Use CTEs to structure queries and window functions for per-group ranking.', 'WITH course_scores AS (\n  SELECT course_id, learner_id, AVG(score) AS average_score\n  FROM assessments\n  GROUP BY course_id, learner_id\n)\nSELECT *, RANK() OVER (PARTITION BY course_id ORDER BY average_score DESC) AS rank_in_course\nFROM course_scores;', 'Rank learners in each course by their average assessment score.'),
            ('Triggers, constraints and data integrity', 'Use constraints as the first line of defense and understand when triggers are appropriate.', 'ALTER TABLE assessments\nADD CONSTRAINT chk_score_range CHECK (score BETWEEN 0 AND 100);\n\nALTER TABLE lessons\nADD CONSTRAINT uq_course_lesson_order UNIQUE (course_id, lesson_order);', 'Prevent duplicate lesson order numbers within a course and reject scores outside the valid range.'),
            ('Roles, backups and production operations', 'Apply least-privilege database access and plan verified backups and recovery.', 'CREATE USER "course_app"@"localhost" IDENTIFIED BY RANDOM PASSWORD;\nGRANT SELECT, INSERT, UPDATE, DELETE ON codequest.* TO "course_app"@"localhost";\n-- Keep generated credentials in a secret manager, never in source code.', 'Create an application role limited to required operations and document a restore test.'),
        ],
    },
}

ROADMAP_TOPICS = {
    'python': {
        'Beginner': [
            'Introduction to Python', 'Variables', 'Data Types', 'Operators',
            'Input and Output', 'Type Conversion', 'If / Else', 'For / While Loops',
            'Strings', 'Lists', 'Tuples', 'Sets', 'Dictionaries',
        ],
        'Intermediate': [
            'Functions', 'Arguments and Parameters', '*args and **kwargs',
            'Lambda Functions', 'List Comprehension', 'Exception Handling',
            'File Handling', 'Modules and Packages', 'OOP Concepts', 'Inheritance',
            'Polymorphism', 'Encapsulation', 'Abstraction',
        ],
        'Advanced': [
            'Decorators', 'Generators', 'Iterators', 'Context Managers',
            'Multithreading', 'Multiprocessing', 'Memory Management', 'Advanced OOP',
            'Regular Expressions', 'Database Connectivity', 'Python Best Practices',
            'Unit Testing', 'Design Patterns',
        ],
    },
    'html': {
        'Beginner': [
            'Introduction to HTML', 'HTML Structure', 'Headings', 'Paragraphs',
            'Links', 'Images', 'Lists', 'Attributes', 'Forms',
        ],
        'Intermediate': [
            'Semantic HTML', 'Forms and Validation', 'Input Types', 'Tables',
            'Audio and Video', 'Iframes', 'HTML Entities', 'Data Attributes',
            'Meta Tags',
        ],
        'Advanced': [
            'Accessibility (ARIA)', 'SEO Optimization', 'Advanced Forms',
            'Responsive HTML', 'Web Components Basics', 'HTML Best Practices',
            'Accessibility Testing', 'Advanced Semantic Structure',
            'Structured Data',
        ],
    },
    'css': {
        'Beginner': [
            'Introduction to CSS', 'CSS Syntax', 'Selectors', 'Colors', 'Background',
            'Borders', 'Margin and Padding', 'Width and Height', 'Text Styling',
            'Fonts', 'CSS Value Types',
        ],
        'Intermediate': [
            'Flexbox', 'CSS Grid', 'Positioning', 'Z-index', 'Pseudo Classes',
            'Pseudo Elements', 'Overflow', 'Box Sizing', 'Display Properties',
            'Units (rem, em, %)',
        ],
        'Advanced': [
            'Advanced Grid', 'CSS Animations', 'Transitions', 'Transformations',
            'Responsive Design', 'Media Queries', 'CSS Variables',
            'Advanced Selectors', 'CSS Architecture', 'Performance Optimization',
        ],
    },
    'javascript': {
        'Beginner': [
            'Introduction to JS', 'Variables (var, let, const)', 'Data Types',
            'Operators', 'Conditions', 'Loops', 'Functions', 'Strings',
            'Arrays Basics', 'Objects Basics', 'Type Conversion',
        ],
        'Intermediate': [
            'Functions', 'Arrow Functions', 'Arrays', 'Objects', 'Array Methods',
            'DOM Manipulation', 'Events', 'Form Validation', 'JSON',
            'Local Storage', 'Destructuring',
        ],
        'Advanced': [
            'Closures', 'Promises', 'Async / Await', 'Event Loop', 'Prototypes',
            'Classes', 'Modules', 'Error Handling', 'Fetch API', 'Advanced ES6+',
            'Performance Optimization',
        ],
    },
    'django': {
        'Beginner': [
            'Introduction to Django', 'Installation', 'Project Structure', 'Apps',
            'URLs', 'Views', 'Templates', 'Template Inheritance', 'Static Files',
            'Models', 'Admin Panel', 'Migrations', 'Django Model Field Types',
        ],
        'Intermediate': [
            'Django Forms', 'Model Relationships', 'Authentication', 'Authorization',
            'Class-Based Views', 'Django ORM', 'QuerySets', 'CRUD Operations',
            'File Uploads', 'Pagination', 'Messages Framework', 'Signals',
        ],
        'Advanced': [
            'Django REST Framework', 'REST APIs', 'Serializers', 'APIView',
            'ViewSets', 'Token Authentication', 'JWT Authentication', 'Permissions',
            'Custom Middleware', 'Caching', 'Deployment', 'Testing',
        ],
    },
    'mysql': {
        'Beginner': [
            'Introduction to DBMS', 'Introduction to MySQL', 'Database Creation',
            'Table Creation', 'Data Types', 'INSERT', 'SELECT', 'UPDATE', 'DELETE',
            'WHERE', 'ORDER BY', 'LIMIT',
        ],
        'Intermediate': [
            'Joins', 'Subqueries', 'Aggregate Functions', 'GROUP BY', 'HAVING',
            'Constraints', 'Primary and Foreign Keys', 'Relationships', 'UNION',
            'CASE Statement', 'DISTINCT', 'Functions',
        ],
        'Advanced': [
            'Stored Procedures', 'Triggers', 'Views', 'Indexing',
            'Query Optimization', 'Transactions', 'ACID Properties',
            'Normalization', 'Advanced Joins', 'Window Functions', 'CTEs',
            'Backup and Recovery',
        ],
    },
}

_DEFAULT_EXAMPLES = {
    'python': {
        'Beginner': 'name = "Maya"\nscore = 85\nprint(f"{name}: {score}")',
        'Intermediate': 'scores = [72, 91, 84]\npassed = [score for score in scores if score >= 50]\nprint(passed)',
        'Advanced': 'def process(items):\n    for item in items:\n        yield item\n\nprint(list(process([1, 2, 3])))',
    },
    'html': {
        'Beginner': '<main>\n  <h1>My learning page</h1>\n  <p>Practice a new topic today.</p>\n</main>',
        'Intermediate': '<form>\n  <label for="email">Email</label>\n  <input id="email" name="email" type="email" required>\n  <button>Submit</button>\n</form>',
        'Advanced': '<article itemscope itemtype="https://schema.org/Course">\n  <h1 itemprop="name">Python Basics</h1>\n  <p itemprop="description">Learn Python step by step.</p>\n</article>',
    },
    'css': {
        'Beginner': '.lesson-card {\n  color: #20283a;\n  padding: 1rem;\n  border: 1px solid #dfe3ed;\n}',
        'Intermediate': '.lesson-grid {\n  display: grid;\n  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));\n  gap: 1rem;\n}',
        'Advanced': '.course-list { container-type: inline-size; }\n@container (min-width: 520px) {\n  .course-card { display: grid; grid-template-columns: 1fr 2fr; }\n}',
    },
    'javascript': {
        'Beginner': 'const topics = ["HTML", "CSS", "JavaScript"];\nfor (const topic of topics) {\n  console.log(`Learn ${topic}`);\n}',
        'Intermediate': 'const scores = [42, 75, 91];\nconst passed = scores.filter(score => score >= 50);\nconsole.log(passed.map(score => ({ score, passed: true })));',
        'Advanced': 'async function loadCourses() {\n  const response = await fetch("/api/courses/");\n  if (!response.ok) throw new Error("Request failed");\n  return response.json();\n}',
    },
    'django': {
        'Beginner': 'from django.http import HttpResponse\n\ndef home(request):\n    return HttpResponse("Welcome to CodeQuest")',
        'Intermediate': 'courses = Course.objects.prefetch_related("lessons").order_by("title")\nfor course in courses:\n    print(course.title, course.lessons.count())',
        'Advanced': 'from rest_framework import serializers, viewsets\n\nclass CourseViewSet(viewsets.ModelViewSet):\n    queryset = Course.objects.all()\n    serializer_class = CourseSerializer',
    },
    'mysql': {
        'Beginner': 'SELECT title\nFROM courses\nWHERE published = TRUE\nORDER BY title\nLIMIT 10;',
        'Intermediate': 'SELECT course_id, COUNT(*) AS lesson_count\nFROM lessons\nGROUP BY course_id\nHAVING COUNT(*) >= 3;',
        'Advanced': 'WITH scores AS (\n  SELECT learner_id, course_id, AVG(score) AS average_score\n  FROM assessments\n  GROUP BY learner_id, course_id\n)\nSELECT *, RANK() OVER (PARTITION BY course_id ORDER BY average_score DESC)\nFROM scores;',
    },
}


def _topic_words(value):
    ignored = {'and', 'or', 'the', 'to', 'of', 'in', 'with', 'basics', 'introduction'}
    return {
        word.strip('()/*%,')
        for word in value.casefold().replace('/', ' ').split()
        if word.strip('()/*%,') not in ignored
    }


def roadmap_curriculum(language, level):
    """Return exact roadmap titles with the closest existing teaching example."""
    existing = CURRICULUM[language][level]
    result = []
    for topic in ROADMAP_TOPICS[language][level]:
        topic_words = _topic_words(topic)
        best_match = None
        best_score = 0
        for entry in existing:
            overlap = len(topic_words & _topic_words(entry[0]))
            if overlap > best_score:
                best_match = entry
                best_score = overlap

        if best_match and best_score:
            _, summary, example, _ = best_match
        else:
            summary = (
                f'Learn {topic} in {language.upper() if language == "html" else language.title()} '
                f'at the {level.lower()} level. Understand its purpose, core patterns, '
                'and how to apply it in a small project.'
            )
            example = _DEFAULT_EXAMPLES[language][level]

        if language == 'html':
            practice = f'Build a small, semantic HTML example that demonstrates {topic}.'
        elif language == 'css':
            practice = f'Style a page component using {topic}, then check the result at different screen sizes.'
        elif language == 'javascript':
            practice = f'Write a small JavaScript feature using {topic} and test a normal case and an edge case.'
        elif language == 'django':
            practice = f'Add a small Django feature that uses {topic}, then verify it with a focused test.'
        elif language == 'mysql':
            practice = f'Write a MySQL example using {topic} and verify the result with a SELECT query.'
        else:
            practice = f'Write a small Python program using {topic} and test a normal case and an edge case.'
        result.append((topic, summary, example, practice))
    return result


_SUBJECT_CONTEXT = {
    'python': 'Python programs are built from readable statements, values, functions, and reusable modules.',
    'html': 'HTML describes the meaning and structure of browser content; it does not provide visual styling or application logic.',
    'css': 'CSS controls presentation through a cascade of rules, selectors, layout systems, and responsive design choices.',
    'javascript': 'JavaScript adds behavior to web pages and applications, from data transformations to browser events and network requests.',
    'django': 'Django connects URL routing, Python views, models, templates, forms, and middleware into a request-response application.',
    'mysql': 'MySQL stores related data in tables and uses SQL statements, constraints, and transactions to keep that data useful and consistent.',
}

_LEVEL_APPROACH = {
    'Beginner': 'Start with the smallest working case. Identify the input, predict the result, and change one value at a time. Focus on understanding the vocabulary and the basic syntax before combining several ideas.',
    'Intermediate': 'Connect this idea to the surrounding application. Separate responsibilities, validate assumptions, and consider more than one normal input. Compare a direct solution with a reusable one, then choose the clearest design.',
    'Advanced': 'Evaluate trade-offs as well as syntax. Consider failure behavior, performance, security, accessibility, maintainability, and how the design behaves as data or users grow. Prefer measurable evidence over assumptions.',
}

_TOPIC_THEORY = {
    ('python', 'Data Types'): [
        'Introduction\nA data type describes the kind of value a Python object represents and the operations that make sense for it. Python is dynamically typed, so a name can refer to values of different types over time, but each value still has a concrete type. Understanding the type helps you choose the right operation and catch incorrect assumptions early.',
        'Numbers and booleans\nint represents whole numbers, float represents decimal approximations, and complex represents values with real and imaginary parts. bool has the values True and False and is useful in conditions. Since bool is a subclass of int, avoid relying on surprising numeric behavior when you want a strict yes-or-no check.',
        'Text and absence\nstr stores Unicode text and supports operations such as joining, slicing and formatting. None is a special value that commonly means no result or no selection; it is not the same as an empty string or zero. Use is None when checking for it so the intent is explicit.',
        'Collection types\nlist is an ordered, mutable sequence; tuple is an ordered, immutable sequence. set stores unique hashable values and is useful for membership tests. dict maps keys to values. These types can be nested, such as a list of dictionaries representing learners with names and scores.',
        'Mutability and choosing a collection\nLists and dictionaries can be changed in place, while strings and tuples are immutable. A set removes duplicate members but does not promise positional indexing. Choose a type by the behavior you need: preserve order, allow updates, enforce unique values, or look up data by a key.',
        'Inspecting and checking types\nUse type(value) to inspect a concrete type while debugging, and isinstance(value, expected_type) for checks that should include subclasses. Avoid scattering type checks when a simple operation or a clear validation boundary is enough. Type hints can document expected values, but Python does not enforce them automatically at runtime.',
        'Conversions and safe input\nConstructors such as int(), float(), str(), list() and tuple() convert compatible values, but conversion can fail or lose information. For example, converting a decimal string to int raises ValueError, while converting a float to int discards the fractional part. Validate external input and handle expected conversion errors explicitly.',
        'Common mistakes and debugging\nDo not compare values of unrelated types as if they were interchangeable, and remember that an empty list is false in a condition but is not None. Check both the value and the type when a result surprises you. Test normal values, empty values and invalid input so assumptions about data are visible.',
        'Lesson recap\nPython includes numeric types, booleans, strings, None, and collection types such as lists, tuples, sets and dictionaries. Their mutability and supported operations differ. Pick a type that reflects the data, use deliberate conversions at input boundaries, and check behavior with small examples before building a larger feature.',
    ],
    ('html', 'Input Types'): [
        'Introduction\nThe type attribute on an HTML input tells the browser what kind of value a form control is intended to collect. The selected type can change the control appearance, keyboard on mobile devices, and built-in validation. Matching the input type to the data makes a form easier to use, but does not replace server-side validation.',
        'Text and contact inputs\ntext is a general short-text field. email and url provide format-aware browser checks, while tel communicates that the value is a telephone number and may show a phone keypad. password masks the characters on screen. Always add a visible label and a useful name so the value can be identified when the form is submitted.',
        'Numeric and date inputs\nnumber supports numeric constraints such as min, max and step. date lets the browser provide a date picker where available. Use these types when the data really is numeric or a calendar date; use text for identifiers such as postal codes that may contain leading zeroes or punctuation.',
        'Choice controls\ncheckbox is suitable for independent on-or-off choices, while radio buttons represent one choice from a group that shares the same name. Give each choice a label and use fieldset with legend to explain the group. A select element can be clearer when there are many options.',
        'Search, file and action inputs\nsearch is a search field, and file lets a user choose a local file. File uploads also need a multipart form encoding and server-side checks for size and allowed content. Submit controls should have a clear action label. Avoid choosing a control only for its visual appearance.',
        'Validation and constraints\nrequired, minlength, maxlength, min, max, step and pattern can communicate constraints to the browser. They improve feedback but can be bypassed, so the server must validate every submitted value as well. Use constraints that match the real rule and provide an understandable error when the value is rejected.',
        'Accessibility and common mistakes\nDo not use placeholder text as the only label, and do not assume every browser presents a date or number control identically. Keep labels associated with controls, preserve keyboard access, and explain errors in text. A type mismatch can make valid-looking input fail or prevent a learner from entering the intended value.',
        'Lesson recap\nHTML input types include text, email, password, telephone, URL, number, date, checkbox, radio, search and file. Pick a type based on the data, add labels and relevant constraints, and validate again on the server. Try the form with a keyboard and on a small screen before considering it complete.',
    ],
    ('javascript', 'Data Types'): [
        'Introduction\nJavaScript values have types that determine how operators, methods and comparisons behave. The primitive types are string, number, bigint, boolean, undefined, symbol and null. Objects are a separate category that includes ordinary objects, arrays, dates and functions. Variables can be reassigned, but the value currently stored still has a type.',
        'Primitive values\nStrings represent text, numbers represent ordinary numeric values including decimals, and bigint represents integers larger than the safe range of number. Boolean is true or false. undefined often means a value has not been assigned, while null is an intentional absence. Symbols create unique identifiers in specialized object use cases.',
        'Objects, arrays and functions\nObjects group properties, arrays store indexed sequences, and functions can be passed around as values. These are reference values: assigning one variable to another copies the reference, so both names can observe a mutation. Use structured data carefully and avoid changing shared objects unexpectedly.',
        'Inspecting values\ntypeof is useful for many checks, but it has a historical exception: typeof null returns "object". Arrays also return "object", so use Array.isArray(value) when you need to distinguish them. A function returns "function". Choose a check that expresses the actual question instead of assuming one operator classifies every value.',
        'Equality and conversion\nPrefer strict equality with === so JavaScript does not silently coerce different types during comparison. Convert deliberately with Number(), String() or Boolean() when the input format is known, and check for invalid numeric results with Number.isNaN(). Form values usually arrive as strings even when the HTML input looks numeric.',
        'TypeScript and runtime validation\nTypeScript can describe expected types during development, but its annotations are removed before JavaScript runs. Data from a network, local storage or a form still needs runtime validation. Check the shape of external data before using its fields, and treat missing or malformed values as normal cases to handle.',
        'Common mistakes and debugging\nDo not use typeof null to detect an object, compare strings and numbers with loose equality, or assume a variable declared with let has a meaningful value before assignment. Log both the value and a suitable type check while debugging. Test empty strings, zero, null and undefined because they behave differently.',
        'Lesson recap\nKnow the seven primitive types and recognize objects, arrays and functions as reference values. Use typeof with its documented limits, Array.isArray for arrays, and strict equality for predictable comparisons. Convert input explicitly and validate runtime data even when type annotations or HTML constraints are present.',
    ],
    ('mysql', 'Data Types'): [
        'Introduction\nA MySQL column type determines which values a column stores, how they are compared, and how much storage they require. Choosing a type that matches the real data improves validation and query behavior. Think about range, precision, allowed absence, encoding and the operations the application needs before creating a table.',
        'Numeric types\nTINYINT, SMALLINT, INT and BIGINT cover different integer ranges. DECIMAL stores exact fixed-point values and is appropriate for money or scores that must not use floating-point approximation. FLOAT and DOUBLE are approximate numeric types suited to scientific measurements. Use UNSIGNED only when negative values are genuinely invalid.',
        'Text and binary data\nCHAR has a fixed declared length, while VARCHAR stores variable-length text up to a limit. TEXT is intended for longer text. Choose a character set and collation deliberately for human language data. BINARY and BLOB types store bytes rather than text; file contents are often better stored in object storage with a database reference.',
        'Date and time types\nDATE stores a calendar date, TIME stores a time or duration, DATETIME stores a date and time without automatic time-zone conversion, and TIMESTAMP has time-zone-related conversion behavior. Choose the type that matches the domain and define how the application handles time zones consistently.',
        'Boolean and JSON values\nMySQL treats BOOLEAN as a synonym for TINYINT(1), so do not assume it is a separate strict boolean storage type. JSON stores valid JSON documents and offers JSON functions, but stable, frequently queried attributes usually belong in ordinary typed columns. Validate JSON structure in the application when the shape matters.',
        'Defaults, nullability and constraints\nNOT NULL makes a value mandatory, DEFAULT supplies a value when an insert omits the column, and UNIQUE constrains duplicates. NULL means unknown or absent and behaves differently from an empty string or zero. Select numeric precision and string length based on real requirements rather than arbitrarily large limits.',
        'Common mistakes and debugging\nAvoid storing dates as free-form text, using FLOAT for exact currency, or choosing VARCHAR lengths without considering character sets and indexing. Inspect the generated table definition and test boundary values. Changing a column type later can require data conversion, so review migrations and back up important data.',
        'Lesson recap\nMySQL offers integer and decimal types, approximate floats, character and text types, date/time types, binary types, booleans and JSON. Select the smallest suitable representation, declare nullability and constraints intentionally, and test valid boundaries. Consistent types make storage, comparison and application validation more reliable.',
    ],
    ('css', 'CSS Value Types'): [
        'Introduction\nCSS value types describe the kinds of values a property accepts. They are part of CSS property grammars, not values you copy literally: <length> can be 1rem, <percentage> can be 50%, and <color> can be rebeccapurple. Knowing the type helps you choose valid values and understand why a declaration is ignored.',
        'Common CSS value types\nNumbers and integers are used for values such as opacity and stacking order. Lengths include absolute units such as px and relative units such as rem, em, vw and ch. Percentages depend on the property and its containing context. Other useful types include angles, times, colors, strings, URLs, images, positions, keywords and identifiers.',
        'Units and calculations\nUse relative lengths for layouts that should adapt to text or viewport size. A nonzero length normally needs a unit, while zero can usually be written as 0. Functions such as calc(), min(), max() and clamp() combine compatible values. For example, clamp() can keep spacing between a minimum and maximum while adapting to screen width.',
        'Colors and functional values\nCSS accepts named colors, hexadecimal colors, rgb(), hsl() and other color functions. Functions return values that must still match the property type: url() supplies an image resource, while linear-gradient() supplies an image. A valid value can still produce a poor visual result, so check contrast and test the rendered page.',
        'Applying value types in a component\nStart with the property grammar and choose the smallest clear value. Use a percentage when sizing should relate to its containing block, a relative length when it should relate to text or the viewport, and a fixed length only when that constraint is intentional. Keep repeated values in custom properties when a design system needs consistency.',
        'Common mistakes and debugging\nA frequent error is using a valid value with the wrong type, such as a color where a length is expected, or omitting a unit from a nonzero length. Another is assuming every percentage uses the same reference. If a declaration does not work, inspect the property in browser developer tools, check the computed value, and test one change at a time.',
        'Lesson recap\nCSS value types include numbers, lengths, percentages, colors, keywords, strings, URLs and functional values. Read a property value as a type requirement, choose units that suit the layout, and verify the computed result. Practice by changing one type at a time and observing how the component responds at different viewport sizes.',
    ],
    ('django', 'Django Model Field Types'): [
        'Introduction\nDjango model field types describe the data stored for each model attribute and help Django build database columns, forms and validation rules. Choose a field based on the meaning and constraints of the value, not just the example currently on screen. A clear model makes the database easier to query and the application easier to maintain.',
        'Text, numbers and flags\nCharField stores short text and requires max_length. TextField is suited to longer text. IntegerField stores whole numbers, while DecimalField stores fixed-precision decimal values and requires max_digits and decimal_places. BooleanField represents a true-or-false value. Use EmailField and URLField when their built-in validation matches the input.',
        'Dates, files and structured values\nDateField stores a date and DateTimeField stores a date and time. FileField stores a file reference and needs a configured storage location. JSONField can hold structured JSON when the data is genuinely flexible; prefer ordinary fields when the structure is stable and should be queryable. Defaults and blank/null options should reflect the actual domain rules.',
        'Relationship field types\nForeignKey represents many records related to one record, such as many lessons belonging to one course. OneToOneField is for a single related record, often a profile. ManyToManyField represents a group of related records on both sides, such as students enrolled in multiple courses. Relationship fields require deliberate deletion behavior and appropriate related names.',
        'Validation and database behavior\nField options such as unique, choices, default, null and blank have different effects. blank controls whether form validation allows an empty value; null controls whether the database can store SQL NULL. Use validators and database constraints for the rules the application must preserve, and do not assume a form check alone protects every write path.',
        'Choosing a field checklist\nBefore adding a field, write down the value it represents, whether it can be missing, its valid range, and whether it is searchable or related to another record. Check Django documentation for backend-specific behavior, then test both valid and invalid values. This simple review prevents mismatched storage and surprises during form validation.',
        'Migrations and safe changes\nAfter changing a model field, create and review a migration, then apply it in the intended environment. Adding a required field to a table with existing rows may require a safe default or a staged migration. Test both new records and existing data. Keep model field changes small so failures are easy to diagnose.',
        'Lesson recap\nSelect CharField, TextField, numeric, boolean, date, file, JSON or relationship fields according to the data they represent. Add the relevant length, precision, validation and relationship options, then use migrations to apply schema changes. Verify the behavior through model forms, database queries and tests.',
    ],
}

_SECOND_EXAMPLES = {
    'python': {
        'Beginner': '# Explore a second set of values\nlearner = "Arun"\ncompleted_lessons = 4\nprogress = completed_lessons / 10 * 100\nprint(f"{learner}: {progress:.0f}% complete")',
        'Intermediate': '# Transform and validate application data\nscores = [65, 88, 42, 91]\npassed = [score for score in scores if score >= 50]\naverage = sum(passed) / len(passed) if passed else 0\nprint(f"Passing average: {average:.1f}")',
        'Advanced': '# Keep a reusable operation small and testable\ndef normalize_name(value: str) -> str:\n    return " ".join(value.split()).title()\n\nassert normalize_name("  codequest   learner ") == "Codequest Learner"',
    },
    'html': {
        'Beginner': '<main>\n  <h1>My course notes</h1>\n  <p>Today I studied a new topic.</p>\n  <a href="/courses/">Browse courses</a>\n</main>',
        'Intermediate': '<article aria-labelledby="lesson-title">\n  <header>\n    <p>Python · Beginner</p>\n    <h1 id="lesson-title">Variables</h1>\n  </header>\n  <p>Store a value with a clear name.</p>\n</article>',
        'Advanced': '<form action="/profile/" method="post">\n  <fieldset>\n    <legend>Learning preferences</legend>\n    <label for="level">Level</label>\n    <select id="level" name="level" required>\n      <option value="beginner">Beginner</option>\n    </select>\n  </fieldset>\n  <button type="submit">Save</button>\n</form>',
    },
    'css': {
        'Beginner': '.lesson-card {\n  max-width: 42rem;\n  margin: 1rem auto;\n  padding: 1.25rem;\n  border: 1px solid #dfe3ed;\n  border-radius: 0.75rem;\n}',
        'Intermediate': '.lesson-layout {\n  display: grid;\n  grid-template-columns: minmax(0, 2fr) minmax(15rem, 1fr);\n  gap: clamp(1rem, 3vw, 2rem);\n}\n\n@media (max-width: 700px) {\n  .lesson-layout { grid-template-columns: 1fr; }\n}',
        'Advanced': ':root { --surface: #fff; --text: #20283a; }\n@media (prefers-color-scheme: dark) {\n  :root { --surface: #171a2d; --text: #f3f4fa; }\n}\n\n.lesson-card { color: var(--text); background: var(--surface); }',
    },
    'javascript': {
        'Beginner': 'const lessons = ["Variables", "Data types", "Operators"];\nfor (const [index, title] of lessons.entries()) {\n  console.log(`${index + 1}. ${title}`);\n}',
        'Intermediate': 'const form = document.querySelector("#lesson-form");\nconst status = document.querySelector("#status");\nform.addEventListener("submit", event => {\n  event.preventDefault();\n  status.textContent = "Your answer was saved.";\n});',
        'Advanced': 'async function loadLessons(courseId, signal) {\n  const response = await fetch(`/api/courses/${courseId}/lessons/`, { signal });\n  if (!response.ok) throw new Error(`Request failed: ${response.status}`);\n  return response.json();\n}',
    },
    'django': {
        'Beginner': 'from django.shortcuts import render\n\ndef lesson_list(request):\n    lessons = Lesson.objects.order_by("order")\n    return render(request, "lessons/list.html", {"lessons": lessons})',
        'Intermediate': 'from django.contrib.auth.decorators import login_required\n\n@login_required\ndef my_progress(request):\n    lessons = Lesson.objects.filter(completed_by=request.user)\n    return render(request, "lessons/progress.html", {"lessons": lessons})',
        'Advanced': 'from django.db import transaction\n\n@transaction.atomic\ndef complete_lesson(user, lesson):\n    progress, created = LessonProgress.objects.get_or_create(\n        user=user, lesson=lesson\n    )\n    return progress, created',
    },
    'mysql': {
        'Beginner': 'SELECT title, level\nFROM courses\nWHERE published = TRUE\nORDER BY title\nLIMIT 10;',
        'Intermediate': 'SELECT course_id, COUNT(*) AS completed_count\nFROM lesson_progress\nWHERE completed = TRUE\nGROUP BY course_id\nHAVING COUNT(*) >= 3;',
        'Advanced': 'WITH learner_scores AS (\n  SELECT course_id, learner_id, AVG(score) AS average_score\n  FROM assessments\n  GROUP BY course_id, learner_id\n)\nSELECT course_id, learner_id, average_score,\n       RANK() OVER (PARTITION BY course_id ORDER BY average_score DESC) AS course_rank\nFROM learner_scores;',
    },
}

_TOPIC_SECOND_EXAMPLES = {
    ('python', 'Data Types'): 'scores = [91, 84.5, 78]\nlearner = {"name": "Arun", "active": True}\ntopics = ("Python", "Django")\ntags = {"beginner", "practice"}\nnot_submitted = None\nprint(type(scores).__name__, type(learner).__name__)\nprint(topics, tags, not_submitted)',
    ('html', 'Input Types'): '<fieldset>\n  <legend>Choose a practice format</legend>\n  <label><input type="radio" name="format" value="text" required> Text</label>\n  <label><input type="radio" name="format" value="video"> Video</label>\n  <label><input type="checkbox" name="reminder"> Send me a reminder</label>\n</fieldset>\n<label for="start-date">Start date</label>\n<input id="start-date" name="start_date" type="date">',
    ('css', 'CSS Value Types'): '.badge {\n  width: calc(100% - 2rem);\n  border-radius: 999px;\n  color: #5636c9;\n  background-image: linear-gradient(90deg, #eeeaff, #fff);\n}\n\n.badge::after {\n  content: "New";\n  animation-duration: 180ms;\n}',
    ('javascript', 'Data Types'): 'const values = ["CodeQuest", 42, 9n, true, undefined, Symbol("id"), null, { level: "Beginner" }, [1, 2]];\nfor (const value of values) {\n  const kind = Array.isArray(value) ? "array" : typeof value;\n  console.log(kind, value);\n}\nconsole.log(typeof null); // "object" is a historical JavaScript quirk.',
    ('django', 'Django Model Field Types'): 'class Enrollment(models.Model):\n    course = models.ForeignKey(Course, on_delete=models.CASCADE)\n    score = models.DecimalField(max_digits=5, decimal_places=2, default=0)\n    enrolled_on = models.DateField(auto_now_add=True)\n    is_complete = models.BooleanField(default=False)',
    ('mysql', 'Data Types'): 'CREATE TABLE learner_profiles (\n  id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,\n  email VARCHAR(254) NOT NULL UNIQUE,\n  biography TEXT,\n  score DECIMAL(5, 2),\n  is_active BOOLEAN NOT NULL DEFAULT TRUE,\n  enrolled_on DATE NOT NULL,\n  last_seen_at DATETIME,\n  preferences JSON\n);',
}


def lesson_theory(language, level, topic, summary):
    """Build a full guided explanation for a roadmap lesson."""
    if (language, topic) in _TOPIC_THEORY:
        return '\n\n'.join(_TOPIC_THEORY[(language, topic)])

    subject = language.upper() if language == 'html' else language.title()
    context = _SUBJECT_CONTEXT[language]
    approach = _LEVEL_APPROACH[level]
    return '\n\n'.join([
        f'Introduction\n{topic} is an important part of {subject}. {summary} {context} Learning this topic means understanding not only the syntax, but also what problem it solves and how it fits into a complete application.',
        f'How to think about the topic\nBegin by identifying the role {topic} plays in a program or page. Ask what information it receives, what work it performs, and what result it produces. Relate each new term to a small example instead of memorizing a definition alone. When you can explain the purpose in your own words, the syntax becomes easier to remember and adapt.',
        f'A practical learning method\n{approach} First read the example from top to bottom and predict the outcome before running it. Then change one input, setting, selector, field, or query condition and observe what changes. Keep the working version nearby so you can compare the result. This experiment-and-compare approach helps reveal cause and effect and makes mistakes useful evidence.',
        f'Applying it in a project\nIn a learning platform, {topic} can be practiced by building one small feature at a time: display lesson information, validate a learner action, store progress, or retrieve a course result. Choose a clear success condition before coding. Keep names meaningful, make assumptions visible, and connect the feature to existing data only when necessary. A small feature that works reliably is a better starting point than a large example with unclear behavior.',
        f'Common mistakes and debugging\nA common mistake is copying syntax without checking whether it matches the current input or requirement. Other problems include unclear names, missing validation, overlooking an empty or invalid value, and changing several things at once. If the result is unexpected, read the exact error or browser/database response, reduce the example to the smallest failing case, and check each step in order. Do not hide an error merely to make the page appear successful.',
        f'Quality and good habits\nUse consistent formatting and follow the conventions of {subject}. Keep responsibilities focused: structure content clearly, separate presentation from behavior, and validate data at the boundary where it enters the application. Consider accessibility, security, and maintainability as part of correctness rather than optional polish. Before reusing a pattern, confirm it is appropriate for this particular task.',
        f'Lesson recap\nYou have studied {topic}: its purpose, the way to reason about it, and a practical path for applying it. Explain the idea without looking at the notes, walk through both examples, and complete the practice task with a second test case. If you can describe why the result is correct and what happens for an edge case, you are ready to continue.',
    ])


def second_lesson_example(language, level, topic=None):
    """Return a second independently usable example for a lesson."""
    if topic is not None and (language, topic) in _TOPIC_SECOND_EXAMPLES:
        return _TOPIC_SECOND_EXAMPLES[(language, topic)]
    return _SECOND_EXAMPLES[language][level]
