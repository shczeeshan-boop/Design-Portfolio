"""CTIKS case study, laid out in the Goodface visual sequence, in the portfolio's own design.
Run inside build5's namespace: uses row, X, A_, pic, LOGOS, TONE, spans, I_* and CT (first fold)."""
import sys; sys.path.insert(0, '/home/claude/variation/gf')
from icons import ICONS, SUN, LOTUS

def P(*ps): return ''.join(f'<p class="cp">{X(p)}</p>' for p in ps)
def more(*ps): return P(*ps)
def H(t, hid=None, big=True):
    a = f' id="{hid}"' if hid else ''
    return f'<h3 class="ch{" gbig" if big else ""}"{a}>{X(t)}</h3>'
def tile(inner, bg='cream', cls='', label=None):
    lab = f'<span class="gtag">{X(label)}</span>' if label else ''
    return f'<div class="card gt {cls}"><div class="gp {bg}">{lab}{inner}</div></div>'
def grid2(a, b): return f'<div class="gg2 rv">{a}{b}</div>'
def wide(x): return f'<div class="gw rv">{x}</div>'
def browser(key, alt, url='ctiks.iitb.ac.in', auto=False, speed=70, cls=''):
    body = (f'<button type="button" class="cauto media" data-speed="{speed}" data-z="{A_(alt)}">{pic(key, alt)}</button>' if auto
            else f'<button type="button" class="gbimg" data-z="{A_(alt)}">{pic(key, alt)}</button>')
    return f'<div class="gbw {cls}">{body}</div>'
def monitor(key, alt, auto=False):
    scr = (f'<button type="button" class="cauto media" data-speed="60" data-z="{A_(alt)}">{pic(key, alt)}</button>' if auto
           else f'<button type="button" class="gbimg" data-z="{A_(alt)}">{pic(key, alt)}</button>')
    return f'<div class="gmon"><div class="gscr">{scr}</div><span class="neck"></span><span class="base"></span></div>'
def tablet(key, alt): return f'<div class="gtab"><button type="button" class="gbimg" data-z="{A_(alt)}">{pic(key, alt)}</button></div>'
def phone(key, alt, cls=''): return f'<div class="gph {cls}"><button type="button" class="gbimg" data-z="{A_(alt)}">{pic(key, alt)}</button></div>'

CUSP = ('M21.6 0H{a}Q{b} 0 {b} 5.9C{b} 9.8 {c} 8.8 {c} 13.7C{c} 17.7 {d} 19.6 {w} 26C{d} 32.4 {c} 34.3 {c} 38.3C{c} 43.2 {b} 42.2 {b} 46.1Q{b} 52 {a} 52'
        'H21.6Q13.7 52 13.7 46.1C13.7 42.2 7.8 43.2 7.8 38.3C7.8 34.3 4.9 32.4 0 26C4.9 19.6 7.8 17.7 7.8 13.7C7.8 8.8 13.7 9.8 13.7 5.9Q13.7 0 21.6 0Z')
def cusp(w, fill, stroke=None):
    d = CUSP.format(a=w - 21.6, b=w - 13.7, c=w - 7.8, d=w - 4.9, w=w)
    s = f' stroke="{stroke}" stroke-width="1.5"' if stroke else ''
    return f'<svg viewBox="-1 -1 {w + 2} 54" preserveAspectRatio="none" aria-hidden="true"><path d="{d}" fill="{fill}"{s}/></svg>'
CHEV = '<svg viewBox="0 0 8 14" aria-hidden="true"><path d="M1.5 1.5 6.5 7l-5 5.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARR = '<svg viewBox="0 0 16 14" aria-hidden="true"><path d="M1 7h13M9 2l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
OK_ = '<i class="ok" aria-label="Yes"><svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg></i>'
PART = '<i class="pt" aria-label="Partly"></i>'
NO_ = '<i class="no" aria-label="No"><svg viewBox="0 0 24 24"><path d="M18 6 6 18M6 6l12 12"/></svg></i>'

