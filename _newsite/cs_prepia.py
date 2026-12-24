# ======================= PREPIA (a new mobile app, designed from a PRD) =======================
# Rendered with the same blocks as the other case studies (row, text, cards, fig, im, phones, decisions).
PLAY = 'https://play.google.com/store/apps/details?id=com.aleosapps.QuizzAppComptiaFull'

# ---- icons (stroke, 24 px grid) ----
def _ic(p): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
IC = dict(
    home=_ic('<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>'),
    stats=_ic('<path d="M4 4v16h16"/><path d="m7 15 4-4 3 3 5-6"/>'),
    quiz=_ic('<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4.5 6h.01M4.5 12h.01M4.5 18h.01"/>'),
    results=_ic('<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1"/><path d="m9 13 2 2 4-4"/>'),
    settings=_ic('<path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1"/><circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/>'),
    user=_ic('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'),
    plan=_ic('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>'),
    target=_ic('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>'),
    learn=_ic('<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0 0 12 3Z"/>'),
    repeat=_ic('<path d="m17 2 4 4-4 4"/><path d="M3 11V9a3 3 0 0 1 3-3h15"/><path d="m7 22-4-4 4-4"/><path d="M21 13v2a3 3 0 0 1-3 3H3"/>'),
    doc=_ic('<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9Z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>'),
    down=_ic('<path d="M12 5v14"/><path d="m6 13 6 6 6-6"/>'),
    right=_ic('<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>'),
)

# ---- The PRD, broken into four flows ----
_FLOWS = [
    ('user', 'Flow 1', 'Onboarding', 'Get to know the learner',
     ['Pick 1 of 11 exams', 'Confidence, exam date and study time', 'Focus topics', 'A five-question level check', 'A study plan with dates']),
    ('home', 'Flow 2', 'Home', 'Make today obvious',
     ['Practice progress', 'A daily streak', 'Daily quiz and a daily gift', 'Categories', 'Quick 10, missed and saved questions, exam simulation']),
    ('quiz', 'Flow 3', 'Quiz', 'Teach with every answer',
     ['Standard, passage and chart questions', 'Selected, correct and wrong states', 'An explanation for every answer', 'Key-term tips', 'Save or report a question']),
    ('stats', 'Flow 4', 'Progress', 'Show what to study next',
     ['Every quiz result, with filters', 'Pass rate', 'Stats for each subject', 'Settings and theme']),
]
REQMAP = (
    '<div class="prmap">'
    f'<div class="card prin"><span class="ic">{IC["doc"]}</span><div><p class="eyebrow">The requirements from Prepia</p>'
    '<b>A list of features and content rules</b>'
    '<p>11 exams, 10,500+ questions, three question types, free and paid plans, light and dark mode.</p></div></div>'
    f'<div class="prar" aria-hidden="true">{IC["down"]}<span>Grouped by what the learner is trying to do</span></div>'
    '<div class="prfl">'
    + ''.join(f'<div class="card"><span class="ic">{IC[i]}</span><small class="eyebrow">{e}</small><b>{t}</b>'
              f'<p class="job"><em>Job</em>{j}</p><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>'
              for i, e, t, j, items in _FLOWS)
    + '</div></div>')

# ---- Competitor study, from each app's store listing ----
_NA = '<td class="na">Not listed</td>'
COMP = (
    '<div class="card prcmp"><p class="hint">Swipe sideways to see every app</p><div class="prsc"><table>'
    '<thead><tr><th></th><th>Pocket Prep<small>IT &amp; Cybersecurity</small></th><th>Rocket Prep<small>CompTIA Exam Prep</small></th>'
    '<th>MastrAPI<small>CompTIA A+ &amp; Security+ Prep</small></th><th class="me">Prepia<small>My design</small></th></tr></thead><tbody>'
    '<tr><th>Exams</th><td>24 IT and security exams</td><td>A+, Network+, Security+, CySA+, PenTest+</td><td>A+, Network+, Security+</td><td class="me">11 CompTIA exams</td></tr>'
    '<tr><th>First step</th><td>Choose from six study modes</td><td>Set a daily or weekly goal</td><td>A plan based on your level</td><td class="me">A plan from your exam date, study time and a level check</td></tr>'
    '<tr><th>Daily habit</th><td>Question of the Day, Quick 10</td><td>Quick quizzes and reminders</td>' + _NA + '<td class="me">Daily quiz, a daily gift and a streak</td></tr>'
    '<tr><th>After an answer</th><td>An explanation with a textbook reference</td>' + _NA + _NA + '<td class="me">A verdict, the explanation and key-term tips</td></tr>'
    '<tr><th>Progress</th><td>Stats, weakest subject, community score</td>' + _NA + '<td>Strengths and weaknesses by topic</td><td class="me">Pass rate, then each subject</td></tr>'
    '</tbody></table></div>'
    "<p class=\"nt\">Features as each app's store listing describes them, December 2026. Not listed: the listing doesn't mention it.</p></div>")

