"""Makes img/preview.jpg, the picture shown when someone shares a link. Needs a Mac with Google Chrome.
Run build.py first: the picture is taken from index.html."""
import os,re,subprocess,tempfile,time
OUT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
svg=re.search(r'<svg class="scene".*?</svg>',open(OUT+'/index.html').read(),re.S)[0]
T=tempfile.mkdtemp();png=T+'/preview.png'
open(T+'/preview.html','w').write(f'''<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto+Mono:wght@700&family=Roboto+Slab:wght@400&display=block"><link rel="stylesheet" href="file://{OUT.replace(" ","%20")}/style.css">
<style>html,body{{width:1200px;height:630px;overflow:hidden;margin:0}}.t{{position:absolute;left:64px;top:0;height:618px;width:430px;display:flex;flex-direction:column;justify-content:center}}.t h1{{font-size:62px;line-height:1.12;margin:0 0 22px;color:#12301f}}.t p{{font-size:31px;line-height:1.35;margin:0;color:#1f5136}}.b{{position:absolute;left:0;right:0;bottom:0;height:12px;background:#1f5136}}svg.scene{{position:absolute;left:506px;top:12px;width:668px;height:594px;margin:0;max-width:none}}</style>
<div class="t"><h1>Vlastimil Novak</h1><p>Rhizosphere research</p></div>{svg}<div class="b"></div>''')
p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-first-run','--force-prefers-reduced-motion','--hide-scrollbars','--virtual-time-budget=8000','--allow-file-access-from-files','--user-data-dir='+T+'/profile','--window-size=1200,630','--screenshot='+png,'file://'+T+'/preview.html'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for _ in range(60):
    if os.path.exists(png) and os.path.getsize(png): break
    time.sleep(.5)
time.sleep(1);p.terminate()
subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','88',png,'--out',OUT+'/img/preview.jpg'],check=True,stdout=subprocess.DEVNULL)
print('img/preview.jpg',os.path.getsize(OUT+'/img/preview.jpg')//1024,'KB')