# ---------------------------------------------------------------- pieces
TEAM = ('<div class="gteam">'
        '<div class="card gtm"><span class="gav"><img src="@@cs:cs_gf_av_me@@" alt=""></span><div><b>Mohammad Zeeshan</b><small>UX/UI designer</small></div></div>'
        '<div class="card gtm"><span class="gav glg"><img src="@@cs:cs_ct_mark@@" alt=""></span><div><b>CTIKS team, IIT Bombay</b><small>Content and feedback</small></div></div>'
        '</div>')

COVER = tile('<div class="gcol">'
             + browser('cs_gf_ff_people', 'People page, first screen', cls='gside')
             + browser('cs_gf_hero', 'Home page, first screen', cls='gmid')
             + browser('cs_gf_ff_phd', 'Ph.D. programme page, first screen', cls='gside')
             + '</div>', 'red', 'gcover', 'The website')

LINKS = ('<div class="glinks">' + ''.join(f'<button type="button" data-to="{t}">{l}</button>' for t, l in
         [('gf-ux', 'UX architecture'), ('gf-ui', 'UI design'), ('gf-mob', 'Mobile experience')]) + '</div>')

def _steps(items):
    return ''.join('<span class="gst" style="--i:%d"><b>%s</b>%s</span>' % (i, ic, X(t)) for i, (ic, t) in enumerate(items))
_I = lambda p: f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
PLAN = tile(
    '<div class="gplan"><span class="gtag inl">Project plan</span><h4>From a content list<br>to <em>9</em> designed pages</h4>'
    '<div class="pcols"><div><small>Discovery</small>' + _steps([
        (_I('<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8Z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>'), 'Brief and content'),
        (_I('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>'), 'Competitor review'),
        (_I('<rect x="9" y="3" width="6" height="4" rx="1"/><rect x="3" y="17" width="6" height="4" rx="1"/><rect x="15" y="17" width="6" height="4" rx="1"/><path d="M12 7v5M6 17v-3h12v3"/>'), 'Website map'),
        (_I('<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 9v12"/>'), 'Page structure')]) +
    '</div><div><small>Design</small>' + _steps([
        (_I('<circle cx="13.5" cy="6.5" r="1.5"/><circle cx="17.5" cy="10.5" r="1.5"/><circle cx="8.5" cy="7.5" r="1.5"/><circle cx="6.5" cy="12.5" r="1.5"/><path d="M12 2a10 10 0 0 0 0 20c1 0 2-.9 2-2 0-1.1-1-1.6-1-2.6 0-1 .9-1.4 2-1.4h2.5A4.5 4.5 0 0 0 22 11.5C22 6.3 17.5 2 12 2Z"/>'), 'Moodboard'),
        (_I('<path d="M12 3l2.5 5.5L20 9l-4 4 1 6-5-3-5 3 1-6-4-4 5.5-.5Z"/>'), 'Visual direction'),
        (_I('<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 21h8M12 18v3"/>'), 'Page designs'),
        (_I('<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>'), 'Shared parts'),
        (_I('<path d="M4 12v7a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7"/><path d="M16 6l-4-4-4 4M12 2v13"/>'), 'Figma handover')]) +
    '</div></div></div>', 'red', 'gplanw')

# competitor review: four IKS centres at other IITs, checked on their public pages (Dec 2026)
CMP_ROWS = [('Own site and visual identity', [OK_, PART, NO_, NO_], OK_),
            ('Programme information', [PART, PART, PART, PART], OK_),
            ('Key dates and an apply action', [NO_, NO_, NO_, NO_], OK_),
            ('Faculty profiles', [PART, PART, PART, PART], OK_),
            ('Events and news', [PART, PART, NO_, NO_], OK_)]