# ---- Structure: five tabs and the daily loop ----
_TABS = [('home', 'Home', 'Progress, streak, daily quiz, categories and quiz types'),
         ('stats', 'Stats', 'Pass rate, totals and every subject'),
         ('quiz', 'Quiz', 'Pick topics, then answer standard, passage and chart questions'),
         ('results', 'Results', 'Every quiz with its topics and date'),
         ('settings', 'Settings', 'Exam, theme and preferences')]
APPMAP = ('<div class="prnav">' + ''.join(
    f'<div class="card"><span class="ic">{IC[i]}</span><b>{t}</b><p>{d}</p></div>' for i, t, d in _TABS) + '</div>')
_LOOP = [('plan', 'Plan', 'Set once, in onboarding'), ('target', 'Daily quiz', 'One tap from home'),
         ('learn', 'Learn', 'An explanation for every answer'), ('stats', 'Progress', 'The streak and pass rate move')]
LOOP = ('<div class="card prloop"><p class="eyebrow">The daily loop</p><ol>'
        + ''.join(f'<li><span class="ic">{IC[i]}</span><b>{t}</b><small>{s}</small></li>' for i, t, s in _LOOP)
        + f'</ol><p class="rep">{IC["repeat"]}<span>Tomorrow, the streak and the plan bring the learner back to step two.</span></p></div>')

# ---- Key decisions: problem, what I designed, why ----
# ---- After launch: Google Play review themes (115 reviews, "Most relevant" sort, read 24 Dec 2026) ----
def _bars(items, mx=19):
    return '<ul class="bars">' + ''.join(
        f'<li><span class="l">{l}{f" <s>{o}</s>" if o else ""}</span><span class="b"><i style="width:{n / mx * 100:.1f}%"></i></span><em>{n}</em></li>'
        for l, n, o in items) + '</ul>'
REVIEWS = (
    '<div class="prrev">'
    '<div class="card"><p class="eyebrow">What learners value</p>'
    + _bars([('Helped them pass the exam', 12, ''), ('An explanation for every answer', 9, ''),
             ('Short sessions on the phone', 5, ''), ('Easy to use', 4, '')])
    + '</div><div class="card"><p class="eyebrow">What frustrates them</p>'
    + _bars([('Free limit and paywall', 19, 'Business'), ('Price and upgrade prompts', 9, 'Business'),
             ('Bugs and lost progress', 9, 'Engineering'), ('Out-of-date exam versions', 8, 'Content'),
             ('Question difficulty', 7, 'Content'), ('Exam setup and topic choice', 3, 'Design')])
    + '</div></div>'
    '<div class="prq">'
    '<figure class="card"><blockquote>&ldquo;I really like the breakdowns of why answers are correct/incorrect.&rdquo;</blockquote><figcaption>Google Play review, January 2026</figcaption></figure>'
    '<figure class="card"><blockquote>&ldquo;It helps me learn in small increments.&rdquo;</blockquote><figcaption>Google Play review, May 2026</figcaption></figure>'
    '</div>')

def _cards3(items):
    return '<div class="cg c3">' + ''.join(f'<div class="card mc"><small class="eyebrow">{a}</small><b>{b}</b><p>{c}</p></div>' for a, b, c in items) + '</div>'

