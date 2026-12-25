import base64, json, re, html, os
BA_PREVIEW=os.environ.get('BA_PREVIEW')=='1'
A='/home/claude/variation/a2/'; A3='/home/claude/variation/a3/'; C='/home/claude/site/portfolio-site/content/'
B='/home/claude/site/_base/'
src=open('/home/claude/variation/src5.html',encoding='utf-8').read()
# CTIKS case-study styles, with the CTIKS UI fonts (Devanagari subset to the glyphs used)
def _gf_css():
    import io as _io
    from fontTools import subset as _sub
    from fontTools.ttLib import TTFont as _TT
    def font(n):
        data=open('/home/claude/variation/gf/fonts/'+n+'.woff2','rb').read()
        if n=='ld':
            f=_TT(_io.BytesIO(data)); o=_sub.Options(); o.flavor='woff2'; o.layout_features=['*']
            s_=_sub.Subsetter(o); s_.populate(text='ज्ञानमयं तपः सिंदूर कुमकुम हल्दी चंदन मलाई काजल'); s_.subset(f); bb=_io.BytesIO(); f.save(bb); data=bb.getvalue()
        return 'data:font/woff2;base64,'+base64.b64encode(data).decode()
    return re.sub(r'@@gff:(\w+)@@',lambda m:font(m.group(1)),open('/home/claude/variation/gf/gf.css',encoding='utf-8').read())
assert src.count('/*@@GFCSS@@*/')==1
def _ba_css():
    MAP={'#1662df':'#13906a','#e6effc':'#e2f4ec','#082a5e':'#0d3b2c','#f3f6fc':'#f0f8f4','#f1f5fd':'#eef7f2','#eef4fe':'#eaf6f0','#536a8f':'#4d6b5f','#dfeafb':'#d6f0e2'}
    css=open('/home/claude/variation/gf/prepia3.css',encoding='utf-8').read()
    out=[]
    for sel,body in re.findall(r'([^{}@]+)\{([^{}]*)\}',css):
        b=body
        for k,v in MAP.items(): b=re.sub(re.escape(k),v,b,flags=re.I)
        b=re.sub(r'rgba\(22,\s*98,\s*223,',"rgba(19,144,106,",b)
        if b==body: continue
        sels=','.join('.csx.ba '+x.strip().replace('.csx ','') if not x.strip().startswith('.csx') else '.csx.ba'+x.strip()[4:] for x in sel.split(',') if x.strip())
        out.append(sels+'{'+b+'}')
    return '\n/* BeenAround: Prepia diagram classes in green */\n'+'\n'.join(out)+'\n#ov-beenaround .cg{grid-template-columns:repeat(2,minmax(0,1fr))}@media(max-width:560px){#ov-beenaround .cg{grid-template-columns:1fr}}\n'
src=src.replace('/*@@GFCSS@@*/',_gf_css()+(_ba_css() if BA_PREVIEW or '#/projects/beenaround' in open(C+'projects.json',encoding='utf-8').read() else ''))
MIME={'webp':'image/webp','woff2':'font/woff2','png':'image/png','jpg':'image/jpeg','mp4':'video/mp4'}
def b64(path): return f'data:{MIME[path.rsplit(".",1)[1]]};base64,'+base64.b64encode(open(path,'rb').read()).decode()
def uri(f): return b64(A+f)
def L(p): return json.load(open(C+p,encoding='utf-8'))
def img(path):
    n=path.split('/')[-1]
    n={'cs_dm_book.jpg':'s_book.webp','cpd.jpg':'sv_build.webp','cs_pe_after.webp':'sv_redesign.webp','cs_dm_cover.jpg':'sv_brand.webp'}.get(n,n)
    return uri(re.sub(r'\.(jpg|png)$','.webp',n))