CMP = ('<div class="gcmp"><span class="gtag inl">Competitor review</span><h4>Checked <em>4</em> similar<br>centre websites</h4>'
       '<div class="tbl"><div class="tr th"><span></span>' + ''.join(f'<span class="nm">IIT {n}</span>' for n in ['Madras', 'Guwahati', 'Kharagpur', 'Dharwad']) + '<span class="me">CTIKS</span></div>'
       + ''.join(f'<div class="tr"><span class="k">{X(k)}</span>' + ''.join(f'<span>{v}</span>' for v in vs) + f'<span class="me">{me}</span></div>' for k, vs, me in CMP_ROWS)
       + f'</div><p class="leg">{OK_}Yes {PART}Partly {NO_}No · Indian Knowledge Systems centres at other IITs, from their public pages.</p></div>')

def _node(t, sub=(), on=True):
    s = ''.join(f'<span class="{"" if d else "off"}">{X(x)}</span>' for x, d in sub)
    return f'<div class="gsm-c"><b class="{"" if on else "off"}">{X(t)}</b>{s}</div>'
SITEMAP = ('<div class="gsm"><span class="gtag inl">Website map</span><h4><em>6</em> sections,<br>one clear home each</h4>'
           '<div class="tree"><span class="root">Home</span><div class="row">'
           + _node('About us', [('Logo', 1), ('Motto', 1), ('Vision and mission', 1)])
           + _node('People', [('Core faculty', 1), ('Associate faculty', 1), ('Faculty profile', 1)])
           + _node('Research', [('Areas of interest', 0)], on=False)
           + _node('Academics', [('Ph.D.', 1), ('M.Sc.', 1)])
           + _node('Activities', [('News', 1), ('Announcements', 1), ('Events', 1), ('Campus updates', 1)])
           + _node('Contact us', [('Office address', 1), ('How to reach', 1), ('Map', 1)])
           + '</div></div><p class="leg"><i class="d on"></i>Designed in Figma <i class="d"></i>Planned for later</p></div>')

STRUCT = ('<div class="gws"><div class="txt"><span class="gtag inl">Page structure</span><h4>Structure first,<br>style second</h4>'
          '<ol>' + ''.join(f'<li><b>{i:02d}</b>{X(t)}</li>' for i, t in enumerate(['Header with both emblems', 'Short menu', 'Motto and one action', 'Three paths, as cards', 'Upcoming event', 'Recent announcements', 'Footer with quick links'], 1)) +
          '</ol></div><div class="pg"><img src="@@cs:cs_gf_wire_home_full@@" alt="Wireframe of the home page, generated from the Figma layers"></div></div>')

COMPARE = ('<div class="gcmpw"><span class="gtag inl">Structure → design</span>'
           '<div class="ccmp media gcm" style="--p:50%">' + pic('cs_gf_home_top', 'The designed home page') +
           '<img class="b4" src="@@cs:cs_gf_wire_home_top@@" alt="The home page structure">'
           '<span class="pill l">Structure</span><span class="pill r">Design</span><input type="range" min="0" max="100" value="50" step="1" aria-label="Compare the structure and the design">'
           f'<span class="cbar" aria-hidden="true"><i>{I_LR}</i></span></div></div>')

def carousel(slides, cls=''):
    dots = ''.join(f'<button type="button" class="d{" on" if i == 0 else ""}" data-go="{i}" aria-label="Slide {i + 1}"></button>' for i in range(len(slides)))
    return (f'<div class="card gcar rv {cls}" data-i="0" data-n="{len(slides)}"><div class="gcv"><div class="gct">'
            + ''.join(f'<div class="gcs">{s}</div>' for s in slides) +
            f'</div></div><div class="gcn"><button type="button" data-dir="-1" aria-label="Previous">{I_BACK}</button><span class="dots">{dots}</span>'
            f'<button type="button" data-dir="1" aria-label="Next">{I_BACK}</button></div></div>')

ICONTILE = tile('<div class="gico"><h5>Icons</h5><div class="g">' + ''.join(
    f'<span style="--i:{i}"><svg viewBox="0 0 {w} {h}" aria-hidden="true">{p}</svg><small>{X(n)}</small></span>' for i, (n, w, h, p) in enumerate(ICONS))
    + f'<span style="--i:7" class="mk">{SUN}<small>Events mark</small></span><span style="--i:8" class="mk">{LOTUS}<small>Lotus mark</small></span></div></div>', 'cream', 'sq')

