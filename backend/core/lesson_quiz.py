import hashlib


def _choices(answer, distractors, lesson_id, question_number):
    unique_distractors = []
    for option in distractors:
        if option != answer and option not in unique_distractors:
            unique_distractors.append(option)
        if len(unique_distractors) == 3:
            break

    while len(unique_distractors) < 3:
        unique_distractors.append(
            f'Another lesson concept ({len(unique_distractors) + 1})'
        )

    options = [answer, *unique_distractors]
    seed = hashlib.sha256(
        f'{lesson_id}:{question_number}'.encode('utf-8')
    ).digest()
    options.sort(key=lambda option: hashlib.sha256(
        seed + option.encode('utf-8')
    ).digest())
    choices = [
        {'id': chr(ord('A') + index), 'text': option}
        for index, option in enumerate(options)
    ]
    correct_id = next(choice['id'] for choice in choices if choice['text'] == answer)
    return choices, correct_id


def lesson_quiz_questions(lesson):
    """Build five stable, lesson-specific review questions and answer keys."""
    other_lessons = list(
        lesson.course.lessons.exclude(pk=lesson.pk).order_by('order').values(
            'title',
            'summary',
            'example',
            'practice',
            'content',
        )
    )
    if len(other_lessons) < 3:
        raise ValueError('A lesson quiz requires at least three related lessons.')

    other_lessons = other_lessons[:3]
    recap = lesson.content.strip().split('\n\n')[-1]
    question_data = [
        (
            f'Which topic did you just study in {lesson.course.title}?',
            lesson.title,
            [item['title'] for item in other_lessons],
            False,
        ),
        (
            f'Which explanation best describes “{lesson.title}”?',
            lesson.summary,
            [item['summary'] for item in other_lessons],
            False,
        ),
        (
            f'Which code sample was shown for “{lesson.title}”?',
            lesson.example,
            [item['example'] for item in other_lessons],
            True,
        ),
        (
            f'Which practice task belongs to “{lesson.title}”?',
            lesson.practice,
            [item['practice'] for item in other_lessons],
            False,
        ),
        (
            f'Which takeaway matches the “{lesson.title}” lesson?',
            recap,
            [item['content'].strip().split('\n\n')[-1] for item in other_lessons],
            False,
        ),
    ]

    questions = []
    for index, (prompt, answer, distractors, is_code) in enumerate(question_data):
        choices, correct_id = _choices(answer, distractors, lesson.pk, index)
        questions.append({
            'number': index + 1,
            'prompt': prompt,
            'choices': choices,
            'correct_id': correct_id,
            'is_code': is_code,
        })
    return questions