home=L('home.json'); proj=L('projects.json'); ab=L('about.json'); pg=L('playground.json'); st=L('settings.json')
LOGO=json.load(open(A+'logos.json'))
pe_svg='<svg viewBox="0 0 136 136" style="width:58%;height:58%"><path fill="#fff" d="M0 0H100V36H36V100H0Z"/><path fill="#C7FB6E" d="M100 36H136V136H36V100H100Z"/></svg>'
cp_svg=open(A+'cp_logo.svg').read().strip()
sel={x['title']:x for x in home['selected']}
P=[]
# per project: logo, chip colours, home-card panel and picture, projects-page thumbnail (projects come from the CMS list, in its order)
PCFG={'ctiks':dict(logo=lambda:f'<img src="{uri("ct_mark.webp")}" alt="">',dots=['#b3261e','#c8932c'],panel='beige',url='ctiks.iitb.ac.in',shot='ct_shot.webp',thumb='th_ct.webp'),
      'payequity':dict(logo=lambda:pe_svg,dots=['#04392a','#7cc51f'],panel='lime',url='payequity',shot='pe_mobile.webp',thumb='th_pe.webp'),
      'prepia':dict(logo=lambda:f'<img src="{uri("pr_mark.webp")}" alt="">',dots=['#1662DF','#10AD69'],panel='blue',url='prepia',shot='pr_mobile.webp',thumb='th_pr2.webp'),
      'beenaround':dict(logo=lambda:f'<img src="{uri("ba_mark.webp")}" alt="">',bg='#ffffff',dots=['#1f8f5f','#f2b84b'],panel='sky',url='beenaround',shot=None,thumb='th_ba.webp')}
def pslug(x):
    l=x['link']
    if l.startswith('#/projects/'): return l[11:]
    return re.sub(r'[^a-z]','',x['title'].lower())
for x in proj['projects']:
    if BA_PREVIEW and x['title']=='BeenAround' and not x['link']: x=dict(x,link='#/projects/beenaround')
    k=pslug(x); c=PCFG[k]; s=sel[x['title']]
    if k=='beenaround' and x['link']: c=dict(c,shot='ba_mobile.webp',thumb='th_ba2.webp')  # with a case study: real screens on its cards
    P.append(dict(t=x['title'],short=s['desc'],d=x['desc'],tags=s['tags'].split(' · '),dots=c['dots'],
      y=x['year'],ind=x['industry'],link=x['link'],bg=c.get('bg',x['color']),logo=c['logo'](),
      panel=c['panel'],url=c['url'],shot=uri(c['shot']) if c['shot'] else '',thumb=uri(c['thumb'])))
LIVE_D={'Campus Pilot':'A school SaaS with role-based dashboards, designed and built as a working web app.','DigiMantra':'A rebrand and website refresh for an IT services company.'}
LIVE_T={'Campus Pilot':'cp.webp','DigiMantra':'dm.webp','BeenAround':'th_ba2.webp','Prepia':'th_pr2.webp','CTIKS, IIT Bombay':'th_ct.webp','Pay Equity':'th_pe.webp'}
_PB={p['t']:p for p in P}
def _live(l):
    n=l['name']; pp=_PB.get(n)
    if n=='Campus Pilot': lg=f'<span style="width:62%;height:62%;display:block">{cp_svg}</span>'
    elif pp: lg=pp['logo']
    else: lg=n[0]
    th=uri(LIVE_T[n]) if n in LIVE_T else img(l['preview'])
    bg=pp['bg'] if pp else l['color']
    if n=='DigiMantra': lg=f'<img src="{uri("dm_icon.webp")}" alt="">'; bg='#0a111b'
    return dict(t=n,d=l.get('desc') or LIVE_D.get(n,''),ind=l['tags'],dom=l['domain'],link=l['link'],bg=bg,live=True,k=l.get('type') or 'Product',thumb=th,logo=lg)
