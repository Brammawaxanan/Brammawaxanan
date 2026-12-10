"""Render self-contained SVGs from the checked-in character plates and API snapshot."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/profile"
ART = ROOT / "assets/art"
INK, PALE, MUTED, CYAN = "#09111f", "#e0edfa", "#9fb7cf", "#7de2ed"
STYLE = """<style>
text{font-variant-numeric:tabular-nums}
@media (prefers-reduced-motion:no-preference){
.orbit{animation:orbit 55s linear infinite;transform-origin:155px 169px}
.shimmer{animation:shimmer 11s ease-in-out infinite}
.wave text:nth-child(7n){animation:wave 8s ease-in-out infinite}
@keyframes orbit{to{transform:rotate(360deg)}}
@keyframes shimmer{50%{opacity:.78}}
@keyframes wave{50%{transform:translateY(.65px)}}
}</style>"""
DEFS = """<defs>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M0 32V0H32" fill="none" stroke="#213044" stroke-width=".65"/></pattern>
<radialGradient id="halo"><stop stop-color="#223b53"/><stop offset="1" stop-color="#09111f"/></radialGradient>
<linearGradient id="edge"><stop stop-color="#80e4ed"/><stop offset=".6" stop-color="#4979b6"/><stop offset="1" stop-color="#9a89dc"/></linearGradient>
</defs>"""


def text(x,y,value,size=16,color=PALE,mono=False,extra=''):
    family = "monospace" if mono else "Arial, sans-serif"
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{color}" {extra}>{escape(str(value))}</text>'


def plate(name):
    source = (ART/f'{name}.svg').read_text()
    return source.split('</style>',1)[-1].rsplit('</svg>',1)[0]


def group(x,y,body,scale=1,cls=""):
    return f'<g transform="translate({x} {y}) scale({scale})"><g class="{cls}">{body}</g></g>'


def write(name,w,h,title,body):
    (OUT/f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title>{STYLE}{DEFS}<rect width="{w}" height="{h}" fill="{INK}"/>{body}</svg>\n')


def face():
    nodes=[(25,83),(61,56),(90,72),(111,36),(201,34),(254,64),(280,113)]
    neural = '<polyline points="'+' '.join(f'{x},{y}' for x,y in nodes)+'" fill="none" stroke="#56698b"/>'
    neural += ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#97a1d3"/>' for x,y in nodes)
    return ('<circle cx="155" cy="169" r="157" fill="url(#halo)"/>'
            '<circle cx="155" cy="169" r="150" stroke="#344963" fill="none"/>'
            '<circle class="orbit" cx="155" cy="169" r="155" stroke="url(#edge)" stroke-dasharray="89 273 2 16" fill="none"/>'
            +neural+'<g class="wave">'+plate('portrait')+'</g>')


def hero(s,mobile):
    w,h = (500,680) if mobile else (1080,470)
    body = f'<rect width="{w}" height="{h}" fill="url(#grid)"/>'
    body += text(26,34,'W / X     —     @waxan',15,CYAN,True)
    body += text(w-25,34,'COLOMBO  /  LK',13,MUTED,True,'text-anchor="end"')
    body += f'<path d="M26 51 H{w-26}" stroke="#34475e"/>'
    if mobile:
        body += group(142,62,face(),.7)
        x,y,scale=25,317,.77
    else:
        body += group(696,53,face(),1)
        x,y,scale=36,102,1
    body += group(x,y,plate('name'),scale,'shimmer') + group(x,y+78*scale,plate('surname'),scale,'shimmer')
    bottom=y+154*scale
    body += group(x,bottom+8,plate('role'),.91 if mobile else 1,'shimmer')
    body += text(x,bottom+65,'Building Intelligent Systems.',19,MUTED)
    body += text(x,bottom+90,'Transforming Data into Impact.',19,MUTED)
    bar=h-67
    body += f'<rect x="0" y="{bar}" width="{w}" height="67" fill="#101e30"/><path d="M0 {bar}H{w}" stroke="url(#edge)"/>'
    for i,(label,value) in enumerate([('PUBLIC REPOS',s['public_repositories']),('REPO STARS',s['stars']),('DATA THROUGH',s['through'])]):
        left=25+i*w/3
        body += text(left,bar+23,label,11,MUTED,True)+text(left,bar+49,value,17,CYAN,True)
    write('hero-mobile' if mobile else 'hero',w,h,'Brammawaxanan Sivanantharajah · AI/ML Engineer & Data Scientist',body)


def analytics(s):
    days=s['daily_contributions']
    body=text(26,31,'GITHUB  /  '+s['owner'],15,CYAN,True)
    body+=text(26,78,str(sum(days)),37)+text(26,105,'contributions',17,MUTED)
    body+=text(26,140,f"{s['since']}  —  {s['through']}",14,MUTED,True)
    body+='<g class="shimmer">'
    for i,n in enumerate(days):
        x,y=350+(i//7)*16,25+(i%7)*16
        color=('#23344a','#325575','#467fa2','#62b7ca',CYAN)[min(n,4)]
        body+=f'<rect x="{x}" y="{y}" width="12" height="12" rx="2" fill="{color}"><title>{n} contributions</title></rect>'
    body+='</g>'
    body+=text(350,159,'12 weeks · oldest → newest',12,MUTED,True)
    summary='   /   '.join(f'{k} {v}' for k,v in s['primary_languages'].items())
    body+=text(26,195,'Primary language by repository',15,PALE)
    # Each language gets its own label to stay legible as the collection grows.
    for i,(language,count) in enumerate(s['primary_languages'].items()):
        body+=text(26+(i%3)*185,222+(i//3)*23,f'{language}  {count}',14,MUTED,True)
    height=245+23*((len(s['primary_languages'])-1)//3)
    write('activity',590,height,f'{sum(days)} contributions during the latest 84 reported days. {summary}',body)


def workflow():
    labels=[('Ingest','Iris.csv'),('Inspect','Pairs & correlations'),('Prepare','Split & scale'),('Train','RBF-kernel SVM'),('Evaluate','Class metrics'),('Export','Saved model')]
    body=''
    for i,(label,detail) in enumerate(labels):
        x=30+(i%3)*194
        y=46+(i//3)*87
        body+=text(x,y,label,23)+text(x,y+24,detail,13,MUTED,True)
        if i%3<2:
            body+=text(x+145,y,'→',19,CYAN)
    body+='<path d="M552 57V85H15V116H23" fill="none" stroke="#577393" stroke-dasharray="3 4"/>'
    write('workflow',590,179,'Iris pipeline from data ingestion to model export',body)


def main():
    s=json.loads((ROOT/'data/activity.json').read_text())
    hero(s,False)
    hero(s,True)
    analytics(s)
    workflow()
    write('footer',800,72,'Waxan · Colombo, Sri Lanka',
          text(26,44,'W / X',24,CYAN,True)+'<path d="M134 36H493l9-7 8 13 9-22 9 16h40" stroke="url(#edge)" fill="none"/>'
          +text(598,42,'COLOMBO  /  LK',17,MUTED,True))


if __name__ == '__main__':
    main()