def _dec(problem, designed, why):
    return ('<div class="prdec">'
            f'<div class="card"><small class="eyebrow">Problem</small><p>{problem}</p></div>'
            f'<div class="card on"><small class="eyebrow">Solution</small><p>{designed}</p></div>'
            f'<div class="card"><small class="eyebrow">Why it works</small><p>{why}</p></div></div>')

def _chl(challenge, did):
    return ('<div class="prdec two">'
            f'<div class="card"><small class="eyebrow">The challenge</small><p>{challenge}</p></div>'
            f'<div class="card on"><small class="eyebrow">What I did</small><p>{did}</p></div></div>')

def PRPOST(t):
    """Prepia only: no separate glance card (its content lives in Developer handover), and 'Outcome' for results."""
    import re
    # wide figures (rows of phones, the handover sheet) scroll sideways on phones instead of shrinking
    for alt in ['Five screens from the app', 'Choosing an answer, a correct answer', 'Components from the handover file']:
        i = t.index('data-z="' + alt); j = t.rindex('<div class="cfw rv">', 0, i)
        t = t[:j] + '<div class="cfw rv prx">' + t[j + len('<div class="cfw rv">'):]
    t, n = re.subn(r'<div class="card cgl rv">.*?</a></div></div>', '', t, count=1, flags=re.S); assert n == 1
    for a, b in [('<p class="eyebrow cr-l">Project results</p>', '<p class="eyebrow cr-l">Outcome</p>'),
                 ('>Results</button>', '>Outcome</button>'),
                 ('<div class="cr"><p class="eyebrow cr-l">What I learnt</p>', '<div class="cr" id="pr-learn"><p class="eyebrow cr-l">What I learnt</p>'),
                 ('<div><h4>Built with</h4><div class="cc"><span>Figma</span></div></div>',
                  '<div><h4>Built with</h4><div class="cc"><span>Figma</span></div>'
                  '<h4 class="prdl">Downloads</h4><p class="prstat"><b>50K+</b> on Google Play</p></div>')]:
        assert t.count(a) == 1, a; t = t.replace(a, b)
    return t


# ---- simpler versions of the diagrams ----
_FLOWS = [
    ('user', 'Flow 1', 'Onboarding', 'Know the learner', ['Pick an exam', 'Exam date and study time', 'Level check, then a plan']),
    ('home', 'Flow 2', 'Home', 'Make today obvious', ['Progress and streak', 'Daily quiz', 'Categories and quick quizzes']),
    ('quiz', 'Flow 3', 'Quiz', 'Teach with every answer', ['Three question types', 'Answer states', 'An explanation for every answer']),
    ('stats', 'Flow 4', 'Progress', "Show what's next", ['Quiz results', 'Pass rate', 'Stats by subject']),
]
REQMAP = (
    '<div class="prmap">'
    f'<div class="card prin"><span class="ic">{IC["doc"]}</span><div><p class="eyebrow">The requirements from Prepia</p>'
    '<b>A list of features and content rules</b>'
    '<p>11 exams, 10,500+ questions, three question types, free and paid plans, light and dark.</p></div></div>'
    f'<div class="prar" aria-hidden="true">{IC["down"]}<span>Grouped by what the learner wants to do</span></div>'
    '<div class="prfl">'
    + ''.join(f'<div class="card"><span class="ic">{IC[i]}</span><small class="eyebrow">{e}</small><b>{t}</b>'
              f'<p class="job"><em>Job</em>{j}</p><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>'
              for i, e, t, j, items in _FLOWS)
    + '</div></div>')
COMP = (
    '<div class="card prcmp"><p class="hint">Swipe sideways to see every app</p><div class="prsc"><table>'
    '<thead><tr><th></th><th>Pocket Prep</th><th>Rocket Prep</th><th>MastrAPI</th><th class="me">Prepia<small>My design</small></th></tr></thead><tbody>'
    '<tr><th>First step</th><td>Choose a study mode</td><td>Set a goal</td><td>A plan from your level</td><td class="me">A plan from your exam date and level</td></tr>'
    '<tr><th>Daily habit</th><td>Question of the Day</td><td>Reminders</td>' + _NA + '<td class="me">Daily quiz and streak</td></tr>'
    '<tr><th>After an answer</th><td>An explanation</td>' + _NA + _NA + '<td class="me">A verdict and the reason why</td></tr>'
    '</tbody></table></div>'
    "<p class=\"nt\">From each app's store listing. Not listed: the listing doesn't mention it.</p></div>")