live=[_live(l) for l in home['live']]
tools=[dict(n=t['name'],use=t['use'],svg=LOGO.get(t['logo'],'')) for t in home['tools']]
svc=[dict({k:v for k,v in s.items() if k!='image'},link=(s['link'] if s['link'].startswith(('#/projects/','http')) else 'https://zeeshandesign.space/'+s['link'])) for s in home['services']]
pencil=open(A+'pencil.svg').read().strip().replace('<svg ','<svg style="width:20px;height:20px" ',1)
def jr(r):
    lg=r.get('logo') or ''
    logo=pencil if lg.endswith('icon-pencil.svg') else (f'<img src="{img(lg)}" alt="">' if lg else '')
    return dict(role=r['role'],org=r['org'],years=r['years'],letter=r.get('letter',''),color=('#efefea' if 'var(' in r['color'] else r['color']),logo=logo)
about=dict(tags=ab['tags'],stats=ab['stats'],experience=[jr(r) for r in ab['experience']],education=[jr(r) for r in ab['education']],steps=ab['steps'],
      outside=[dict(img=img(x['image']),caption=x['caption']) for x in ab['outsidePhotos']])
pgd={k:[dict(img=img(x['image']),title=x['title'],cat=x['category'],brief=x['brief']) for x in pg[k]] for k in ('design','ai')}
EMO=re.compile('[\u2600-\u27bf\U0001F000-\U0001FAFF\uFE0F]')
for x in home['life']: x['bubble']=EMO.sub('',x['bubble']).strip()
DATA=dict(email=st['email'],projects=P,live=live,tools=tools,services=svc,
      life=[dict(img=img(x['image']),caption=x['caption'],bubble=x['bubble']) for x in home['life']],about=about,pg=pgd)

# ======================= case studies: the original content, drawn with the new card system =======================
OLD={p: json.load(open(B+f,encoding='utf-8')) for p,f in [('ct','ctiks.json'),('cp','campus-pilot.json'),('dm','digimantra.json'),('pe','payequity.json')]}
def o(k): return OLD[k.split('-')[0]][k]
def X(s): return s if '<' in s else html.escape(s,quote=False)
def A_(s): return html.escape(s)
I_OUT='<svg viewBox="0 0 24 24"><path d="M7 7h10v10"/><path d="M7 17 17 7"/></svg>'
I_BACK='<svg viewBox="0 0 24 24"><path d="m12 19-7-7 7-7"/><path d="M19 12H5"/></svg>'
I_DOWN='<svg viewBox="0 0 24 24"><path d="M12 5v14"/><path d="m19 12-7 7-7-7"/></svg>'
I_CHECK='<svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg>'
I_LR='<svg viewBox="0 0 24 24"><path d="m9 6-6 6 6 6"/><path d="m15 6 6 6-6 6"/></svg>'
I_STEP='<svg viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
PANEL={'ct':'beige','pe':'lime','pr':'blue','ba':'sky'}
cur={'p':'pe'}
def pic(key,alt): return f'<img src="@@cs:{key}@@" alt="{A_(alt)}" decoding="async">'
def img_(key,alt,lazy=True): return pic(key,alt)
def row(label,body,sub=False,rid=None):
    lab=f'<p class="eyebrow cr-l">{X(label)}</p>' if label else '<span class="cr-l"></span>'
    i=f' id="{rid}"' if rid else ''
    return f'<div class="cr{" sub" if sub else ""}"{i}>{lab}<div class="cr-b rv">{body}</div></div>'
def text(h3,ps,hid=None,extra=''):
    a=f' id="{hid}"' if hid else ''
    out=f'<h3 class="ch"{a}>{X(h3)}</h3>' if h3 else ''
    out+=''.join(f'<p class="cp">{X(p)}</p>' for p in ps)
    return out+extra
def cards(items): return '<div class="cg">'+''.join(f'<div class="card mc"><small class="eyebrow">{X(a)}</small><b>{X(b)}</b><p>{X(c)}</p></div>' for a,b,c in items)+'</div>'
def fig(*figs,cap=None,kind=''):
    two=' two' if kind in ('cs-pair','cs-2') else ''
    return f'<div class="cfw rv"><div class="cfig{two}">{"".join(figs)}</div>{f"<p class=ccap>{X(cap)}</p>" if cap else ""}</div>'