PAL = [('सिंदूर', 'Sindoor', '#AA1313', 'Buttons, titles, banners'), ('कुमकुम', 'Kumkum', '#820D0D', 'Header and menu text'),
       ('हल्दी', 'Haldi', '#FFCB65', 'Motto and highlights'), ('चंदन', 'Chandan', '#FFF7ED', 'Page background'),
       ('मलाई', 'Malai', '#FFE8C8', 'Menu bar'), ('काजल', 'Kajal', '#1A1A1A', 'Text on light buttons')]
PALTILE = tile('<div class="gpal"><h5>Colour</h5><div class="sw">' + ''.join(
    f'<span style="--c:{c};--i:{i}"><i>{dv}</i><b>{n}</b><small>{c}</small><em>{X(u)}</em></span>' for i, (dv, n, c, u) in enumerate(PAL)) + '</div></div>', 'paper', 'sq')

MOOD = tile('<div class="gmood"><div class="mh"><span class="gtag inl">Moodboard</span><h4>Temple stone, block print,<br>manuscripts and pigments</h4></div><div class="mg">'
            f'<figure class="m1"><img src="@@cs:cs_gf_mb_temple@@" alt=""><figcaption>Temple hall</figcaption></figure>'
            f'<figure class="m2"><img src="@@cs:cs_gf_mb_pattern@@" alt=""><figcaption>Block print</figcaption></figure>'
            f'<figure class="m3"><img src="@@cs:cs_gf_mb_notes@@" alt=""><figcaption>Manuscripts</figcaption></figure>'
            f'<figure class="m4"><img src="@@cs:cs_gf_mb_arch@@" alt=""><figcaption>Arches</figcaption></figure>'
            f'<figure class="m5"><img src="@@cs:cs_gf_mb_campus@@" alt=""><figcaption>Campus sketch</figcaption></figure>'
            f'<figure class="m6 sw"><span style="background:#AA1313"></span><span style="background:#FFCB65"></span><span style="background:#FFF7ED"></span><figcaption>Pigments</figcaption></figure>'
            f'<figure class="m7 dv"><span>ज्ञानमयं तपः</span><figcaption>Devanagari</figcaption></figure>'
            f'<figure class="m8"><img src="@@cs:cs_gf_mb_workshop@@" alt=""><figcaption>People</figcaption></figure>'
            '</div></div>', 'paper', 'gmoodw')

HERO_MON = tile(browser('cs_gf_ff_home', 'The home page first screen: the Sanskrit motto over a carved temple hall'), 'paper', 'gbrw ghome', 'Home, first screen')

BTNS = tile('<div class="gbtn">'
            f'<span class="b by">{cusp(184, "#FFCB65")}<b>KNOW MORE {CHEV}</b></span>'
            f'<span class="b br">{cusp(184, "#AA1313")}<b>REGISTER {CHEV}</b></span>'
            f'<span class="b bw">{cusp(186, "#FFFFFF", "#E7D3C2")}<b class="k">Apply Now {ARR}</b></span>'
            '<span class="cur" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 3l14 8-6 1.6L9.6 19Z" fill="#171717" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/></svg></span>'
            '</div><p class="gcap2">Cusped-arch buttons: one shape for every action</p>', 'cream', 'gbtnw')

TYPE = tile('<div class="gtype">'
            '<div class="ts rr"><b>UPCOMING EVENTS</b><small><em>Red Rose</em>Section titles, letter-spaced</small></div>'
            '<div class="ts ms"><b>Eligibility and admission</b><small><em>Montserrat</em>Body and interface</small></div>'
            '<div class="ts co"><b>Knowledge as disciplined pursuit</b><small><em>Cormorant Italic</em>Accent lines</small></div>'
            '<div class="ts la"><b>ज्ञानमयं तपः</b><small><em>Laila</em>Devanagari motto</small></div>'
            '</div>', 'cream', 'gtypew', 'Typography')