def el(key, alt):
    """A small UI-element figure inside the text column."""
    return '<div class="prel">' + im(key, alt) + '</div>'


IC['search'] = _ic('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>')
_STEPS = [('doc', 'Read the requirements', 'List every feature and rule.'),
          ('quiz', 'Map the flows', 'Group features into four user flows.'),
          ('search', 'Check references', 'See what other prep apps do.'),
          ('results', 'Design and hand over', 'Every screen and state, light and dark.')]
PROCESS = ('<div class="prproc">' + ''.join(
    f'<div class="card"><span class="n">{k + 1:02d}</span><span class="ic">{IC[i]}</span><b>{t}</b><p>{d}</p></div>'
    for k, (i, t, d) in enumerate(_STEPS)) + '</div>')

def _two(la, a, lb, b):
    return ('<div class="prdec two">'
            f'<div class="card"><small class="eyebrow">{la}</small><p>{a}</p></div>'
            f'<div class="card on"><small class="eyebrow">{lb}</small><p>{b}</p></div></div>')

PR = dict(
    slug='prepia', p='pr',
    title='Prepia. <span>Helping IT learners prepare for CompTIA exams.</span>',
    tags_label='Services', tags=['Mobile app design', 'UX/UI design'],
    meta=[('Category', 'EdTech, Android app'), ('Period', '2026, 2 months'), ('Role', 'UX/UI designer')],
    info=[('Contribution', 'list', ['UX/UI design', 'User flows', 'Developer handover']),
          ('Built with', 'chips', ['Figma']),
          ('Links', 'links', [(PLAY, 'Google Play', None)])],
    about=dict(lead="Prepia helps people pass IT certification exams. It needed an Android app for CompTIA exams, with 11 exams and 10,500+ practice questions. I designed it at DigiMantra.",
               parts=[('The brief', ["Prepia shared a product requirements document (PRD) with the features and content. I was the only designer, with two months to turn it into a simple app in light and dark, and hand it over to the Android developers."], None),
                      ('The problem', ['<b class="cs-b">Lots of questions, little time.</b>',
                                       "Learners study around a job, with an exam date booked. Each exam has about a thousand questions. The hard part is knowing what to study today."],
                       [('Start', 'Get to a plan fast', 'Leave setup with a study plan.'),
                        ('Habit', 'Practise every day', 'A few minutes a day, one tap from home.'),
                        ('Learning', 'Teach with every answer', 'Explain why, not just right or wrong.'),
                        ('Progress', "Show what's next", 'Point to weak topics, not just a score.')])]),
    key_fig=fig(im('cs_pr_key', 'Five screens from the app: study plan, home, a reading question, answer feedback and stats'),
                cap='The app in five steps: plan, practise, answer, learn, see progress.'),
    toc=[('The story', [('pr-proc', 'Design process'), ('pr-sol', 'The solution')]),
         ('The output', [('pr-hand', 'Developer handover'), ('ch-prepia', 'Challenges'), ('res-prepia', 'Outcome'), ('pr-learn', 'What I learnt')])],
    chapters=[
        ('pr-ch1', 'Process',
         row('Design process', text('From a list of features to a finished app.', ['Four simple steps, in two months.'], 'pr-proc') + PROCESS)
         + row('', text('Map the flows', ["I grouped the features by what the learner wants to do. That gave four flows, each with one job."]) + REQMAP, sub=True)
         + row('', text('Check references', ['Most CompTIA prep apps open on a menu of study modes. I wanted Prepia to open on a plan instead.']) + COMP, sub=True)),
        ('pr-ch2', 'Solution',
         row('The solution', text('Four parts, one for each goal.', [], 'pr-sol'))
         + row('', text('1. Onboarding that ends in a plan', [])
               + _two('Problem', "New learners don't know where to start.", 'Solution', 'Five short questions and a quick level check. Then a study plan with real dates.')
               + el('cs_pr_el_plan', 'The exam date question and the study plan with dates'), sub=True)
         + row('', text('2. A home built around today', [])
               + _two('Problem', 'Too many features fight for the first screen.', 'Solution', "Today's progress and quiz come first. Locked items say what they unlock.")
               + el('cs_pr_el_home', 'The progress card with the daily quiz, and the quiz list with a locked item'), sub=True)
         + row('', text('3. A quiz that teaches', [])
               + _two('Problem', "A right or wrong mark doesn't teach anything.", 'Solution', 'After each answer, a clear verdict and the reason why, right under the question.'), sub=True)
         + fig(im('cs_pr_feedback', 'Choosing an answer, a correct answer with a term definition, and a wrong answer'))
         + row('', text("4. Progress that shows what's next", [])
               + _two('Problem', "A score alone doesn't say what to study.", 'Solution', 'Pass rate first, then a bar for every subject, so weak topics stand out.')
               + el('cs_pr_el_stats', 'The pass rate and the stats for every subject'), sub=True)),
        ('pr-ch4', 'Handover',
         row('Developer handover', text('A file developers could build from without asking.',
                                        ['I set up the Figma file so developers could find every screen, state and part on their own.'], 'pr-hand')
             + cards([('Order', 'Flows in order', 'Screens laid out in the order learners see them.'),
                      ('States', 'Every state', 'Selected, correct, wrong, locked and loading.'),
                      ('Components', 'Reusable parts', 'Tab bar, buttons, pickers and sheets, with variants.'),
                      ('Colour', 'Both themes', 'Every colour named, in light and dark.')]))
         + fig(im('cs_pr_handover', 'Components from the handover file: tab bar states, filter sheet, pickers and the Quick 10 bottom sheet, in light and dark'),
               cap='Real components from the handover file, in light and dark.')),
    ],
    results=dict(lead='50K+ downloads in the first six months.',
                 p='Figures from the Google Play listing.',
                 cards=[('Downloads', '50K+', 'In the first six months'), ('Reviews', '900+', '4.0 average rating'),
                        ('Exams', '11', 'One design for all'), ('Design time', '2 months', 'From brief to handover')],
                 html=(decisions([('1', 'Product', 'One design, 11 exams', 'New exams need content, not new screens.'),
                                  ('2', 'Learners', 'Explanations are the favourite', 'Reviewers praise the answer explanations most.'),
                                  ('3', 'Habit', 'A daily habit', 'Reviewers say they study a few questions a day.')])
                       + '<h3 class="ch" style="margin-top:34px">What learners say</h3>'
                       '<p class="cp">I sorted 115 Google Play reviews into themes. Some may be about earlier versions of the app.</p>'
                       + REVIEWS
                       + '<p class="cp">Most complaints are about price, content and bugs, not the design.</p>')),
    challenges=('A big app, one designer and a fixed deadline.',
                [('Tight deadline', 'A full app in two months', 'I was the only designer. I worked one flow at a time and reused the same components across light and dark.'),
                 ('Lots of content', '11 exams, 10,500+ questions', 'Questions come as plain text, reading passages and charts. One flexible quiz layout handles all three.'),
                 ('Business constraints', 'Free and paid plans', 'Paid features had to be clear without annoying learners. Locked items say what they unlock, instead of a hard stop.'),
                 ('Working with developers', 'Dozens of screens, two themes', 'I organised the Figma file by flow, with every state, so the Android team could find every screen and state on their own.')]),
    learned=('What I learnt', 'Three lessons I took from this project.',
             [('01', 'Developer handoff', 'Design every state, not just the happy path', 'Developers need loading, locked, error and dark screens too.'),
              ('02', 'Deadlines', 'Plan the work flow by flow', 'Finishing one flow at a time kept two months on track.'),
              ('03', 'Real content', 'Design with real questions', 'Long questions and topic names showed layout problems early.')]),
    glance=('What I delivered', [], [], [], (PLAY, 'View on Google Play', None)),
)