def im(key,alt,cls='',z=None): return f'<button type="button" class="card cim" data-z="{A_(z or alt)}"><span class="media">{pic(key,alt)}</span></button>'
def strip(items,cap,ar=16/9):
    tiles=''.join(f'<button type="button" class="card st" data-z="{A_(alt)}"><span class="media">{pic(k,alt)}</span></button>' for k,alt in items)
    dur=round(len(items)*(300*ar+14)/45)
    return f'<div class="cfw rv"><div class="cstrip" style="--ar:{ar:.3f}"><div class="tr" style="--d:{dur}s">{tiles}</div></div><p class="ccap">{X(cap)}</p></div>'
def site(key,alt,cap):
    return (f'<div class="cfw rv"><div class="card cwin"><div class="bar"><i></i><i></i><i></i><span>payequity.in</span></div>'
            f'<button type="button" class="cauto media" data-z="{A_(alt)}">{pic(key,alt)}</button></div><p class="ccap">{X(cap)}</p></div>')
def compare(before,after,cap):
    return (f'<div class="cfw rv"><div class="card cwin"><div class="bar"><i></i><i></i><i></i><span>payequity.in · before and after</span></div>'
            f'<div class="ccmp media" style="--p:50%">{pic(after[0],after[1])}<img class="b4" src="@@cs:{before[0]}@@" alt="{A_(before[1])}">'
            f'<span class="pill l">Before</span><span class="pill r">After</span><input type="range" min="0" max="100" value="50" step="1" aria-label="Compare the old and the new design">'
            f'<span class="cbar" aria-hidden="true"><i>{I_LR}</i></span></div></div><p class="ccap">{X(cap)}</p></div>')
def phones(key,alt,cap,sides=(34,51)):
    side=lambda v:f'<div class="pf side" aria-hidden="true"><div class="pf-s"><img src="@@cs:{key}@@" alt="" style="--o:-{v}%"></div></div>'
    mid=f'<div class="pf"><button type="button" class="cauto pf-s" data-speed="110" data-z="{A_(alt)}">{pic(key,alt)}</button></div>'
    return f'<div class="cfw rv"><div class="card"><div class="panel {PANEL[cur["p"]]} cphones">{side(sides[0])}{mid}{side(sides[1])}</div></div><p class="ccap">{X(cap)}</p></div>'
def fullpage(key,alt,cap):
    return (f'<div class="cfw rv"><div class="card"><div class="panel {PANEL[cur["p"]]} cfull"><button type="button" class="cwin2" data-z="{A_(alt)}"><span class="bar"><i></i><i></i><i></i></span>{pic(key,alt)}</button></div></div>'
            f'<p class="ccap">{X(cap)}</p></div>')
