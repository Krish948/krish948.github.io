from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from collections import Counter
import hashlib,json,re,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
BASE='https://krish948.github.io/'
class Parser(HTMLParser):
 def __init__(self): super().__init__(convert_charrefs=True);self.ids=[];self.links=[];self.h1=0;self.lang=None;self.meta={};self.canon=[];self.labels=[];self.articles=[];self.jsonld=[];self.ld=False;self.ldtext='';self.scripts=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='html':self.lang=a.get('lang')
  if tag=='h1': self.h1+=1
  if a.get('id'):self.ids.append(a['id'])
  if tag in ['a','link'] and a.get('href'):self.links.append(a['href'])
  if tag in ['script','img'] and a.get('src'):self.links.append(a['src'])
  if tag=='meta':self.meta[a.get('name') or a.get('property')]=a.get('content')
  if tag=='link' and a.get('rel')=='canonical':self.canon.append(a['href'])
  if tag=='img':assert 'alt' in a,'Missing image alt'
  if tag in ['button','input','dialog'] and a.get('aria-labelledby'):self.labels.extend(a['aria-labelledby'].split())
  if tag=='label' and a.get('for'):self.labels.append(a['for'])
  if a.get('aria-controls'):self.labels.extend(a['aria-controls'].split())
  if tag=='article' and a.get('data-category'):self.articles.append(a)
  if tag=='script' and a.get('type')=='application/ld+json':self.ld=True;self.ldtext=''
 def handle_data(self,data):
  if self.ld:self.ldtext+=data
 def handle_endtag(self,tag):
  if tag=='script' and self.ld:
   self.jsonld.append(json.loads(self.ldtext));self.ld=False
pages={p.relative_to(ROOT).as_posix():p for p in ROOT.rglob('*.html') if 'tests' not in p.parts}
parsers={}
for name,p in pages.items():
 parser=Parser();parser.feed(p.read_text());parsers[name]=parser
 assert parser.lang=='en' and parser.h1==1,(name,parser.h1)
 assert len(parser.ids)==len(set(parser.ids)),(name,'duplicate IDs',Counter(parser.ids))
 assert set(parser.labels)<=set(parser.ids),(name,'broken label')
 assert len(parser.canon)==1 and parser.canon[0].startswith(BASE),(name,'canonical')
 assert all(parser.meta.get(k) for k in ['description','og:title','og:description','og:image','twitter:card','viewport']),name
 assert parser.jsonld,name
print('PASS: all',len(pages),'HTML pages, unique IDs, headings, labels, metadata, JSON-LD')
count=0
for name,parser in parsers.items():
 for href in parser.links:
  u=urlsplit(href)
  if u.scheme or u.netloc:continue
  if u.path.startswith('/'): dest=ROOT/unquote(u.path.lstrip('/'))
  elif u.path:dest=(ROOT/name).parent/unquote(u.path)
  else:dest=ROOT/name
  dest=dest.resolve()
  if dest.is_dir():dest=dest/'index.html'
  assert dest.is_file(),(name,href,dest)
  if u.fragment:
   rel=dest.relative_to(ROOT).as_posix()
   if rel in parsers:assert unquote(u.fragment) in parsers[rel].ids,(name,href)
  count+=1
print('PASS:',count,'relative links/assets/anchors resolved')
d=json.loads((ROOT/'data.js').read_text().removeprefix('window.PORTFOLIO = ').rstrip().removesuffix(';'))
projects=d['projects'];assert len(projects)==10
assert len(parsers['index.html'].articles)==len(projects)
for p in projects:assert 'projects/'+p['id']+'.html' in pages
assert all(p.get('repo') is None or re.fullmatch(r'[\w.-]+',p['repo']) for p in projects)
print('PASS: 10 project cards, 10 matching case studies and safe repository names')
sha=hashlib.sha256((ROOT/'resume.pdf').read_bytes()).hexdigest()
assert (ROOT/'resume.pdf').read_bytes().startswith(b'%PDF-')
assert d['resume'].endswith(sha[:12]),d['resume']
assert all('resume.pdf?v='+sha[:12] in (ROOT/name).read_text() or name=='404.html' for name in pages)
print('PASS: exact current PDF hash and cache-busting version')
root=ET.parse(ROOT/'sitemap.xml').getroot();urls=[el.text for el in root.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')];assert len(urls)==15 and BASE in urls
assert 'Sitemap: '+BASE+'sitemap.xml' in (ROOT/'robots.txt').read_text()
assert (ROOT/'.nojekyll').exists()
print('PASS: sitemap, robots, no-Jekyll deployment marker')
for name in ['campusfix.webp','mango.webp','portfolio-qr.png','social-card.png']:
 assert (ROOT/'assets'/name).stat().st_size>100
print('PASS: all project imagery, sharing card and QR present')
assert 'prefers-reduced-motion:reduce' in (ROOT/'style.css').read_text()
print('PASS: reduced-motion stylesheet rules present')
