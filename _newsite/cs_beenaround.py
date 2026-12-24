# ======================= BEENAROUND (a social travel app, designed from a PRD) =======================
# Rendered with the same blocks as the other case studies; reuses the Prepia diagram classes, recoloured green (.csx.ba).
BA_PLAY = 'https://play.google.com/store/apps/details?id=com.beenthere.app'
BA_IOS = 'https://apps.apple.com/us/app/been-around/id6747937794'
BA_SITE = 'https://beenaround.app/'

BIC = dict(IC)
BIC.update(
    feed=_ic('<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>'),
    plus=_ic('<path d="M12 5v14M5 12h14"/>'),
    compass=_ic('<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5Z"/>'),
    passport=_ic('<rect x="4" y="4" width="16" height="16" rx="2"/><circle cx="10" cy="10" r="2.2"/><path d="M6.8 15.5c.6-1.6 1.8-2.4 3.2-2.4s2.6.8 3.2 2.4M14.5 9h3M14.5 12h3"/>'),
    pin=_ic('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>'),
    star=_ic('<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9Z"/>'),
    share=_ic('<circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="m8.2 10.8 7.6-4.4M8.2 13.2l7.6 4.4"/>'),
    eye=_ic('<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="3"/>'),
    layers=_ic('<path d="m12 3 9 5-9 5-9-5Z"/><path d="m3 13 9 5 9-5"/>'),
)

_STEPS = [('doc', 'Understand the goal', 'List every feature and what it is for.'),
          ('layers', 'Map the flows', 'Group features by what travellers want to do.'),
          ('results', 'Design every state', 'Empty, filled, first-time and error.'),
          ('plus', 'Add new features', 'Map explore and tagging, with the founder.')]
BA_PROCESS = ('<div class="prproc">' + ''.join(
    f'<div class="card"><span class="n">{k + 1:02d}</span><span class="ic">{BIC[i]}</span><b>{t}</b><p>{d}</p></div>'
    for k, (i, t, d) in enumerate(_STEPS)) + '</div>')

_TABS = [('feed', 'Home', 'Reviews from people you follow'),
         ('plus', 'Rate', 'Add a place in one short form'),
         ('compass', 'Explore', 'Search a city or browse the map'),
         ('passport', 'Passport', "Every place you've been, by city"),
         ('user', 'Profile', 'Countries, cities, badges, wishlist')]
BA_TABS = ('<div class="prnav">' + ''.join(
    f'<div class="card"><span class="ic">{BIC[i]}</span><b>{t}</b><p>{d}</p></div>' for i, t, d in _TABS) + '</div>')

_LOOP = [('pin', 'Visit', 'Go somewhere new'), ('star', 'Rate', 'Stars, a line, photos'),
         ('share', 'Share', 'Followers see it on Home'), ('eye', 'Discover', 'They find their next place')]
BA_LOOP = ('<div class="card prloop"><p class="eyebrow">The loop</p><ol>'
           + ''.join(f'<li><span class="ic">{BIC[i]}</span><b>{t}</b><small>{s}</small></li>' for i, t, s in _LOOP)
           + f'</ol><p class="rep">{BIC["repeat"]}<span>Their reviews come back to you, and the loop starts again.</span></p></div>')


def BAPOST(t):
    """BeenAround only: no glance card, 'Outcome' for results, wide figures swipe on phones, green diagram colours."""
    import re
    for alt in ['Five screens from the app', 'My Passport, ratings by city', 'Explore on the map', 'Tagging, in four steps']:  # wide figures
        i = t.index('data-z="' + alt); j = t.rindex('<div class="cfw rv">', 0, i)
        t = t[:j] + '<div class="cfw rv prx">' + t[j + len('<div class="cfw rv">'):]
    t, n = re.subn(r'<div class="card cgl rv">.*?</a></div></div>', '', t, count=1, flags=re.S); assert n == 1
    for a, b in [('<p class="eyebrow cr-l">Project results</p>', '<p class="eyebrow cr-l">Outcome</p>'),
                 ('>Results</button>', '>Outcome</button>'),
                 ('<div class="csx" ', '<div class="csx ba" '),
                 ('<div class="cr"><p class="eyebrow cr-l">What I learnt</p>', '<div class="cr" id="ba-learn"><p class="eyebrow cr-l">What I learnt</p>')]:
        assert t.count(a) == 1, a; t = t.replace(a, b)
    return t