def steps(items): return ''
def quote(s): return ''
def decisions(items): return '<div class="cdec">'+''.join(f'<div class="card dc"><span class="n">{X(n)}</span><div><small class="eyebrow">{X(e)}</small><b>{X(b)}</b><p>{X(p)}</p></div></div>' for n,e,b,p in items)+'</div>'
def vals(items): return '<div class="cvals">'+''.join(f'<span>{X(i)}</span>' for i in items)+'</div>'
def spans(items): return ''.join(f'<span>{X(i)}</span>' for i in items)
G={'o':o,'img':img_,'row':row,'text':text,'cards':cards,'fig':fig,'im':im,'strip':strip,'site':site,'compare':compare,'phones':phones,'fullpage':fullpage,'steps':steps,'quote':quote,'decisions':decisions,'vals':vals}
spec_src=open('/home/claude/variation/cs_specs.py',encoding='utf-8').read()
# render the Pay Equity spec with Pay Equity panels, then the CTIKS spec with CTIKS panels
a=spec_src.find('# ======================= CTIKS')
cur['p']='pe'; exec(spec_src[:a],G)
cur['p']='ct'; exec(spec_src[a:],G)
PE,CT=G['PE'],G['CT']
cur['p']='pr'; exec(open('/home/claude/variation/cs_prepia.py',encoding='utf-8').read(),G); PR=G['PR']
cur['p']='ba'; exec(open('/home/claude/variation/cs_beenaround.py',encoding='utf-8').read(),G); BA=G['BA']
BA_ON=any(p['link']=='#/projects/beenaround' for p in P)
LOGOS={'pe':'<span class="lg" style="background:#04392A">'+pe_svg+'</span>','ct':'<span class="lg" style="background:#F3E7D4"><img src="@@cs:cs_ct_mark@@" alt=""></span>','pr':'<span class="lg" style="background:#fff"><img src="@@cs:cs_pr_mark@@" alt=""></span>','ba':'<span class="lg" style="background:#fff"><img src="@@cs:cs_ba_mark@@" alt=""></span>'}
TONE={'pe':('#04392A','#3f8f1f'),'ct':('#FFF6ED','#b3261e'),'pr':('#E6EFFC','#1662DF'),'ba':('#E4F5EE','#13906a')}
def page(c):
    p=c['p']; slug=c['slug']
    tags=''.join(f'<span class="tg"><i style="background:var(--acc)"></i>{X(s)}</span>' for s in c['tags'])
    meta=''.join(f'<div><dt>{X(a)}</dt><dd>{X(b)}</dd></div>' for a,b in c['meta'])
    info=''
    for h,kind,val in c['info']:
        if kind=='list': v='<div class="cl">'+spans(val)+'</div>'
        elif kind=='chips': v='<div class="cc">'+spans(val)+'</div>'
        else: v='<div class="ck2">'+''.join(f'<a href="{u}" target="_blank" rel="noopener">{X(l)}{I_OUT}</a>' for u,l,dl in val)+'</div>'
        info+=f'<div><h4>{X(h)}</h4>{v}</div>'
    ab=c['about']; about=f'<p class="clead">{X(ab["lead"])}</p>'
    for h3,ps,cd in ab['parts']: about+=text(h3,ps)+(cards(cd) if cd else '')
    toc='<div class="ctoc">'+''.join(f'<div class="card"><span class="eyebrow">{X(g)}</span>'+''.join(f'<button class="tl" type="button" data-to="{to}">{X(l)}{I_DOWN}</button>' for to,l in links)+'</div>' for g,links in c['toc'])+'</div>'
    chaps=''.join(f'<section class="cchap" id="{cid}" data-chap>{body}</section>' for cid,name,body in c['chapters'])
    r=c['results']
    res=f'<p class="clead">{X(r["lead"])}</p>'+(f'<p class="cp" style="margin-top:18px">{X(r["p"])}</p>' if r.get('p') else '')+(cards(r['cards']) if r.get('cards') else '')+r.get('html','')
    learned=''
    if c.get('learned'):
        lab,lead,items=c['learned']; learned=row(lab,f'<p class="clead">{X(lead)}</p>'+decisions(items),rid=c.get('learn_id'))
    chal=''
    if c.get('challenges'):
        lead,items=c['challenges']; chal=f'<section class="cchap" id="ch-{slug}" data-chap>'+row('Challenges',f'<p class="clead">{X(lead)}</p>'+cards(items))+'</section>'
    gt,deliver,skills,tools,link=c['glance']
    li=''.join(f'<li>{I_CHECK}<span>{X(d)}</span></li>' for d in deliver)
    tl=f'<div><h4>Tools</h4><div class="cc">{spans(tools)}</div></div>' if tools else ''
    glance=(f'<div class="card cgl rv"><div><p class="eyebrow">At a glance</p><h3>{X(gt)}</h3><ul>{li}</ul></div>'
            f'<div class="r"><div><h4>Skills</h4><div class="cc">{spans(skills)}</div></div>{tl}<a class="btn light" href="{link[0]}" target="_blank" rel="noopener">{X(link[1])}{I_OUT}</a></div></div>')
    nav=f'<button type="button" data-to="ov-{slug}">Overview</button>'+''.join(f'<button type="button" data-to="{cid}">{html.escape(name)}</button>' for cid,name,_ in c['chapters'])+f'<button type="button" data-to="res-{slug}">Results</button>'
    bg,acc=TONE[p]
    title=c['title'].replace('<span>','<span>',1)
    return f'''<template id="tpl-{slug}"><div class="csx" style="--acc:{acc};--cvbg:{bg}">
<section class="band pband csb" data-band data-base="0.16"><div class="hero-bg" aria-hidden="true"></div><canvas class="glow" aria-hidden="true"></canvas>
<div class="wrap pb-in stagger" data-fade><div class="pb-l"><a class="btn light sm back" href="#/projects">{I_BACK}All projects</a>
<div class="cs-id">{LOGOS[p]}<h1>{title}</h1></div><div class="tgs"><em>Services</em>{tags}</div></div>
<dl class="pb-r cmeta frost">{meta}</dl></div><canvas class="px" aria-hidden="true"></canvas></section>
<section class="sec1"><div class="wrap">
<div class="card cvid rv"><span class="media"><video src="@@csv:cs_{p}_reel@@" poster="@@cs:cs_{p}_poster@@" muted loop playsinline autoplay preload="auto" aria-label="{A_(slug)} showreel"></video></span></div>
{row('Project','<div class="card cinfo">'+info+'</div>')}
<section class="cchap" id="ov-{slug}" data-chap>{row('About the project',about)}{c.get('key_fig','')}</section>
{row('What I did',toc)}
{chaps}
{chal}<section class="cchap" id="res-{slug}" data-chap>{row('Project results',res)}{r.get('fig','')}{learned}</section>
{glance}
</div></section>
<section class="sec"><div class="wrap">@@CTA@@</div></section>
<section class="sec"><div class="wrap"><div class="sh rv"><div><p class="eyebrow">Other work</p><h2 class="h2">Keep exploring<br><span>One more case study, a click away.</span></h2></div><a class="btn light sm" href="#/projects">All projects <svg viewBox="0 0 24 24"><path d="m9 18 6-6-6-6"/></svg></a></div><div class="lcs ow"></div></div></section>
<nav class="chn" aria-label="Chapters">{nav}</nav>
</div></template>'''
G.update(X=X,A_=A_,pic=pic,LOGOS=LOGOS,TONE=TONE,spans=spans,I_OUT=I_OUT,I_BACK=I_BACK,I_DOWN=I_DOWN,I_LR=I_LR,CT=CT)
exec(open('/home/claude/variation/gf/ct_gf.py',encoding='utf-8').read(),G)
CSTPL=G['page_gf']()+'\n'+page(PE)+'\n'+G['PRPOST'](page(PR))+('\n'+G['BAPOST'](page(BA)) if BA_ON else '')
if not BA_ON:  # no case study yet: no page or route for it
    src=src.replace('\n<main data-page="cs-beenaround" hidden></main>','').replace('|beenaround))?','))?')