EVT = tile(f'<div class="gevt">{pic("cs_gf_evcard", "Upcoming event card")}</div>', 'cream', 'sq', 'Event card')
ANN = tile(f'<div class="gann">{pic("cs_gf_ann_c", "Recent announcements")}<span class="sweep" aria-hidden="true"></span></div>', 'paper', 'sq', 'Announcements')

CARDS = tile('<div class="gcards">'
             f'<button type="button" class="c1" data-z="Programme card">{pic("cs_gf_card_prog", "Programme card")}</button>'
             f'<button type="button" class="c2" data-z="Faculty cards">{pic("cs_gf_card_fac", "Faculty cards")}</button>'
             f'<button type="button" class="c3" data-z="Activity card">{pic("cs_gf_card_act", "Activity card")}</button>'
             '</div>', 'paper', 'gcardsw', 'Cards')

NAV = [('About us', 580, 96, 'cs_gf_ban_about'), ('People', 724, 74, 'cs_gf_ban_people'), ('Academics', 995, 111, 'cs_gf_ban_academics'), ('Contact us', 1328, 117, 'cs_gf_ban_contact')]
NAVM = tile('<div class="gnav"><div class="nwin"><span class="gbar"><i></i><i></i><i></i><em>ctiks.iitb.ac.in</em></span><div class="nh">'
            + pic('cs_gf_header_clean', 'Header and menu')
            + ''.join(f'<span class="nul" style="--x:{x / 19.2:.2f}%;--w:{w / 19.2:.2f}%;--k:{i}"></span>' for i, (_, x, w, _) in enumerate(NAV))
            + '</div><div class="nbn">' + ''.join(f'<img src="@@cs:{k}@@" alt="{A_(n)} page banner" style="--k:{i}">' for i, (n, _, _, k) in enumerate(NAV))
            + '</div></div></div><p class="gcap2">One header and one banner pattern on every page</p>', 'red', 'gnavw')

ACT = tile(browser('cs_gf_ff_activities', 'Activities page: filters, search and the news feed'), 'paper', 'gbrw', 'Activities')
FOOT = tile(tablet('cs_gf_foot', 'Footer with quick links and both emblems'), 'red', 'gtabw', 'Footer')

PHONES = tile('<div class="gphs">' + ''.join(
    f'<figure style="--i:{i}">{phone(k, a)}<figcaption><b>{X(t)}</b>{X(s)}</figcaption></figure>' for i, (k, a, t, s) in enumerate([
        ('cs_gf_m_home', 'Home on a phone', 'Home', 'Motto and one action'),
        ('cs_gf_m_menu', 'Menu on a phone', 'Explore CTIKS', 'Full-screen menu'),
        ('cs_gf_m_phd', 'Ph.D. page on a phone', 'Ph.D.', 'Apply Now on the first screen'),
        ('cs_gf_m_cards', 'Programme cards on a phone', 'Programmes', 'Cards in one column')]))
    + '</div>', 'cream', 'gphsw')

HOMEFULL = tile(browser('cs_gf_p_home', 'The full home page', auto=True, speed=95, cls='gtall'), 'red', 'gfullw', 'The finished home page')

OUT = ('<div class="cg">' + ''.join(f'<div class="card mc"><small class="eyebrow">{a}</small><b>{b}</b><p>{c}</p></div>' for a, b, c in [
    ('For students', 'Dates up front', 'Key dates, eligibility and Apply Now sit at the top of each programme page.'),
    ('For researchers', 'Faculty you can find', 'Every faculty card and profile follows the same structure.'),
    ('For the centre', 'Room to grow', 'News, announcements and events each have a ready place.'),
    ('For everyone', 'One look, every page', 'The same header, banners and cards make the site easy to learn.')]) + '</div>')

