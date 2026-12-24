PE_LOGO = ('<span class="cs-logo" style="background:#04392A"><svg viewBox="0 0 136 136" width="34" height="34" aria-hidden="true"><defs><mask id="pe-mk">'
           '<rect width="136" height="136" fill="#fff"/><rect x="36" y="36" width="64" height="64" rx="3" fill="#000"/></mask></defs><g mask="url(#pe-mk)">'
           '<rect width="100" height="100" rx="4" fill="#fff"/><rect x="36" y="36" width="100" height="100" rx="4" fill="#C7FB6E"/></g></svg></span>')
PE = dict(
    slug='payequity', p='pe', logo=PE_LOGO,
    # brand tint from the Pay Equity palette only: mist #F7F9F8, lime #C7FB6E and deep green #04392A
    tint='radial-gradient(circle at 86% 12%,rgba(199,251,110,.5),transparent 52%),radial-gradient(circle at 8% 100%,rgba(4,57,42,.12),transparent 55%),linear-gradient(135deg,#F7F9F8 0%,#EAF1EC 100%)',
    title='Pay Equity. <span>A fresh brand identity and website for fairer pay.</span>',
    tags_label='Services', tags=['Brand identity', 'Logo design', 'Website redesign'],
    meta=[('Category', 'HR technology'), ('Period', '2026'), ('Role', 'Brand identity, UX/UI design')],
    hero=('<figure class="cs-video rv" style="background:#04392A">' + img('cs_pe_poster', '', lazy=False) +
          '<video data-a="cs_pe_reel" muted loop playsinline preload="metadata" aria-label="Pay Equity showreel: the logo, social posts, digital touchpoints and the website"></video></figure>'),
    info=[('Contribution', 'list', ['Brand strategy', 'Visual identity', 'Website design', 'Responsive design']),
          ('Built with', 'chips', ['Figma']),
          ('Links', 'links', [('https://payequity.in/', 'payequity.in', None)])],
    about=dict(lead="Pay Equity helps employers and HR teams pay people fairly, with pay audits, ready-to-use policy packs, training and certification. I gave it a new brand identity and redesigned its website, so it looks as trustworthy as the work it does.",
               parts=[('The problem', ['<b class="cs-b">An important message, hidden behind an outdated look.</b>',
                                     "The old website mixed dark photo overlays, blue buttons and long blocks of text. The two-square logo was a good idea, but its thin outlines disappeared at small sizes. For a company asking HR leaders to trust it with pay data, the brand needed to feel calm, modern and credible."],
                       [('Logo', 'A mark that works everywhere', 'Clear on a browser tab and on a billboard, in colour and in one colour.'),
                        ('Identity', 'A look people remember', 'Colour, type and pattern that feel fresh, confident and easy to recognise.'),
                        ('Consistency', 'One brand on every channel', 'Website, social media, print and merchandise that feel like one company.'),
                        ('Website', 'A clear path to action', 'Solutions, free guides and insights, each with one obvious next step.')]),
                      ('Solution', ["I kept the idea behind the old logo, two overlapping squares, and built a new identity around it: a solid mark, a green and lime palette, Manrope type and a checker pattern. Then I redesigned the website around what visitors come to do."], None)]),
    key_fig=compare(('cs_pe_before', 'The old Pay Equity home page'), ('cs_pe_after', 'The new Pay Equity home page'),
                    'Drag the handle to compare the old home page with the new one.'),
    toc=[('Brand', [('pe-logo', 'Logo'), ('pe-colour', 'Colour, type and pattern'), ('pe-use', 'Brand in use')]),
         ('Website', [('pe-web', 'Website design'), ('pe-mobile', 'Mobile design'), ('pe-devices', 'Laptop, phone and product')]),
         ('The output', [('ch-payequity', 'Challenges'), ('res-payequity', 'Results'), ('pe-learn', 'What I learnt')])],
    chapters=[
        ('pe-ch1', 'Brand',
         row('Brand', text('A mark made of two equal squares.', ["The old logo already used two overlapping squares. I made them solid and equal in size, and cut out the space where they overlap. Two equal squares stand for equal pay, and the open space in the middle stands for transparency."], 'pe-logo'))
         + fig(im('cs_pe_lockup', 'The Pay Equity logo: the two-square mark and the wordmark'), im('cs_pe_mark', 'The mark on deep green, and its construction on lime'), kind='cs-pair')
         + row('', text('Colour, type and pattern from one idea.', ["Deep green carries the brand and lime marks every action, so people always know where to click. Manrope keeps numbers and long guides easy to read. Repeating the squares creates a checker pattern, so the brand stays recognisable even when the logo is not there."], 'pe-colour'), sub=True)
         + fig(im('cs_pe_palette', 'Colour palette: deep green #04392A, white, mist #F7F9F8 and lime #C7FB6E'))
         + fig(im('cs_pe_type', 'Manrope in five weights'), im('cs_pe_pattern', 'The checker pattern in deep green and lime'), kind='cs-pair')
         + row('', text('One identity wherever people meet it.', ["From street billboards and a pitch deck to a tote bag and social posts, every touchpoint uses the same colours, type and squares."], 'pe-use'), sub=True)
         + strip([('cs_pe_bbv', 'Street billboard: Know your people, instantly'), ('cs_pe_tote', 'Pay Equity tote bag'), ('cs_pe_deck', 'Investor pitch deck cover'),
                  ('cs_pe_bbh', 'Billboard: Transparent pay insights for a fairer workplace'), ('cs_pe_igfolder', 'Instagram post'), ('cs_pe_igwoman', 'Instagram post with brand photography')],
                 'Select any image to see it larger.')
         + row('', text('Social media, ready to reuse.', ["Post templates, the LinkedIn page and profile images share one grid, so new content stays on brand without starting from scratch."]), sub=True)
         + fig(im('cs_pe_posts', 'Four social media posts on lime'))
         + fig(im('cs_pe_linkedin', 'LinkedIn company page'), im('cs_pe_profile', 'Profile card, browser tab and app icon'), kind='cs-pair')),
        ('pe-ch2', 'Website',
         row('Website', text('A website that explains, then leads to action.', ["The home page now follows the visitor's questions: what Pay Equity does, which solution fits, what they can learn for free and what is new. Every section ends with one clear action."], 'pe-web'))
         + site('cs_pe_b_full', 'The full Pay Equity home page', 'The full home page, scrolling on its own. Select it to open the whole page.')
         + row('', text('Real content, new structure.', ["I kept Pay Equity's own content, its solution packs, free guides and articles, and changed how it is organised:"])
               + cards([('Hero', 'Championing Pay Equity', 'The promise in one line, a short explanation and a single Get Started action.'),
                        ('Solutions', 'Three focus areas', 'Pay Equity & Transparency, Communication and the JPA Solution, each as a card.'),
                        ('Free resources', 'Four guides to download', 'Making equal work visible, from talk to action, a practical guide to pay equity and the business case.'),
                        ('Insights', 'The latest thinking', "Articles on the ROI of pay equity, what employees should know and women's pay.")]), sub=True)
         + row('', text('Built for phones, too.', ["On phones every section stacks into one column with the same cards and actions, and Get Started stays on the first screen. The free guides become a compact list, so they are quick to scan."], 'pe-mobile'), sub=True)
         + phones('cs_pe_mobile', 'The full Pay Equity mobile home page', 'The mobile home page, scrolling on its own. Select it to open the whole page.')
         + row('', text('The same brand on every screen.', ["The website, a phone in hand and product moments, like the notification that a pay gap report is ready, all look and feel like one brand."], 'pe-devices'), sub=True)
         + fig(im('cs_pe_laptop', 'The new website on a laptop'))
         + fig(im('cs_pe_phone', 'The mobile website, and business cards'), im('cs_pe_notify', 'Product notification: Pay Equity report ready'), kind='cs-pair')),
    ],
    results=dict(lead='A new logo, a complete visual identity and a redesigned website.',
                 p='Pay Equity now has a mark that works at every size, colours and type with clear jobs, ready-to-use templates for social media and print, and a website that turns its expertise into clear next steps.',
                 fig=fig(im('cs_pe_collage', 'The Pay Equity identity across logo, pattern, website, social media and print'))),
    challenges=('A rebrand and a new website at the same time, for a serious topic.',
                [('Rebrand without losing trust', 'Keep what already works', 'The old logo had a good idea but thin, weak lines. I kept the two squares and made them solid, so the brand feels new but still familiar.'),
                 ('Creativity vs. credibility', 'Fresh, but serious', 'Pay data needs trust. A calm green, one bright lime for actions and clear type keep the brand confident, not loud.'),
                 ('Lots of content', 'Packs, guides, courses and articles', 'I grouped everything into solutions, free resources and insights, each with one clear next step.'),
                 ('One brand everywhere', 'Website, social, print and merch', 'A small set of colours, one typeface and the checker pattern keep every channel consistent.')]),
    learn_id='pe-learn',
    learned=('What I learnt', 'Three lessons I took from this project.',
             [('01', 'Client communication', 'Tie every choice to one idea', 'Two equal squares for equal pay made the brand easy to explain and present.'),
              ('02', 'Brand systems', 'A brand is a system, not a logo', 'Clear rules for colour, type and pattern let the team make new posts that stay on brand.'),
              ('03', 'Content first', 'Start from the real content', "Organising Pay Equity's own packs and guides shaped the website more than any visual choice.")]),
    glance=('What I delivered',
            ['Logo and brand mark', 'Colour palette and typography', 'Checker pattern', 'Social media templates', 'Print and outdoor designs', 'Website design for desktop and mobile'],
            ['Brand strategy', 'Logo design', 'Visual identity', 'Art direction', 'UX/UI design', 'Responsive web design'],
            ['Figma'], ('https://payequity.in/', 'Visit payequity.in', None)),
)

