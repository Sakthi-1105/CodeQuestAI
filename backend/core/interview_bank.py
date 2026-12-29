HR_QUESTIONS = [
    ('Tell me about yourself.', 'Give a brief present-past-future summary: your current focus, one relevant achievement, and why this role is a good next step.'),
    ('Why do you want this role?', 'Connect the responsibilities to your skills and explain how the role fits your genuine career interests.'),
    ('What are your greatest strengths?', 'Choose two strengths relevant to the role and support each with a specific example and result.'),
    ('What is one area you are working to improve?', 'Name a genuine, manageable development area and describe the practical steps you are taking to improve.'),
    ('Why should we hire you?', 'Match your most relevant skills to the job requirements and give evidence from a project, course, or prior role.'),
    ('Describe a difficult problem you solved.', 'Explain the situation, your responsibility, the steps you took, and the measurable outcome.'),
    ('Tell me about a mistake you made.', 'Take responsibility, explain what you learned, and show the change you made to avoid repeating it.'),
    ('How do you handle tight deadlines?', 'Describe how you clarify priorities, break work into smaller tasks, communicate risks early, and review the result.'),
    ('How do you respond to constructive feedback?', 'Explain how you listen, clarify the feedback, apply it, and follow up on the improvement.'),
    ('Describe a disagreement with a teammate.', 'Focus on the shared goal, respectful discussion, evidence considered, and the resolution reached.'),
    ('How do you prioritize multiple tasks?', 'Compare urgency, impact, dependencies, and effort; confirm priorities with stakeholders when they conflict.'),
    ('What motivates you at work?', 'Give an honest answer and connect it to examples such as solving user problems, learning, or teamwork.'),
    ('How do you learn a new technology?', 'Describe a repeatable approach: official documentation, a small experiment, a focused project, and review.'),
    ('What kind of work environment helps you succeed?', 'Describe the communication and collaboration habits that help you do good work, with a concrete example.'),
    ('Where do you see yourself in five years?', 'Share a realistic direction focused on skills and contribution while staying open to opportunities.'),
    ('Why are you leaving your current role?', 'Keep the answer professional, factual, and focused on the positive next step you are seeking.'),
    ('What accomplishment are you most proud of?', 'Choose a relevant achievement and explain the challenge, your specific contribution, and the result.'),
    ('How do you handle pressure?', 'Describe how you stay organized, communicate clearly, and protect quality when priorities are demanding.'),
    ('How do you explain technical ideas to non-technical people?', 'Start with the audience’s goal, use plain language or an analogy, and check that the explanation was useful.'),
    ('What would you do if you disagreed with your manager?', 'Seek to understand the reasoning, share your evidence respectfully, and support the final agreed direction.'),
    ('How do you ensure your work is high quality?', 'Mention clear acceptance criteria, review, testing, and learning from defects or user feedback.'),
    ('What do you know about our organization?', 'Discuss specific products, users, values, or recent work and connect them to your interest in the role.'),
    ('What are your salary expectations?', 'Use researched role and location ranges, state a considered range, and remain open to the full compensation discussion.'),
    ('Are you comfortable working in a team?', 'Describe how you share progress, ask for help, contribute to decisions, and give teammates useful feedback.'),
    ('How do you work independently?', 'Explain how you clarify outcomes, plan your work, communicate progress, and raise blockers before they grow.'),
    ('Tell me about a time you showed initiative.', 'Describe a useful improvement you identified, how you confirmed the need, and the outcome of your action.'),
    ('How do you handle changing requirements?', 'Confirm what changed and why, assess impact, update priorities, and communicate trade-offs to the team.'),
    ('What would you do in your first 30 days?', 'Listen, learn the product and team workflow, understand expectations, and agree on a small early contribution.'),
    ('Do you have any questions for us?', 'Ask thoughtful questions about success in the role, the team’s current challenges, and how work is reviewed.'),
    ('Is there anything else you would like us to know?', 'Add one relevant strength or piece of evidence not yet discussed, then express interest clearly.'),
]


def aptitude_questions():
    questions = []

    percentages = [
        (10, 240), (15, 360), (20, 450), (25, 640), (30, 250),
        (12, 500), (18, 350), (35, 200), (40, 175), (50, 86),
    ]
    for percent, number in percentages:
        answer = number * percent // 100
        questions.append((
            'Percentages',
            f'What is {percent}% of {number}?',
            str(answer),
            f'{percent}% of {number} = {percent}/100 × {number} = {answer}.',
        ))

    ratios = [
        (2, 3, 250), (3, 5, 320), (4, 7, 330), (5, 7, 360), (7, 9, 640),
        (3, 4, 490), (5, 8, 520), (2, 7, 450), (4, 5, 810), (7, 13, 800),
    ]
    for first, second, total in ratios:
        answer = total * first // (first + second)
        questions.append((
            'Ratio and proportion',
            f'A total of {total} is divided in the ratio {first}:{second}. What is the first share?',
            str(answer),
            f'The first share is {first}/({first}+{second}) × {total} = {answer}.',
        ))

    profits = [
        (500, 20), (800, 15), (1200, 25), (750, 12), (640, 30),
        (900, 10), (1500, 18), (250, 40), (2000, 5), (1250, 16),
    ]
    for cost, percent in profits:
        answer = cost * (100 + percent) // 100
        questions.append((
            'Profit and loss',
            f'An item costs {cost}. If it is sold at a {percent}% profit, what is its selling price?',
            str(answer),
            f'Selling price = {cost} × (100 + {percent})/100 = {answer}.',
        ))

    average_sets = [
        (12, 18, 20), (35, 40, 45, 60), (7, 9, 11, 13), (22, 28, 30),
        (14, 16, 20, 26), (50, 60, 70), (81, 84, 87, 88), (5, 10, 15, 20, 25),
        (32, 38, 42, 48), (100, 120, 140),
    ]
    for values in average_sets:
        answer = sum(values) // len(values)
        formatted_values = ', '.join(map(str, values))
        questions.append((
            'Averages',
            f'Find the average of these values: {formatted_values}.',
            str(answer),
            f'Add the values to get {sum(values)}, then divide by {len(values)}. The average is {answer}.',
        ))

    work_days = [
        (6, 3), (8, 8), (12, 6), (10, 15), (20, 30),
        (9, 18), (5, 20), (8, 24), (14, 21), (12, 12),
    ]
    for first, second in work_days:
        answer = first * second // (first + second)
        questions.append((
            'Time and work',
            f'One worker can finish a job in {first} days and another in {second} days. How many days will they take working together at the same rates?',
            str(answer),
            f'Their combined daily rate is 1/{first} + 1/{second}; the job takes {first}×{second}/({first}+{second}) = {answer} days.',
        ))

    return questions