# ---------------------------------------------------------------- the page
def page_gf():
    c = CT; p = 'ct'; slug = 'ctiks'
    tags = ''.join(f'<span class="tg"><i style="background:var(--acc)"></i>{X(s)}</span>' for s in c['tags'])
    meta = ''.join(f'<div><dt>{X(a)}</dt><dd>{X(b)}</dd></div>' for a, b in c['meta'])
    info = ''
    for h, kind, val in c['info']:
        if kind == 'list': v = '<div class="cl">' + spans(val) + '</div>'
        elif kind == 'chips': v = '<div class="cc">' + spans(val) + '</div>'
        else: v = '<div class="ck2">' + ''.join(f'<a href="{u}" target="_blank" rel="noopener">{X(l)}{I_OUT}</a>' for u, l, dl in val) + '</div>'
        info += f'<div><h4>{X(h)}</h4>{v}</div>'
    bg, acc = TONE[p]

    about = ('<p class="clead">The Centre for Traditional Indian Knowledge and Skills (CTIKS) at IIT Bombay studies India\'s traditional knowledge systems. '
             'It runs a Ph.D. programme, research and community outreach.</p>'
             + H('The brief', big=False) +
             P('CTIKS needed its first website. Most visitors come with one task: check Ph.D. eligibility, find a professor or see upcoming events.',
               'The site had to feel like part of IIT Bombay, and still show the centre\'s own identity, rooted in Indian tradition.')
             + H('Keep the structure academic. Let culture live in the details.') +
             P('The structure stays calm and familiar: a clear header, a short menu, consistent cards and readable type.',
               'The cultural layer sits on top: the Sanskrit motto, colours from Indian pigments and arch-shaped buttons, kept to the details.'))

    ux = (H('Help every visitor find their part fast', 'gf-ux-h')
          + P('CTIKS covers a lot: programmes, research, faculty, events and news. Each visitor needs only one part of it.',
              'I looked at how similar centres at other IITs present themselves, grouped the centre\'s content into a short website map, and set the structure of each page before any visual design.',
              'The result is a menu of six sections, each with one clear home, and pages that lead with what people come for.'))
    ui = (H('Give the centre a look rooted in Indian tradition', 'gf-ui-h')
          + P('A generic university look would say nothing about CTIKS. I built a moodboard from Indian craft and architecture instead.',
              'The colours come from traditional pigments: sindoor red for actions, haldi yellow for highlights and chandan cream for reading. Buttons borrow the cusped arch of temple doorways.',
              'Each motif has one job, so the pages feel Indian without becoming decoration.'))
    kit = (H('Give every page the same set of parts', 'gf-kit-h')
           + P('To keep nine pages consistent, I designed them from a small kit of parts.',
               'The header, menu, page banner, cards, buttons and footer appear on every page, in the same place and style.',
               'New pages can reuse the same parts, so the site can grow without starting over.'))
    mob = (H('Make it work on a phone', 'gf-mob-h')
           + P('On a phone, the header keeps both emblems, the menu folds into Explore CTIKS, and cards stack into one column.',
               'The key actions stay on the first screen, like Apply Now on the Ph.D. page.'))
    res = (H('A clear, rooted home for CTIKS', 'gf-res-h')
           + P('The centre now has a website that feels like IIT Bombay and like CTIKS at the same time.',
               'Students find dates, eligibility and Apply Now at the top of the programme pages. Faculty profiles share one structure, so expertise is easy to compare.',
               'Events, announcements and news each have a place ready as the centre grows. The site is live at ctiks.iitb.ac.in.'))
    chal = ('<p class="clead">An academic website with a cultural identity, for many kinds of visitors.</p>'
            + cards([('Many stakeholders', 'Faculty, staff and the institute', 'A centre at IIT Bombay has many voices. I agreed the structure first, so later feedback could focus on details.'),
                     ('Creativity vs. function', 'Indian, but easy to use', 'Motifs could easily take over. Each one got a single job, and the structure stays simple and familiar.'),
                     ('Lots of content', 'Rules, profiles and Sanskrit terms', 'Long admission rules and faculty CVs needed a home. Cards and page templates give each kind of content its place.'),
                     ('Two identities', 'Part of IIT Bombay, but its own', "Both emblems sit in the header, while the centre gets its own colours and motto.")]))
    learn = ('<p class="clead">Three lessons I took from this project.</p>'
             + decisions([('01', 'Stakeholders', 'Agree on structure before visuals', 'A sitemap and wireframes are easier to review together than a finished design.'),
                          ('02', 'Content first', 'Get real content early', 'Long eligibility rules and faculty CVs shaped the layouts more than any visual idea.'),
                          ('03', 'Developer handoff', 'Build from a kit of parts', 'A reusable header, banner and cards make the site easier to build and to grow.')]))

    chaps = (
        f'<section class="cchap" id="ov-{slug}" data-chap>{row("About the project", about)}{row("Project team", TEAM)}'
        f'<div class="cfw rv">{COVER}</div>{row("What I did", H("Website") + LINKS, rid="gf-web")}<div class="cfw rv">{PLAN}</div></section>'
        f'<section class="cchap" id="gf-ux" data-chap>{row("UX architecture", ux)}<div class="cfw">{carousel([CMP, SITEMAP, STRUCT, COMPARE])}</div></section>'
        f'<section class="cchap" id="gf-ui" data-chap>{row("UI design", ui)}<div class="cfw gstack">'
        + grid2(ICONTILE, PALTILE) + wide(MOOD) + wide(HERO_MON)
        + grid2(tile(phone('cs_gf_m_home', 'The home page on a phone'), 'haldi', 'sq', 'Phone'), tile(tablet('cs_gf_tab_phd', 'Ph.D. programme page: admissions card and dates'), 'cream', 'sq', 'Ph.D. programme'))
        + wide(tile(browser('cs_gf_ff_prof', 'Faculty profile page'), 'red', 'gbrw', 'Faculty profile')) + wide(TYPE) + grid2(EVT, ANN)
        + '</div></section>'
        f'<section class="cchap" id="gf-mob" data-chap>{row("Mobile experience", mob)}<div class="cfw gstack">' + wide(PHONES) + '</div></section>'
        f'<section class="cchap" id="ch-{slug}" data-chap>{row("Challenges", chal)}</section>'
        f'<section class="cchap" id="res-{slug}" data-chap>{row("Project results", res + OUT)}<div class="cfw gstack">' + wide(HOMEFULL) + '</div>'
        f'{row("What I learnt", learn, rid="gf-learn")}</section>')

    nav = ''.join(f'<button type="button" data-to="{t}">{n}</button>' for t, n in
                  [(f'ov-{slug}', 'Overview'), ('gf-ux', 'UX'), ('gf-ui', 'UI design'), ('gf-mob', 'Mobile'), (f'res-{slug}', 'Results')])
    return f'''<template id="tpl-{slug}"><div class="csx gf" style="--acc:{acc};--cvbg:{bg}">
<section class="band pband csb" data-band data-base="0.16"><div class="hero-bg" aria-hidden="true"></div><canvas class="glow" aria-hidden="true"></canvas>
<div class="wrap pb-in stagger" data-fade><div class="pb-l"><a class="btn light sm back" href="#/projects">{I_BACK}All projects</a>
<div class="cs-id">{LOGOS[p]}<h1>{c['title']}</h1></div><div class="tgs"><em>Services</em>{tags}</div></div>
<dl class="pb-r cmeta frost">{meta}</dl></div><canvas class="px" aria-hidden="true"></canvas></section>
<section class="sec1"><div class="wrap">
<div class="card cvid rv"><span class="media"><video src="@@csv:cs_{p}_reel@@" poster="@@cs:cs_{p}_poster@@" muted loop playsinline autoplay preload="auto" aria-label="{A_(slug)} showreel"></video></span></div>
{row('Project', '<div class="card cinfo">' + info + '</div>')}
{chaps}
</div></section>
<section class="sec"><div class="wrap">@@CTA@@</div></section>
<section class="sec"><div class="wrap"><div class="sh rv"><div><p class="eyebrow">Other work</p><h2 class="h2">Keep exploring<br><span>One more case study, a click away.</span></h2></div><a class="btn light sm" href="#/projects">All projects <svg viewBox="0 0 24 24"><path d="m9 18 6-6-6-6"/></svg></a></div><div class="lcs ow"></div></div></section>
<nav class="chn" aria-label="Chapters">{nav}</nav>
</div></template>'''