BA = dict(
    slug='beenaround', p='ba',
    title='BeenAround. <span>Travel recommendations from people you trust.</span>',
    tags_label='Services', tags=['Mobile app design', 'UX/UI design'],
    meta=[('Category', 'Travel, Social app'), ('Period', '2026'), ('Role', 'UX/UI designer')],
    info=[('Contribution', 'list', ['UX/UI design', 'User flows', 'Feature design']),
          ('Built with', 'chips', ['Figma']),
          ('Links', 'links', [(BA_SITE, 'beenaround.app', None)])],
    about=dict(lead="BeenAround is a social travel journal. Instead of reviews from strangers, you see places that friends and people you follow recommend, and you keep every place you've been in one passport.",
               parts=[('The brief', ['The project started with a PRD that listed the main features. I designed the iOS and Android app from there to the final screens, then kept adding features with the founder.'], None),
                      ('The problem', ['<b class="cs-b">Reviews from strangers are hard to trust.</b>',
                                       'Online reviews are easy to fake, and review sites are full of ads. Tips from friends are trusted, but they get lost in chats and notes.'],
                       [('Trust', 'Only people you follow', 'Every rating comes from your own circle.'),
                        ('Speed', 'Rate in seconds', 'Logging a place has to beat a note on your phone.'),
                        ('Memory', 'A passport of places', "Every city and place you've been, in one place."),
                        ('Growth', 'Bring friends along', 'Each review should pull in the people you went with.')])]),
    key_fig=fig(im('cs_ba_key', 'Five screens from the app: the Home feed, rating a place, My Passport, Explore on the map and a profile'),
                cap='The app in five tabs: discover, rate, remember, explore and share.'),
    toc=[('The story', [('ba-proc', 'Design process'), ('ba-sol', 'The solution')]),
         ('New features', [('ba-map', 'Explore on the map'), ('ba-tag', 'Tag your friends')]),
         ('The output', [('ch-beenaround', 'Challenges'), ('res-beenaround', 'Outcome'), ('ba-learn', 'What I learnt')])],
    chapters=[
        ('ba-ch1', 'Process',
         row('Design process', text('From an idea to screens ready to build.', ['Four simple steps, done together with the founder.'], 'ba-proc') + BA_PROCESS)),
        ('ba-ch2', 'Solution',
         row('The solution', text('Four parts, one for each goal.', [], 'ba-sol'))
         + row('', text('1. A feed from your circle', [])
               + _two('Problem', 'Review sites mix in strangers, bots and ads.', 'Solution', 'Home shows reviews only from people you follow: the place, the rating, a line, tags and photos.')
               + el('cs_ba_el_feed', 'A review card on Home: who posted it, the place, the rating, tags and photos'), sub=True)
         + row('', text('2. Rating that beats a note', [])
               + _two('Problem', "If logging a place is slow, people won't do it.", 'Solution', 'One short form: the place, stars, a line and photos. Suggested tags like Hidden gem are one tap.')
               + el('cs_ba_el_rate', 'The rating form: stars, a short review and tags'), sub=True)
         + row('', text('3. A passport of places', [])
               + _two('Problem', 'Travel memories are spread across apps.', 'Solution', 'Every review lands in a passport, sorted by city. The profile counts continents, countries and cities.'), sub=True)
         + fig(im('cs_ba_passport', 'My Passport, ratings by city and a profile with continents, countries and cities'))
         + row('', text('4. Small wins to keep going', [])
               + _two('Problem', 'A new social app feels empty at first.', 'Solution', 'Tips walk new users through each tab. A milestone badge marks the 1st, 5th, 10th, 25th and 50th review.'), sub=True)
         + fig(im('cs_ba_ms', 'Milestone pop-ups for the 1st, 10th and 50th review'), cap='Milestone pop-ups, each with its own badge.')),
        ('ba-ch3', 'Features',
         row('New features', text('Two ideas from the founder, turned into flows.', ['After the first release, the founder came back with two features. I designed each one end to end.'], 'ba-new'))
         + row('', text('Explore on the map', [], 'ba-map')
               + _two('The idea', 'People could only find places by searching a city. The founder wanted the map to be a way to explore too.',
                      'What I designed', 'Rating pins on the map, with a Friends and Public switch. A place card shows both ratings and who you follow has been there. I designed two layouts so the founder could choose.'), sub=True)
         + fig(im('cs_ba_map', "Explore on the map: rating pins, a list sorted by friends' rating, and a place card"),
               cap="Friends' ratings and public ratings, side by side, everywhere on the map.")
         + row('', text('Tag your friends', [], 'ba-tag')
               + _two('The idea', 'Friends on the same trip each had to write the same review from scratch.',
                      'What I designed', "Tag people while rating. Friends on BeenAround get a notification and add the review to their passport in one tap. Anyone else is invited from your phone's contacts."), sub=True)
         + fig(im('cs_ba_tag', 'Tagging, in four steps: tag friends, they get a notification, new users join from an invite, then add the review to their passport'),
               cap='One review becomes an invite, and new users start with a filled passport.')),
    ],
    results=dict(lead='Live on the App Store and Google Play.',
                 cards=[('Platforms', 'iOS + Android', 'Live in both app stores'), ('Main tabs', '5', 'Home, Rate, Explore, Passport, Profile'),
                        ('New features', '2', 'Map explore and tagging'), ('Collaboration', 'Founder', 'Worked directly with the founder')],
                 html=decisions([('1', 'Trust', 'Only people you follow', 'Every rating in the app comes from your own circle.'),
                                 ('2', 'Growth', 'Invites built into reviews', 'Tagging brings friends in with a review already written.'),
                                 ('3', 'Discovery', 'A map, not just search', "Friends' ratings show up as you move around the map.")])),
    challenges=('Designing for a startup meant working fast, with ideas that kept growing.',
                [('Shifting requirements', 'New ideas kept coming', 'The map and tagging came after the first release. I designed each one as its own small flow, so the app could grow without a redesign.'),
                 ('Empty on day one', 'A social app starts quiet', 'With few friends on the app, it can feel empty. Walkthrough tips, milestone badges and tagging help new users get going.'),
                 ('Client feedback', 'Quick decisions with the founder', 'I showed options side by side, like two map layouts, so the founder could compare and choose quickly.'),
                 ('Creativity vs. clarity', 'Photos without the clutter', 'Travel photos are exciting, but busy. I kept cards simple, so the place and the rating are easy to scan.')]),
    learned=('What I learnt', 'Three lessons I took from this project.',
             [('01', 'Client communication', 'Show options, not one answer', 'Comparing two clear options is easier for a client than reacting to one.'),
              ('02', 'Scope creep', 'Design new features as small flows', 'They fit into the app without breaking what already works.'),
              ('03', 'Product thinking', 'Design for two people at once', 'Every review is written by one person and used by another.')]),
    glance=('What I delivered', [], [], [], (BA_SITE, 'Visit BeenAround', None)),
)
