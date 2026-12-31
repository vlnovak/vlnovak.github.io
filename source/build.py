"""Writes every page of the website. Run: python3 build.py"""
import html,os
from scene import *
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')     # the site, one folder up
NAV=[('about','About'),('research','Research'),('publications','Publications'),('teaching','Teaching'),('talks','Talks'),('contact','Contact')]
SCH='https://scholar.google.com/citations?user=MD_bqS0AAAAJ';ORC='https://orcid.org/0000-0001-7890-4593';LI='https://www.linkedin.com/in/vlastimil-novak/';CV='CV_Vlastimil_Novak.pdf';LAB='https://biosciences.lbl.gov/profiles/vlastimil-novak'
SITE='https://vlnovak.github.io/';SHARE='Research scientist at Berkeley Lab studying plant–microbe interactions in the rhizosphere.'     # link previews
def page(name,title,body,desc):
    nav=''.join(f'<li><a href="{k}.html"{" aria-current=page" if k==name else ""}>{t}</a></li>' for k,t in NAV)
    open(OUT+name+'.html','w').write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Vlastimil Novak">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{SHARE}">
<meta property="og:url" content="{SITE}{"" if name=="index" else name+".html"}">
<meta property="og:image" content="{SITE}img/preview.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Illustrated block of soil with plants, roots and microbes, beside the name Vlastimil Novak">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto+Mono:wght@400;600;700&amp;family=Roboto+Slab:wght@400;600;700&amp;display=swap">
<link rel="stylesheet" href="style.css?v=@@CSSV">
</head>
<body>
<header>
<a class="name" href="index.html">Vlastimil Novak</a>
<nav aria-label="Main"><ul>{nav}</ul></nav>
<div class="ext"><a href="{SCH}">Scholar</a><a href="{ORC}">ORCID</a><a href="{LI}">LinkedIn</a><a href="{CV}">CV</a></div>
</header>
<main>
{body}
</main>
<footer><p>© 2026 Vlastimil Novak</p></footer>
</body>
</html>
''')
def head(t,lead,id,vb): return f'<section class="head"><div><h1>{t}</h1><p class="lead">{lead}</p></div>\n{icon(id,vb)}\n</section>'
def doi(d): return 'https://doi.org/'+d
def chipset(ids): return ''.join(f'<li><a data-id="{i}" href="{h}">{amp(t)}</a></li>' for k in ids for i,h,t,_ in L if i==k)
chips=f'<ul class="chips topics" aria-label="Research topics">{chipset(["roots","bacteria","phages","ecofab","veg","mushrooms"])}</ul>\n<ul class="chips" aria-label="More">{chipset(["me","plant","students","monarch"])}</ul>'

page('index','Vlastimil Novak',f'''<section class="intro">
<img src="img/vlastimil-novak.jpg" alt="Portrait of Vlastimil Novak" width="682" height="900">
<div>
<h1>Vlastimil Novak</h1>
<p>Hi, I’m a research scientist at Lawrence Berkeley National Laboratory.</p>
<p>I study the <strong>rhizosphere</strong>, the thin layer of soil around roots where plants, bacteria, fungi and viruses meet. My goal is to understand how chemical exchanges between plants and microbes affect plant nutrition and growth. In the lab, I build small ecosystems from the ground up to find out who does what and under what conditions.</p>
<p><strong>Explore the ecosystem below to discover my research.</strong></p>
</div>
</section>
<section class="world" aria-label="Interactive ecosystem">
{scene()}
{chips}
</section>
<script>
{{
const set=(id,on)=>['s-','l-','u-'].forEach(p=>document.getElementById(p+id)?.classList.toggle('on',on));
const clear=()=>document.querySelectorAll('.on').forEach(e=>e.classList.remove('on'));
for(const a of document.querySelectorAll('[data-id]')){{
  const show=()=>set(a.dataset.id,true),hide=()=>set(a.dataset.id,false);
  a.addEventListener('pointerenter',e=>{{if(e.pointerType!=='touch')show()}});
  // touch: hold shows the name, a quick tap always opens the page, even when the icon lifts from under the finger
  let t=0,x,y,open,held;
  a.addEventListener('pointerdown',e=>{{if(e.pointerType==='touch'){{clear();show();held=false;t=e.timeStamp;x=e.clientX;y=e.clientY}}}});
  a.addEventListener('pointerup',e=>{{held=e.pointerType==='touch'&&e.timeStamp-t>=500;if(e.pointerType==='touch'&&!held&&Math.hypot(e.clientX-x,e.clientY-y)<12)open=setTimeout(()=>location.href=a.getAttribute('href'),80)}});
  a.addEventListener('click',e=>{{clearTimeout(open);if(held)e.preventDefault();held=false}});
  for(const e of ['pointerleave','pointercancel','blur'])a.addEventListener(e,hide);
  a.addEventListener('focus',()=>{{if(a.matches(':focus-visible'))show()}});
}}
addEventListener('pageshow',clear);
const diver=document.getElementById('diver');
for(const e of ['pointerenter','mouseenter'])diver.addEventListener(e,()=>diver.classList.add('go'));
diver.addEventListener('animationend',e=>{{if(e.animationName==='dive')diver.classList.remove('go')}});
}}
</script>''','Vlastimil Novak, research scientist at Berkeley Lab studying plant–microbe interactions in the rhizosphere.')

px,py=P(*ME)
page('about','About | Vlastimil Novak',head('About me','I’m an experimental biologist, fascinated by life below ground.','me',f'{px-62:.0f} {py-106:.0f} 124 114')+'''
<section class="cols">
<div>
<p>During my undergraduate studies, I took a soil science course that changed how I saw soil: not just something plants grow in, but a living ecosystem. That idea still guides my work.</p>
<p>Today I study how plants and microbes share scarce resources, from wild soils to farm fields. To find the mechanisms, I rebuild small pieces of that world in the lab and follow the molecules.</p>
<h2>Tools I reach for</h2>
<ul class="tags"><li>Metabolomics</li><li>Stable isotopes</li><li>Fabricated ecosystems</li><li>Synthetic communities</li><li>R and Python</li></ul>
<p><a class="btn" href="CV_Vlastimil_Novak.pdf">Download CV (PDF)</a></p>
</div>
<ol class="path">
<li><b>2020 – now</b><span>Lawrence Berkeley National Laboratory</span><small>Research scientist, since 2024</small><small>Project scientist, 2022 – 2024</small><small>Postdoc, 2020 – 2022</small></li>
<li><b>2016 – 2020</b><span>PhD, Plant Nutrition</span><small>University of Copenhagen</small></li>
<li><b>2013 – 2016</b><span>MSc, Biology-Biotechnology</span><small>University of Copenhagen</small></li>
<li><b>2010 – 2013</b><span>BSc, Agroecology: Plant Biotechnology</span><small>Mendel University in Brno</small></li>
</ol>
</section>''','About Vlastimil Novak.')

vx,vy=P(474,275)
ex,ey=P(165,425)
def topic(id,t,txt,ic,vb,papers):
    li=''.join(f'<li><a href="{doi(d)}">{n}</a><small>{j}, {"first author" if f else "co-author"}</small></li>' for n,j,d,f in papers)
    return f'<section class="topic" id="{id}">\n{icon(ic,vb)}\n<div><h2>{t}</h2><p>{txt}</p><ul class="papers">{li}</ul></div>\n</section>\n'
page('research','Research | Vlastimil Novak','<section class="plainhead"><h1>Research</h1><p class="lead">How do plants and microbes exchange resources, and how can we use this to improve plant performance?</p></section>\n'
+topic('exudates','What roots release','Roots release a mix of molecules into the soil. In the model grass <i>Brachypodium</i>, the form and supply of nitrogen change that mix, and some of the molecules affect how soil bacteria grow.','roots',f'{EU[0]-88:.0f} {EU[1]-82:.0f} 176 164',
[('Nitrogen form and starvation modulate root exudation','Science Advances, 2024','10.1126/sciadv.adg7888',1)])
+topic('microbes','How microbes respond','I exposed prairie soil microbes to root exudates from six plant species and tracked how the communities and molecules changed. I also co-authored work showing that dopamine from roots favors some bacteria over others.','bacteria',f'{BU[0]-88:.0f} {BU[1]-68:.0f} 176 136',
[('Microbial responses to exudates of prairie plants','Scientific Data, 2026','10.1038/s41597-026-08717-8',1),('Dopamine in rhizosphere microbiome assembly','Nature Communications, 2026','10.1038/s41467-026-76211-1',0),('What microbes want: the Web of Microbes Agent','Preprint, 2026','10.64898/2026.02.23.707520',0)])
+topic('phages','Phages and plant nitrogen','When a virus bursts a soil bacterium, does the plant get the nitrogen? In our experiment, the grass took up some nitrogen from bacteria broken by sound waves, but little or none from bacteria killed by phages.','phages',f'{PU[0]-82:.0f} {PU[1]-64:.0f} 164 128',
[('Virocell necromass provides limited plant nitrogen','Plant, Cell &amp; Environment, 2025','10.1111/pce.15456',1)])
+topic('reproducible','Same experiment, consistent results','I led a study in which five laboratories ran the same plant–microbiome experiment with shared protocols and <a href="https://eco-fab.org">EcoFAB 2.0</a> devices. All five saw consistent changes in the plants, root exudates and bacterial communities.','ecofab',f'{ecoS(ex-112,ey-156)[0]:.0f} {ecoS(ex-112,ey-156)[1]:.0f} 193 193',
[('Breaking the reproducibility barrier','PLOS Biology, 2025','10.1371/journal.pbio.3003358',1),('STREAMS reporting guidelines','Nature Microbiology, 2025','10.1038/s41564-025-02186-2',0),('EcoBOT automated plant phenotyping','Frontiers in Plant Science, 2025','10.3389/fpls.2025.1633557',0)])
+topic('isotopes','Is it really organic?','Fertilizer leaves an isotopic fingerprint in crops. In my PhD, I used it to help tell organic from conventional potatoes, carrots and cabbage. In a diet study I co-authored, fertilizer type even shifted nitrogen isotopes in people’s blood.','bed',f'{vx-110:.0f} {vy-80:.0f} 226 146',
[('Authenticity testing of organic vegetables','Food Chemistry, 2019','10.1016/j.foodchem.2019.03.125',1),('What controls oxygen isotopes in sulfate','Plant, Cell &amp; Environment, 2020','10.1111/pce.13877',1),('Fertilizer type and nitrogen isotopes in human blood','J. Agric. Food Chem., 2022','10.1021/acs.jafc.1c04418',0)])
+f'''<section class="topic" id="ongoing">
{icon('mushrooms',f'{P(*MC[1][:2])[0]-60:.0f} {P(*MC[1][:2])[1]-80:.0f} 150 128')}
<div><h2>Ongoing work</h2><p>Not published yet.</p>
<ul class="papers"><li><b>Fungi</b><small>Which molecules they release, alone and with plants</small></li><li><b>Serpentine soils</b><small>Field sampling and microbial isolates from California</small></li><li><b><i>Camelina</i></b><small>How genotype and nitrogen shape an oilseed crop’s metabolism</small></li></ul></div>
</section>''','Research topics of Vlastimil Novak: root exudates, microbial responses, phages, reproducibility and isotopes.')

PUB=[('2026',[('Microbial exometabolite responses to root exudates from tallgrass prairie plants','Scientific Data','10.1038/s41597-026-08717-8',1),
('Insights into the role of dopamine in rhizosphere microbiome assembly','Nature Communications','10.1038/s41467-026-76211-1',0),
('What microbes want: exploring microbial substrate preferences with the Web of Microbes Agent','Preprint','10.64898/2026.02.23.707520',0)]),
('2025',[('Breaking the reproducibility barrier with standardized protocols for plant–microbiome research','PLOS Biology','10.1371/journal.pbio.3003358',1),
('Virocell necromass provides limited plant nitrogen and elicits rhizosphere metabolites that affect phage dynamics','Plant, Cell & Environment','10.1111/pce.15456',1),
('STREAMS guidelines: standards for technical reporting in environmental and host-associated microbiome studies','Nature Microbiology','10.1038/s41564-025-02186-2',0),
('EcoBOT: an AI/ML enabled automated phenotyping capability for model plants','Frontiers in Plant Science','10.3389/fpls.2025.1633557',0),
('Dopamine biosynthesis in plants','Preprint','10.64898/2025.12.10.693491',0)]),
('2024',[('Reproducible growth of Brachypodium in EcoFAB 2.0 reveals that nitrogen form and starvation modulate root exudation','Science Advances','10.1126/sciadv.adg7888',1),
('Cynipid wasps systematically reprogram host metabolism and restructure cell walls in developing galls','Plant Physiology','10.1093/plphys/kiae001',0)]),
('2023',[('Gibberellin and abscisic acid transporters facilitate endodermal suberin formation in Arabidopsis','Nature Plants','10.1038/s41477-023-01391-3',0)]),
('2022',[('Fertilizer type affects stable isotope ratios of nitrogen in human blood plasma','Journal of Agricultural and Food Chemistry','10.1021/acs.jafc.1c04418',0),
('Leaf morphology and stable isotope ratios of carbon and nitrogen in Acacia senegal trees','Trees','10.1007/s00468-021-02206-8',0)]),
('2020',[('The oxygen isotopic signature of soil- and plant-derived sulphate is controlled by fertilizer type and water source','Plant, Cell & Environment','10.1111/pce.13877',1)]),
('2019',[('Authenticity testing of organically grown vegetables by stable isotope ratio analysis of oxygen in plant-derived sulphate','Food Chemistry','10.1016/j.foodchem.2019.03.125',1)]),
('2017',[('An NPF transporter exports a central monoterpene indole alkaloid intermediate from the vacuole','Nature Plants','10.1038/nplants.2016.208',0)])]
def pub(t,j,d,f):
    return f'<li{" class=first" if f else ""}><a href="{doi(d)}">{html.escape(t)}</a><small>{html.escape(j)}{", first author" if f else ""}</small></li>\n'
page('publications','Publications | Vlastimil Novak',head('Publications',f'A green leaf marks first-author papers. The full record is on <a href="{SCH}">Google Scholar</a>.','plant',f'{P(468,468)[0]-88:.0f} {P(468,468)[1]-150:.0f} 176 166')+'\n<section class="pubs">\n'+''.join(f'<div><h2>{y}</h2><ul>\n{"".join(pub(*p) for p in l)}</ul></div>\n' for y,l in PUB)+'</section>','Publications by Vlastimil Novak.')

gx,gy=P(140,185)
page('teaching','Teaching | Vlastimil Novak',head('Teaching and mentoring','A small ecosystem on the bench is a very good teacher.','students',f'{SX-82:.0f} {SY-112:.0f} 164 126')+'''
<section class="nums"><p><b>125+</b>high school students over six summers in Berkeley Lab’s <a href="https://k12education.lbl.gov/programs/high-school/BLDAP">Director’s Apprenticeship Program</a></p><p><b>15</b>high school teachers in a hands-on workshop</p><p><b>4</b>MSc theses supervised</p></section>
<section class="proj"><h2>For the classroom</h2><p>I develop fabricated-ecosystem modules for high schools. I also provided materials and protocol advice for Prof. Jill Bouchard’s introductory biology course at Los Medanos College.</p></section>
<section class="proj"><h2>In the community</h2><p>I have hosted more than 60 Antioch High students at Berkeley Lab with <a href="https://www.biotechpartners.org">Biotech Partners</a>, a nonprofit that opens doors to biotechnology careers.</p></section>
<section class="proj"><h2>At the university</h2><p>Lectures and lab exercises in Plant Ecophysiology, an MSc course at the University of Copenhagen.</p></section>
<section class="proj"><h2>In the lab</h2><p>I mentor students from high school to MSc level. Several are co-authors on our papers. In 2026, I hosted a month-long intern from <a href="https://latitudehigh.org">Latitude High</a> in Oakland.</p></section>''','Teaching and mentoring by Vlastimil Novak.')

mx,my=P(MX,MY)
def tl(y,t,w): return f'<li><b>{y}</b><span>{t}</span><small>{w}</small></li>\n'
page('talks','Talks and media | Vlastimil Novak',head('Talks and media','Spreading the spores.','mushrooms',f'{P(*MC[1][:2])[0]-60:.0f} {P(*MC[1][:2])[1]-80:.0f} 150 128')+'\n<section class="cols"><div><h2>Selected talks</h2><ol class="path">\n'+tl(2026,'Roots tick to the tune of nitrogen','Invited seminar, UC Berkeley')+tl(2025,'Ring trial with EcoFAB 2.0 devices','Invited talk, EcoFAB Meeting, Asilomar')+tl(2024,'Reproducible methods for plant–microbiome research','Keynote, JGI User Meeting')+tl(2023,'Collaborative rhizosphere research with EcoFAB 2.0','Invited talk, IS-MPMI Congress, Providence')+tl(2018,'Is it organic?','Invited talk, Food Integrity Conference, France')+'</ol></div>\n<div><h2>In the media</h2><ol class="path">\n'+tl(2026,'<a href="https://newscenter.lbl.gov/2026/01/22/ecofabs-could-help-fuel-ai-in-agriculture/">EcoFABs could help fuel AI in agriculture</a>','Berkeley Lab News Center')+tl(2024,'<a href="https://newscenter.lbl.gov/2024/02/29/ecofabs-could-lead-to-better-bioenergy-crops/">EcoFABs could lead to better bioenergy crops</a>','Berkeley Lab News Center')+tl(2023,'<a href="https://jgi.doe.gov/user-science/podcasts/experimenting-ecofabs-student-labs-jill-bouchard-ying-wang">Experimenting with EcoFABs for student labs</a>','JGI Genome Insider podcast')+tl(2019,'<a href="https://aktuelnaturvidenskab.dk/fileadmin/Aktuel_Naturvidenskab/nr-6/AN6-2019isotoper.pdf">Isotopes reveal whether potatoes are organic</a>','Aktuel Naturvidenskab, in Danish')+'</ol></div></section>','Talks and media by Vlastimil Novak.')

page('contact','Contact | Vlastimil Novak',head('Get in touch','Questions about roots, microbes or a collaboration? Write to me.','monarch','842 58 122 146')+f'''
<section class="mail"><a class="btn" href="mailto:vnovak@lbl.gov">vnovak@lbl.gov</a><p>Lawrence Berkeley National Laboratory<br>Berkeley, California</p>
<ul class="chips"><li><a href="{LAB}">Berkeley Lab profile</a></li><li><a href="{SCH}">Google Scholar</a></li><li><a href="{ORC}">ORCID</a></li><li><a href="{LI}">LinkedIn</a></li><li><a href="{CV}">CV (PDF)</a></li></ul></section>''','Contact Vlastimil Novak.')
open(OUT+'img/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#1f5136"/><path d="M16 18C8 18 6 12 6 7c7 0 10 4 10 11zM16 15c0-6 4-9 10-9 0 6-3 9-10 9z" fill="#a9cc5c"/><path d="M16 14v7m0 0l-5 6m5-6l5 6m-5-6v7" stroke="#efe0bb" stroke-width="2" stroke-linecap="round" fill="none"/></svg>')

# the address of the style file changes whenever its content does, so browsers never keep an old copy
import hashlib,glob
_v=hashlib.md5(open(OUT+'style.css','rb').read()).hexdigest()[:8]
for _f in glob.glob(OUT+'*.html'):
    _t=open(_f).read()
    if '@@CSSV' in _t: open(_f,'w').write(_t.replace('@@CSSV',_v))