else:  # footer: link the case study next to the others
    src=src.replace('<a href="#/projects/payequity">Pay Equity</a></div>','<a href="#/projects/payequity">Pay Equity</a><a href="#/projects/beenaround">BeenAround</a></div>',1)
CTA=('<div class="card pcta rv"><div class="panel"><p class="eyebrow">Open to new work</p><h2>Have an idea that needs to feel simple? Let\'s talk.</h2>'
     '<div class="acts"><a class="btn dark" href="mailto:@@EMAIL@@">Say hi <svg viewBox="0 0 24 24"><path d="m9 18 6-6-6-6"/></svg></a>'
     '<a class="btn light" href="@@RESUME@@" target="_blank" rel="noopener"><svg viewBox="0 0 24 24"><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/></svg>View resume</a></div></div></div>')
# case studies keep their original contact block; the rest of the site gets the new one
CTA_CS=CTA.replace('<p class="eyebrow">Open to new work</p><h2>Have an idea that needs to feel simple? Let\'s talk.</h2>','<p class="eyebrow">Available for thoughtful work</p><h2>Let\'s connect and cook something tasty together.</h2>')
assert CTA_CS!=CTA
src=src.replace('@@CSTPL@@',CSTPL.replace('@@CTA@@',CTA_CS)).replace('@@CTA@@',CTA)
# UI strip on the home page: the playground's design experiments; a picture that is not 4:5 gets its own edge colours around it
def _edge(n):
    """Strip tiles are 4:5 (portrait or square shots) or 5:4 (landscape). A shot that is not that shape shows whole, on its own edge colours."""
    from PIL import Image
    im=Image.open(A+n).convert('RGB');w,h=im.size;r=h/w;T=.8 if w>h*1.02 else 1.25
    if abs(r-T)<.03: return ''
    def avg(box):
        c=im.crop(box).resize((1,1),Image.BOX).getpixel((0,0));return 'rgb(%d,%d,%d)'%c
    if r<T: return 'linear-gradient(180deg,%s,%s)'%(avg((0,0,w,3)),avg((0,h-3,w,h)))
    return 'linear-gradient(90deg,%s,%s)'%(avg((0,0,3,h)),avg((w-3,0,w,h)))
