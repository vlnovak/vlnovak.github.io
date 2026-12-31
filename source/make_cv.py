"""Turns source/cv.html into CV_Vlastimil_Novak.pdf. Needs a Mac with Google Chrome.
Run: python3 source/make_cv.py   (or add another file name to save a test copy there)"""
import os,subprocess,sys,tempfile,time
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.abspath(os.path.join(HERE,'..','CV_Vlastimil_Novak.pdf'))
T=tempfile.mkdtemp();pdf=T+'/cv.pdf'
p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-first-run','--user-data-dir='+T+'/profile','--no-pdf-header-footer','--print-to-pdf='+pdf,'file://'+HERE.replace(' ','%20')+'/cv.html'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for _ in range(60):
    if os.path.exists(pdf) and os.path.getsize(pdf): break
    time.sleep(.5)
time.sleep(1);p.terminate()
if not os.path.exists(pdf): sys.exit('Chrome did not make the PDF; the old CV is unchanged')
open(OUT,'wb').write(open(pdf,'rb').read());print(OUT,os.path.getsize(OUT)//1024,'KB')
