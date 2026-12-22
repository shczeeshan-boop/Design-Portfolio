# Production build of the new portfolio: same page as build5.py, but images and videos are real files in assets/
import hashlib, os, re, shutil
OUT='/home/claude/variation/out/site/'
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'assets')
code=open('/home/claude/variation/build5.py',encoding='utf-8').read()
NEW_B64='''
_SEEN={}
def b64(path):
    ext=path.rsplit(".",1)[1]
    if ext=='woff2' or os.path.getsize(path)<2500:
        return f'data:{MIME[ext]};base64,'+base64.b64encode(open(path,'rb').read()).decode()
    if path in _SEEN: return _SEEN[path]
    data=open(path,'rb').read(); h=hashlib.sha1(data).hexdigest()[:8]
    base=os.path.basename(path).rsplit('.',1)[0]
    name=f'{base}.{h}.{ext}'
    open(OUT+'assets/'+name,'wb').write(data)
    _SEEN[path]='assets/'+name; return _SEEN[path]
'''
old_b64="def b64(path): return f'data:{MIME[path.rsplit(\".\",1)[1]]};base64,'+base64.b64encode(open(path,'rb').read()).decode()"
assert code.count(old_b64)==1
code=code.replace(old_b64,NEW_B64)
old_out="p='/home/claude/variation/out/Zeeshan-Portfolio-Final-2.html'\nopen(p,'w',encoding='utf-8').write(out); print(p,len(out)//1024,'KB')"
assert code.count(old_out)==1
code=code.replace(old_out,"RESULT['html']=out")
RESULT={}
exec(compile(code,'build5_prod','exec'),{'RESULT':RESULT,'OUT':OUT,'hashlib':hashlib,'os':os,'__name__':'__main__'})
out=RESULT['html']
# lazy-load the two images below the fold that were not lazy yet
n0=out.count('alt="${esc(x.title)}"')
out=out.replace('alt="${esc(x.title)}"','alt="${esc(x.title)}" loading="lazy"')
out=out.replace('alt="Convocation ceremony at Chitkara University"','alt="Convocation ceremony at Chitkara University" loading="lazy"')
# page details for search engines, link previews and the browser tab
head=('<link rel="canonical" href="https://zeeshandesign.space/">'
 '<meta name="theme-color" content="#f5f5f2">'
 '<link rel="icon" type="image/png" sizes="64x64" href="assets/favicon.png">'
 '<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">'
 '<meta property="og:type" content="website"><meta property="og:url" content="https://zeeshandesign.space/">'
 '<meta property="og:title" content="Mohammad Zeeshan · Product &amp; UX/UI Designer">'
 '<meta property="og:description" content="Mohammad Zeeshan, product and UX/UI designer based in Chandigarh.">'
 '<meta property="og:image" content="https://zeeshandesign.space/assets/og.jpg">'
 '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
 '<meta name="twitter:card" content="summary_large_image">')
anchor='<meta name="description" content="Mohammad Zeeshan, product and UX/UI designer based in Chandigarh.">'
assert out.count(anchor)==1
out=out.replace(anchor,anchor+head)
# visitor stats (Umami): added only when analytics.json holds the site's script address and website id
AJ='/home/claude/variation/analytics.json'
if os.path.exists(AJ):
    import json as _j, html as _h
    an=_j.load(open(AJ))
    tag=(f'<script defer src="{_h.escape(an["src"])}" data-website-id="{_h.escape(an["id"])}" data-auto-track="false" '
         f'data-domains="zeeshandesign.space" onload="window.__pvFlush&&window.__pvFlush()"></script>')
    if an.get('test'): tag=tag.replace(' data-domains="zeeshandesign.space"','')
    out=out.replace('</head>',tag+'</head>',1); print('analytics: on')
else: print('analytics: off (no analytics.json yet)')
open(OUT+'index.html','w',encoding='utf-8').write(out)
open(OUT+'.nojekyll','w').write('')
# tab icon and home-screen icon from the pixel character (crisp, nearest-neighbour), so every build has them
from PIL import Image as _I
_c=_I.open('/home/claude/variation/a2/zee_char.png').convert('RGBA');_c=_c.crop(_c.getbbox());_w,_h=_c.size
for _size,_name,_pad,_bg in [(64,'favicon.png',2,None),(180,'apple-touch-icon.png',18,(245,245,242,255))]:
    _s=(_size-2*_pad)/_h;_im=_c.resize((max(1,round(_w*_s)),_size-2*_pad),_I.NEAREST)
    _cv=_I.new('RGBA',(_size,_size),_bg or (0,0,0,0));_cv.paste(_im,((_size-_im.width)//2,_pad),_im);_cv.save(OUT+'assets/'+_name)
# link-preview image: reuse the saved one
if os.path.exists('/home/claude/variation/og.jpg'): shutil.copy('/home/claude/variation/og.jpg',OUT+'assets/og.jpg')
print('index.html',len(out)//1024,'KB | assets',len(os.listdir(OUT+'assets')),'files,',sum(os.path.getsize(OUT+'assets/'+f) for f in os.listdir(OUT+'assets'))//1024,'KB | playground lazy',n0)