def _name(path):
    n=path.split('/')[-1]
    n={'cs_dm_book.jpg':'s_book.webp','cpd.jpg':'sv_build.webp','cs_pe_after.webp':'sv_redesign.webp','cs_dm_cover.jpg':'sv_brand.webp'}.get(n,n)
    return re.sub(r'\.(jpg|png)$','.webp',n)
def _land(n):
    from PIL import Image
    w,h=Image.open(A+n).size; return w>h*1.02
DATA['strip']=[dict(img=img(x['image']),title=x['title'],cat=x['category'],brief=x['brief'],bg=_edge(_name(x['image'])),l=_land(_name(x['image']))) for x in pg['design'] if x.get('home')]
js=json.dumps(DATA,ensure_ascii=False).replace('</','<\\/')
src=src.replace('@@DATA@@',js)
for k,v in {'EMAIL':st['email'],'RESUME':st['resume'],'LINKEDIN':st['linkedin'],'INSTAGRAM':st['instagram'],'BEHANCE':st['behance']}.items():
    src=src.replace(f'@@{k}@@',v)
src=re.sub(r'@@cs:([\w]+)@@',lambda m:b64(A3+m.group(1)+'.webp'),src)
src=re.sub(r'@@csv:([\w]+)@@',lambda m:b64(A3+m.group(1)+'.mp4'),src)
def rep(m):
    f=m.group(1)
    if f.endswith('.svg'): return open(A+f,encoding='utf-8').read().strip()
    return uri(f)
out=re.sub(r'@@([\w.\-]+)@@',rep,src)
assert '@@' not in out, re.findall(r'@@[^@]{0,30}@@',out)[:3]
# every picture outside the scripts loads when it comes near the screen, and decodes off the main thread
def _lazy(html):
    parts=re.split(r'(<script\b.*?</script>)',html,flags=re.S)
    for k in range(0,len(parts),2):
        parts[k]=re.sub(r'<img(?![^>]*\bloading=)','<img loading="lazy" decoding="async"',parts[k])
    return ''.join(parts)
out=_lazy(out)
p='/home/claude/variation/out/Zeeshan-Portfolio-Final-2.html'
open(p,'w',encoding='utf-8').write(out); print(p,len(out)//1024,'KB')
