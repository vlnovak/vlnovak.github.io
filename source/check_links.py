import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import re,glob,os
bad=0;n=0
for f in glob.glob('*.html'):
    s=open(f).read()
    for h in set(re.findall(r'(?:href|src)="([^"]+)"',s)):
        if re.match(r'https?:|mailto:',h): continue
        n+=1;p,_,a=h.partition('#')
        if not os.path.exists(p.split('?')[0]) or (a and f'id="{a}"' not in open(p).read()): bad+=1;print('BAD',f,h)
print(n,'local links, bad:',bad)