# ======================= CTIKS (website design for a set brief of pages) =======================
CT = dict(
    slug='ctiks', p='ct',
    tint='radial-gradient(circle at 86% 12%,rgba(255,202,106,.45),transparent 52%),radial-gradient(circle at 8% 100%,rgba(162,23,18,.13),transparent 55%),linear-gradient(135deg,#FFF6ED 0%,#F8E9DA 100%)',
    logo='<span class="cs-logo" style="background:#F3E7D4;overflow:hidden"><img data-a="cs_ct_mark" data-img="images.cs_ct_mark" alt="" style="width:100%;height:100%;border-radius:inherit"></span>',
    title="CTIKS, IIT Bombay. <span>A website for India's living knowledge traditions.</span>",
    tags_label='Services', tags=['Website design', 'UX/UI design', 'Visual design'],
    meta=[('Category', 'Education, Institutional website'), ('Period', '2026'), ('Role', 'UX/UI designer')],
    hero=('<figure class="cs-video rv" style="background:#FFF6ED">' + img('cs_ct_poster', '', lazy=False) +
          '<video data-a="cs_ct_reel" muted loop playsinline preload="metadata" aria-label="CTIKS showreel: the Sanskrit motto becomes the website hero, the home page scrolls, and the page designs flow past"></video></figure>'),
    info=[('Contribution', 'list', ['UX/UI design', 'Visual design', 'Page layouts']),
          ('Built with', 'chips', ['Figma']),
          ('Links', 'links', [('https://ctiks.iitb.ac.in/', 'Live website', None)])],
    about=dict(lead="The Centre for Traditional Indian Knowledge and Skills (CTIKS) at IIT Bombay studies India's classical knowledge systems, from mathematics and astronomy to yoga and traditional crafts. The centre needed a website, and I designed it.",
               parts=[('The brief', ["The centre came with a clear list of pages and the content for each. My job was to design those pages: make them easy to use for students, researchers and faculty, and give them a look that belongs to CTIKS."], None),
                      ('Challenge', [o('ct-19'), "Most institute websites are built only for information. CTIKS also needed a sense of place, because its work is about continuity with the past. At the same time, most visitors come with a task, like checking Ph.D. eligibility or finding a professor, so culture could never get in the way of clarity."],
                       [('Credibility', 'An academic voice', 'Students and researchers should trust the site as part of IIT Bombay from the first screen.'),
                        ('Culture', 'Rooted, not decorative', 'Indian visual traditions had to add meaning, not turn the site into a festival theme.'),
                        ('Readability', 'Long academic content', 'Eligibility rules, programme details and faculty profiles had to be easy to scan.'),
                        ('Consistency', 'Pages that belong together', 'Every page had to feel like part of one site, even when the content was very different.')]),
                      ('Solution', ["I designed the site in two layers. The structure stays calm and academic: a clear header, consistent cards and readable type. The cultural layer lives in the details: the Sanskrit motto, warm colours, buttons shaped like cusped arches and block-print patterns kept to the edges of each page."], None)]),
    toc=[('Design', [('ct-look', 'Visual direction'), ('ct-dec', 'Key decisions')]),
         ('Website', [('ct-home', 'Home page'), ('ct-pages', 'Inner pages')])],
    chapters=[
        ('ct-ch1', 'Design',
         row('Design', text('Rooted in Indian tradition. Built for reading.', ["I started from what the centre already stood for: its motto, ज्ञानमयं तपः, knowledge as disciplined pursuit. From there I kept every traditional element small and purposeful, so the pages feel Indian without becoming heavy."], 'ct-look',
                              vals(['Sanskrit motto first', 'Red for actions', 'Cream for reading', 'Cusped-arch buttons', 'Patterns at the edges'])))
         + row('', text('Design decisions that shaped the website.', [], 'ct-dec',
                        decisions([('01', 'Colour', 'Red for action, cream for reading.', 'Red marks everything you can act on. Long text sits on a warm cream that is softer on the eyes than pure white.'),
                                   ('02', 'Shape', 'Buttons borrowed from cusped arches.', 'The scalloped buttons give the interface a recognisably Indian silhouette, with no extra decoration.'),
                                   ('03', 'Language', 'Sanskrit first, English second.', 'The motto leads in Devanagari with its meaning underneath, so it stays meaningful to every visitor.'),
                                   ('04', 'Pattern', 'Pattern at the edges, calm in the middle.', 'Block-print patterns appear only in page banners and the footer, so dense content never competes with decoration.'),
                                   ('05', 'Readability', 'Academic content, set for scanning.', 'Highlight cards, short steps and clear dates break eligibility rules and admission details into pieces people can scan.')])), sub=True)),
        ('ct-ch2', 'Website',
         row('Website', text('The home page.', ["The motto over a carved temple hall, then the centre's three paths as image cards, then upcoming events and recent announcements, with a sketch of the IIT Bombay campus tying the page to its place."], 'ct-home'))
         + fullpage('cs_ct_full', 'The CTIKS home page', 'The home page, as designed. Select it to see it larger.')
         + row('', text('Every page from the same parts.', ["Each page uses the same header, page banner, cards and footer, so the site feels like one place even when the content changes from admissions to faculty profiles."], 'ct-pages'), sub=True)
         + strip([('cs_ct_t_phd', 'Ph.D. programme'), ('cs_ct_t_people', 'People'), ('cs_ct_t_about', 'About us'), ('cs_ct_t_prof', 'Faculty profile'),
                  ('cs_ct_t_academics', 'Academic programmes'), ('cs_ct_t_activities', 'Activities'), ('cs_ct_t_contact', 'Contact us')],
                 'Select any page to see it larger.', ar=1211 / 757)
         + row('', text(o('ct-117'), [], 'ct-key', cards([(o('ct-118'), o('ct-119'), o('ct-120')), (o('ct-121'), o('ct-122'), 'Admissions sit at the top with dates and Apply Now. Eligibility, fellowship and credits follow as highlight cards.'),
                                                         (o('ct-124'), o('ct-125'), 'A contact card anchors the profile, followed by the professor\'s role, research areas and awards.'),
                                                         ('Activities', 'A feed that stays easy to browse', 'News, announcements, events and campus updates sit behind simple filters and a keyword search.')])), sub=True)),
    ],
    results=dict(lead=o('ct-134'),
                 cards=[(o('ct-135'), o('ct-136'), 'Key dates, eligibility and Apply Now sit together at the top of the Ph.D. page.'),
                        ('For researchers', 'Faculty you can find', 'Every faculty card and profile follows the same structure, so expertise is quick to compare.'),
                        ('For the centre', 'Room to grow', 'Events, announcements and news each have a place ready as activity picks up.'),
                        ('For every visitor', 'One consistent experience', 'The same header, banners and cards on every page make the site easy to learn.')]),
    learned=('Challenges & what I learned', 'This project taught me that cultural design is a set of small, careful decisions, not decoration.',
             [('01', 'Culture vs. clarity', 'Give every traditional element one job.', 'It was tempting to add motifs everywhere. Keeping patterns to banners and the footer made them feel special and kept long academic pages easy to read.'),
              ('02', 'Two scripts', 'Devanagari needs real care.', 'Sanskrit terms, diacritics and Devanagari next to English took several rounds of type and spacing. Small details, like the meaning under the motto, make the site feel respectful to the scholars who use it.'),
              ('03', 'Real content', 'Design with the actual content early.', 'Eligibility rules and faculty CVs are long and uneven. Working with the real text shaped the layouts more than any visual choice did.'),
              ('04', 'A fixed brief', 'Do the asked-for pages really well.', 'The centre asked for specific pages, so I put my effort into making each of them clear and consistent instead of expanding the scope.')]),
    glance=('What I delivered',
            ['Visual direction for the website', 'Home page design', 'Ph.D. and M.Sc. programme pages', 'People and faculty profile pages', 'About, Activities and Contact pages', 'Figma design files for development'],
            ['UX/UI design', 'Visual design', 'Web design', 'Typography for Devanagari and Latin', 'Designing for academic content'],
            ['Figma'], ('https://ctiks.iitb.ac.in/', 'Visit ctiks.iitb.ac.in', None)),
)
