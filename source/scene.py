"""Draws the interactive rhizosphere picture and the page icons as SVG."""
import math,random
R=random.Random(11)
S=560;K=.4;C=.866;CX=560;CY=205;D=330
def P(x,y,z=0): return (CX+(x-y)*C, CY+(x+y)*K-z)
RC=58   # corner radius of the soil block
def bez(a,b,c,u): return tuple((1-u)**2*p+2*u*(1-u)*q+u*u*w for p,q,w in zip(a,b,c))
def edge(t):
    """Point (x,y) on the visible rim; t runs left corner -> front corner -> right corner."""
    if t<RC: return bez((0,S-RC),(0,S),(RC,S),.5+t/RC/2)
    if t>2*S-RC: return bez((S,RC),(S,0),(S-RC,0),(t-(2*S-RC))/RC/2)
    if abs(t-S)<RC: return bez((S-RC,S),(S,S),(S,S-RC),(t-S+RC)/RC/2)
    return (t,S) if t<=S else (S,2*S-t)
def F(t,v):
    x,y=edge(min(max(t,0),2*S));return P(x,y,-v)
def pts(l): return ' '.join(f'{a:.1f},{b:.1f}' for a,b in l)
def poly(l,fill,extra=''): return f'<polygon points="{pts(l)}" fill="{fill}" {extra}/>'
def line(l,st,w,extra=''): return f'<polyline points="{pts(l)}" fill="none" stroke="{st}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ell(x,y,a,b,fill,extra=''): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="{fill}" {extra}/>'
def box(x0,y0,x1,y1,z0,z1,top,left,right,extra=''):
    f=lambda c:f'stroke="{c}" stroke-width="4.5" stroke-linejoin="round" {extra}'
    return poly([P(x0,y1,z0),P(x1,y1,z0),P(x1,y1,z1),P(x0,y1,z1)],left,f(left))+poly([P(x1,y1,z0),P(x1,y0,z0),P(x1,y0,z1),P(x1,y1,z1)],right,f(right))+poly([P(x0,y0,z1),P(x1,y0,z1),P(x1,y1,z1),P(x0,y1,z1)],top,f(top))
def smooth(l,close=False):
    n=len(l);g=(lambda i:l[i%n]) if close else (lambda i:l[min(max(i,0),n-1)])
    d=f'M{l[0][0]:.1f} {l[0][1]:.1f}'
    for i in range(n if close else n-1):
        p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2)
        d+=f'C{p1[0]+(p2[0]-p0[0])/6:.1f} {p1[1]+(p2[1]-p0[1])/6:.1f} {p2[0]-(p3[0]-p1[0])/6:.1f} {p2[1]-(p3[1]-p1[1])/6:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d+('Z' if close else '')
def blob(x,y,a,b,fill,q,n=8,j=.1,rot=0,extra=''):
    c,k=math.cos(math.radians(rot)),math.sin(math.radians(rot));o=[]
    for i in range(n):
        w=2*math.pi*i/n;m=q.uniform(1-j,1+j);u,v=a*m*math.cos(w),b*m*math.sin(w);o.append((x+u*c-v*k,y+u*k+v*c))
    return f'<path d="{smooth(o,True)}" fill="{fill}" {extra}/>'
def relax(l,k=2):
    for _ in range(k): l=[l[0]]+[((a[0]+2*b[0]+c[0])/4,(a[1]+2*b[1]+c[1])/4) for a,b,c in zip(l,l[1:],l[2:])]+[l[-1]]
    return l
def taper(l,w0,w1,fill,extra='',shift=0,k=1):
    """Smooth ribbon that narrows from w0 to w1. k narrows it, shift moves it sideways (for light)."""
    A=[];B=[];n=len(l)
    for i,(x,y) in enumerate(l):
        a,b=l[max(i-1,0)],l[min(i+1,n-1)];dx,dy=b[0]-a[0],b[1]-a[1];m=math.hypot(dx,dy) or 1
        nx,ny=-dy/m,dx/m;w=(w0+(w1-w0)*(i/(n-1))**.8)/2
        if nx+ny>0: s=1
        else: s=-1
        ox,oy=-shift*w*nx*s,-shift*w*ny*s
        A.append((x+ox+nx*w*k,y+oy+ny*w*k));B.append((x+ox-nx*w*k,y+oy-ny*w*k))
    x,y=l[-1];a=l[-2];m=math.hypot(x-a[0],y-a[1]) or 1;tip=(x+(x-a[0])/m*w1*.6,y+(y-a[1])/m*w1*.6)
    d=smooth(A+[tip]+B[::-1],True);return f'<path d="{d}" fill="{fill}" {extra}/>'

def grad(i,a,b,x2=0,y2=1): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
DEFS='<defs>'+grad('gCan','#3f6f2c','#9cbb4a',1,.6)+grad('gCan2','#1f5a36','#6fa24c',1,.6)+grad('gPond','#2f7fa3','#7cc3c4',1,0)+grad('gWat','#6fb7b8','#2b7a99')+grad('gCap','#b8402e','#ec7a4e',1,1)+grad('gBac','#f7d36b','#d9902f')+grad('gBac2','#8fd6c0','#2f9080')+grad('gBac3','#f3a58c','#c9573f')+grad('gTop','#97b858','#789a40')+grad('gDeep','#1b120b','#1b120b').replace('stop-color="#1b120b"/><stop offset="1"','stop-color="#1b120b" stop-opacity="0"/><stop offset="1" stop-opacity=".3"')+'<linearGradient id="gSide" gradientUnits="userSpaceOnUse" x1="75" y1="0" x2="1045" y2="0"><stop offset="0" stop-color="#0d1a10" stop-opacity=".34"/><stop offset=".44" stop-color="#0d1a10" stop-opacity=".2"/><stop offset=".56" stop-color="#0d1a10" stop-opacity="0"/><stop offset=".94" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#0d1a10" stop-opacity=".12"/></linearGradient>'+grad('gFr','#4d7a33','#6f9a42',1,0)+grad('gSt','#ddd3bd','#998c74')+grad('gSt2','#c9c1b4','#857b6e')+'</defs>'

# ---------- ground ----------
def ho(b,a,t,p): return b+a*math.sin(t/61+p)+a*.6*math.sin(t/23+p*2)+a*.3*math.sin(t/11+p)
LAY=[(0,0,'#4d3322',0),(112,7,'#7b5233',1),(212,8,'#a87a4a',2.3),(276,5,'url(#gWat)',4)]
def rim():
    """Closed outline of the grass top with four rounded corners."""
    half=lambda a,b,c,u0:[bez(a,b,c,u0+i/20) for i in range(10)]
    o=half((0,S-RC),(0,S),(RC,S),0)+[edge(i*2*S/160) for i in range(161)]+half((S,RC),(S,0),(S-RC,0),.55)
    o+=[(S-RC-i*(S-2*RC)/8,0) for i in range(1,8)]+[bez((RC,0),(0,0),(0,RC),i/10) for i in range(11)]+[(0,RC+i*(S-2*RC)/8) for i in range(1,8)]
    return [P(*q) for q in o]
def face(top,fill,extra=''):
    ts=[i*2*S/160 for i in range(161)]
    return f'<path d="{smooth([F(t,top(t)) for t in ts])}L{pts([F(t,D) for t in reversed(ts)]).replace(" "," L").replace(","," ")}Z" fill="{fill}" {extra}/>'
def grassblade(t,v,h,lean,c):
    x,y=F(t,v);return f'<path d="M{x-2.6:.1f} {y-3:.1f}Q{x-1.6+lean*.3:.1f} {y+h*.55:.1f} {x+lean:.1f} {y+h:.1f}Q{x+2.4+lean*.3:.1f} {y+h*.5:.1f} {x+2.6:.1f} {y-3:.1f}Z" fill="{c}"/>'
def ground():
    o=''
    for b,a,c,ph in LAY: o+=face((lambda t:ho(b,a,t,ph)) if b else (lambda t:0),c)
    # thin light seam along each layer boundary
    for b,a,c,ph in LAY[1:]:
        o+=f'<path d="{smooth([F(i*2*S/160,ho(b,a,i*2*S/160,ph)+1.5) for i in range(161)])}" fill="none" stroke="#fff" stroke-width="2" opacity="{.28 if b>250 else .09}"/>'
    # soft darker and lighter lenses give the soil texture
    for i in range(34):
        t=R.uniform(50,2*S-50);v=R.uniform(34,255);x,y=F(t,v);sk=24 if t<S else -24
        if abs(t-S)<50: sk=0
        o+=blob(x,y,R.uniform(22,52),R.uniform(4,9),R.choice(['#2a1a10','#2a1a10','#d8a76a']),R,9,.16,sk,'opacity=".13"')
    for i in range(190):
        t=R.uniform(12,2*S-12);v=R.uniform(30,262);x,y=F(t,v);q=R.uniform(1.4,4)
        o+=ell(x,y,q*1.25,q,R.choice(['#2f1e13','#94683f','#c69a66','#5d3d27']),'opacity=".5"')
    for i in range(44):
        t=R.uniform(22,2*S-22);v=R.uniform(224,266);x,y=F(t,v);q=R.uniform(6,14);sk=20 if t<S else -20
        if abs(t-S)<40: sk=0
        g=R.choice(['gSt','gSt2']);seed=R.random()
        o+=blob(x+1,y+2.4,q*1.35,q*.86,'#2a1a10',random.Random(seed),7,.12,sk,'opacity=".35"')+blob(x,y,q*1.3,q*.82,f'url(#{g})',random.Random(seed),7,.12,sk)+blob(x-q*.12,y-q*.26,q*.72,q*.26,'#fff',random.Random(seed),7,.1,sk,'opacity=".3"')
    for i in range(26):
        t=R.uniform(26,2*S-60);v=R.uniform(294,316);L_=R.uniform(18,34)
        o+=f'<path d="{smooth([F(t+L_*k/4,v+1.8*math.sin(k*1.6)) for k in range(5)])}" fill="none" stroke="#d5eeea" stroke-width="2" stroke-linecap="round" opacity=".55"/>'
    o+=face(lambda t:0,'url(#gSide)')+face(lambda t:120,'url(#gDeep)')
    return o
def turfs():
    o=''
    drip=lambda t:13+3.6*math.sin(t/13)+2.6*math.sin(t/7.3+1)+2*math.sin(t/29+2)
    def turf(dv,fill,extra=''):
        ts=[i*2*S/240 for i in range(241)]
        return f'<path d="{smooth([F(t,drip(t)+dv) for t in ts])}L{pts([F(t,-1) for t in reversed(ts)]).replace(" "," L").replace(","," ")}Z" fill="{fill}" {extra}/>'
    global SHADE;SHADE=turf(9,'#160e08','opacity=".28"')
    for i in range(150):
        t=7+i*(2*S-14)/149+R.uniform(-3,3)
        o+=grassblade(t,drip(t)-3,R.uniform(7,15),R.uniform(-4,4),R.choice(['#456f2e','#4f7d34','#5b8939'] if t<S else ['#5f8d3b','#6b9a42','#79a84a']))
    o+=turf(0,'url(#gFr)')
    top=smooth(rim(),True)
    o+=f'<clipPath id="cTop"><path d="{top}"/></clipPath><path d="{top}" fill="url(#gTop)"/><g clip-path="url(#cTop)">'
    for i in range(26):
        x,y=R.uniform(0,S),R.uniform(0,S);a,b=P(x,y)
        o+=blob(a,b,R.uniform(50,125),R.uniform(18,44),R.choice(['#a9c767','#6c9039','#9dbd5c','#729640']),R,9,.18,0,'opacity=".32"')
    o+='</g>'
    ts=[i*2*S/160 for i in range(161)]
    o+=f'<path d="{smooth([F(t,0) for t in ts])}" fill="none" stroke="#c3dc82" stroke-width="2.4" stroke-linecap="round" opacity=".75"/>'
    return o

# ---------- roots ----------
def root(t,v,ang,L,w,depth,acc):
    path=[(t,v)];n=int(L/7);bend=0
    for i in range(n):
        bend=bend*.86+R.uniform(-.05,.05)
        ang+=bend+(math.pi/2-ang)*(.03 if depth==0 else .018)
        t+=7*math.cos(ang);v+=7*math.sin(ang)
        if v>262 or t<20 or t>2*S-20: break
        path.append((t,v))
        if depth<2 and i>3 and R.random()<(.2 if depth==0 else .13):
            root(t,v,ang+R.choice([-1,1])*R.uniform(.55,1.05),L*R.uniform(.3,.52),w*(1-.7*i/n)*.62,depth+1,acc)
    acc.append((path,w,depth))
def drawroots(acc,a='#efe0bb',b='#b08a57',hi='#fbf3dc'):
    o='';acc=sorted((x for x in acc if len(x[0])>4),key=lambda r:-r[2])
    hair=[]
    for path,w,d in acc:
        if d==0: continue
        q=relax([F(*z) for z in path])
        for (x,y),(x2,y2) in zip(q[1:-1],q[2:]):
            m=math.hypot(x2-x,y2-y) or 1;nx,ny=-(y2-y)/m,(x2-x)/m
            for sg in (-1,1):
                h=R.uniform(4,8.5);hair.append(f'M{x:.1f} {y:.1f}q{sg*nx*h*.6:.1f} {sg*ny*h*.6:.1f} {sg*nx*h+1.2:.1f} {sg*ny*h+2.4:.1f}')
    o+=f'<path d="{"".join(hair)}" fill="none" stroke="#dcc594" stroke-width=".7" stroke-linecap="round" opacity=".55"/>'
    for path,w,d in acc:
        q=relax([F(*z) for z in path]);w0=max(w,2);w1=max(.8,w*.16)
        o+=taper([(x+1.2,y+2) for x,y in q],w0*1.12,w1*1.3,'#1d120a','opacity=".3"')
        o+=taper(q,w0,w1,b)+taper(q,w0,w1,a,'',.2,.8)
        if w0>4: o+=taper(q[:int(len(q)*.8)],w0,w1,hi,'opacity=".75"',.5,.2)
    return o

Q=random.Random(12)   # own random stream: the rest of the picture stays exactly the same
def dense(l,k=8):
    o=[]
    for i in range(len(l)-1):
        g=lambda j:l[min(max(j,0),len(l)-1)]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for z in range(k):
            u=z/k;o.append(tuple(.5*(2*b[m]+(c[m]-a[m])*u+(2*a[m]-5*b[m]+4*c[m]-d[m])*u*u+(3*b[m]-a[m]-3*c[m]+d[m])*u**3) for m in(0,1)))
    return o+[l[-1]]
def rib(l,w,grow=0,lo=-1,hi=1):
    """Outline of a root: l centre line, w full widths. lo..hi picks a band across it (-1 lit side, 1 shaded side)."""
    A=[];B=[];n=len(l)
    for i,(x,y) in enumerate(l):
        a,b=l[max(i-1,0)],l[min(i+1,n-1)];dx,dy=b[0]-a[0],b[1]-a[1];m=math.hypot(dx,dy) or 1;nx,ny=-dy/m,dx/m
        k=nx*.75+ny*.66;h=w[i]/2+grow;f=max(-1,min(1,k*2.2))    # soft switch keeps shading steady round bends
        p,q=(lo,hi) if lo==-1 and hi==1 else (lo*f,hi*f)
        if (lo,hi)!=(-1,1) and abs(f)<1: c=(p+q)/2;p,q=c-(hi-lo)/2*abs(f),c+(hi-lo)/2*abs(f)
        A.append((x+nx*h*p,y+ny*h*p));B.append((x+nx*h*q,y+ny*h*q))
    a=l[-2];x,y=l[-1];m=math.hypot(x-a[0],y-a[1]) or 1;c=((A[-1][0]+B[-1][0])/2,(A[-1][1]+B[-1][1])/2);e=(w[-1]/2+grow)*(.9 if (lo,hi)==(-1,1) else .3)
    
    if e<2: return smooth(A+[(c[0]+(x-a[0])/m*e,c[1]+(y-a[1])/m*e)]+B[::-1])+'Z'
    ux,uy=(x-a[0])/m*e,(y-a[1])/m*e;h=lambda p,f,g:(c[0]+(p[0]-c[0])*f+ux*g,c[1]+(p[1]-c[1])*f+uy*g)
    return smooth(A+[h(A[-1],.87,.5),h(A[-1],.5,.87),(c[0]+ux,c[1]+uy),h(B[-1],.5,.87),h(B[-1],.87,.5)]+B[::-1])+'Z'
def rootlayers(rs,hairs='',sk=2):
    o=''.join(f'<path d="{rib([(x+1.6,y+3) for x,y in l],w,.6)}"/>' for l,w in rs)
    o=f'<g fill="#1d120a" opacity=".3">{o}</g>'+hairs
    o+='<g fill="#8d683d">'+''.join(f'<path d="{rib(l,w,.55+.05*max(w))}"/>' for l,w in rs)+'</g>'
    o+='<g fill="#efdfb8">'+''.join(f'<path d="{rib(l,w)}"/>' for l,w in rs)+'</g>'
    big=[(l[sk:],w[sk:]) for l,w in rs if len(l)>8 and max(w)>1.9]
    o+='<g fill="#d3b27a" opacity=".8">'+''.join(f'<path d="{rib(l,w,0,.38,.98)}"/>' for l,w in big)+'</g>'
    return o+'<g fill="#fffaea" opacity=".85">'+''.join(f'<path d="{rib(l,w,0,-.62,-.24)}"/>' for l,w in big if max(w)>2.8)+'</g>'
TIP=[(560,641),(538,653),(511,664),(484,682),(458,700),(434,711),(411,727),(388,748)]     # outermost root of the fan, ends in the exuding tip
def hairs(l,gap,h0,h1,q,lo=0,hi=1):
    """Fine root hairs at even spacing along a root, shorter toward both ends of the zone."""
    d=[0]
    for a,b in zip(l,l[1:]): d.append(d[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    T=d[-1];o='';u=T*lo+gap/2;i=0;sg=1
    while u<T*hi:
        while d[i+1]<u: i+=1
        f=(u-d[i])/((d[i+1]-d[i]) or 1);(x,y),(x2,y2)=l[i],l[i+1];e=math.hypot(x2-x,y2-y) or 1;tx,ty=(x2-x)/e,(y2-y)/e
        x+=(x2-x)*f;y+=(y2-y)*f;z=(u/T-lo)/(hi-lo);h=q.uniform(h0,h1)*min(1,.45+3*min(z,1-z));k=q.uniform(.05,.45)*h
        o+=f'M{x:.1f} {y:.1f}q{-sg*ty*h*.55:.1f} {sg*tx*h*.55:.1f} {-sg*ty*h+tx*k:.1f} {sg*tx*h+ty*k:.1f}';sg=-sg;u+=gap*q.uniform(.75,1.25)
    return o
def newroots():
    """Fibrous root system as one calm fan: main roots spread evenly, laterals fill the gaps and never cross."""
    q=random.Random(12);rs=[];tr=[];pts_=[]
    main=[(3.3,[(560,641),(545,658),(520,682),(501,714),(480,744),(474,782),(458,818)],5),(3.5,[(560,641),(551,662),(533,700),(524,744),(506,784),(504,824),(488,862)],5),(3.6,[(560,641),(557,664),(548,708),(551,754),(538,800),(543,846),(530,890)],5),
      (3.6,[(560,641),(563,664),(572,708),(568,756),(581,804),(575,850),(584,896)],5),(3.5,[(560,641),(568,662),(590,700),(600,746),(618,786),(621,828),(638,864)],5),(3.3,[(560,641),(574,658),(606,679),(630,710),(641,748),(662,782),(672,820)],4),(3.1,[(560,641),(580,651),(612,661),(642,680),(674,689),(702,708),(728,733)],4)]
    def free(x,y,me,gap): return all(k==me or math.hypot(x-a,y-b)>gap for a,b,k in pts_)
    def ok(x,y,me,gap): return free(x,y,me,gap) and y<905 and math.hypot((x-PU[0])/84,(y-PU[1])/66)>1 and (me=='tip' or math.hypot((x-EU[0])/70,(y-EU[1])/62)>1)
    def put(l,w0,w1,ident):
        n=len(l)-1;(tr if ident[0]=='t' else rs).append((l,[max(w1,w0*(1-i/n)**.75) for i in range(n+1)]));pts_.extend((x,y,ident) for x,y in l)
    def lateral(l,i,sg,L,w,ident,depth=0):
        (x,y),(x2,y2)=l[i],l[min(i+1,len(l)-1)];a=math.atan2(y2-y,x2-x)+sg*q.uniform(.62,.85);p=[(x,y)];par=ident[0]
        for k in range(int(L/5)):
            a+=(math.pi/2-a)*.045+.05*math.sin(k*.6+i);x+=5*math.cos(a);y+=5*math.sin(a)
            if k>1 and not ok(x,y,'tip' if par=='t' else None,8.5) : break
            p.append((x,y))
        if len(p)<5: return
        p=p[:-1] if len(p)>6 else p;put(p,w,.6,ident)
        if 0:
            for f,s2 in((.38,-sg),(.62,sg)): lateral(p,int(len(p)*f),s2,L*.42,w*.62,(ident,f),1)
    lines=[]
    for k,(w,c,nl) in enumerate(main): l=dense(c,9);lines.append((l,w,nl,(k,)));put(l,w,1.0,(k,))
    tl=dense(TIP,9);pts_.extend((x,y,('t',)) for x,y in tl)
    for l,w,nl,idn in lines:
        n=len(l)-1;sg=1 if idn[0]%2 or idn[0]==6 else -1
        for m in range(nl):
            i=int(n*(.20+.68*m/max(1,nl-1)));lateral(l,i,sg,q.uniform(34,50)*(1-.3*i/n),1.75-.4*i/n,(idn[0],m));sg=1 if idn[0]==6 else -sg
    for f,sg,L in((.27,-1,34),(.40,1,22),(.50,-1,40),(.70,-1,30)): lateral(tl,int(len(tl)*f),sg,L,1.6,('t',f))
    # young roots under neighbouring plants
    ok_=[([(70,6),(73,34),(68,62),(76,92)],2.5,((.36,1),(.56,-1),(.74,1))),([(70,6),(59,24),(47,40),(42,60),(31,80)],2.2,((.52,-1),)),([(70,6),(86,22),(98,40),(114,52),(122,74)],2.2,((.42,1),(.66,-1),(.8,1)))]
    ls=[]
    for k,(c,w,b_) in enumerate(ok_): l=dense([F(*z) for z in c],7);ls.append((l,b_,k));put(l,w,.8,('y',k))
    for l,b_,k in ls:
        for f,sg in b_: lateral(l,int(len(l)*f),sg,24,1.1,('y',k,f),1)
    tr.append(tiproot(0));tr.sort(key=lambda z:max(z[1]));rs.sort(key=lambda z:max(z[1]))
    return f'<g id="u-roots">{glow()}{rootlayers(tr)}{tiproot(3)}</g>'+rootlayers(rs)+tubers()
def G(t,v): return P(S+v,2*S-t) if v<0 else F(t,v)    # v<0: on the grass, that far in from the edge
MC=((533,60,.54),(505,84,.84),(535,132,.47))     # mushrooms: snug in the right-hand corner
def newmyc():
    q=random.Random(5);th=[]
    def bad(t,v):
        if v<3: return True
        x,y=F(t,v);return t>2*S-10 or v>150+70*(t<S+318)+44*(t>S+418)+14*math.sin(t/11)+8*math.sin(t/4.3) or t<S+215 or math.hypot((x-PU[0])/80,(y-PU[1])/60)<1 or math.hypot((t-S-291)/36,(v-60)/40)<1 or math.hypot((x-BU0[0])/80,(y-BU0[1])/66)<1
    def hy(O,t,v,a,L,w,d,turn=0):
        l=[(t,v)];n=max(7,int(L/3.6));ph=q.uniform(0,6);fr=q.uniform(.10,.2);kids=[];nxt=q.uniform(9,15) if d==0 else q.uniform(5,11);sg=q.choice((-1,1))
        for i in range(n):
            out=math.atan2(v-O[1],t-O[0]);a+=.042*math.sin(i*fr+ph)+turn+(out-a)*.05;turn*=.86
            t+=3.6*math.cos(a);v+=3.6*math.sin(a)
            if bad(t,v): break
            l.append((t,v))
            if d<4 and v>4 and i>=nxt and i<n*.88:
                sg=-sg;f=1-i/n;kids.append((O,t,v,a+sg*.12,L*(.26+.34*f)*q.uniform(.75,1.15),max(.5,w*(.4+.6*f)*.8),d+1,sg*q.uniform(.04,.085)));turn-=sg*.014;nxt=i+q.uniform(6,12)
        if len(l)<6: return
        m=len(l)-1;l=l[::2]+([l[-1]] if m%2 else []);m=len(l)-1;th.append((l,[max(.42,w*(1-.66*i/m)) for i in range(m+1)],d))
        for k in kids: hy(*k)
    # every thread points back to the base of its mushroom, which sits h above the soil edge
    for m,k,a0,a1,L in((1,10,.62,2.52,215),(2,7,.55,2.72,190),(0,9,.62,2.40,250)):
        mx,my,_=MC[m];h=2*(S-mx)*K;O=(S-my+mx,-h)
        for i in range(k):
            a=a0+(a1-a0)*(i+.5)/k+q.uniform(-.04,.05);hy(O,O[0]+(4+h)/math.tan(a),4,a,L*q.uniform(.85,1.12),1.35,0)
    P_=[(p,k) for k,z in enumerate(th) for p in z[0][3:-1] if p[1]>14];br=[];q.shuffle(P_)
    for (a,k) in P_:
        if len(br)>=46: break
        for (b,h) in P_:
            e=math.hypot(a[0]-b[0],a[1]-b[1])
            if h!=k and 8<e<15 and all(math.hypot(a[0]-c[0],a[1]-c[1])>15 for c in br):
                br.append(a);mid=((a[0]+b[0])/2+q.uniform(-1,1),(a[1]+b[1])/2+q.uniform(1,2.6));th.append(([a,mid,b],[.5,.42,.5],5));break
    th=[([G(*p) for p in l],w,d) for l,w,d in th]
    D=lambda f,g=0,o=0:''.join(rib([(x+o*.5,y+o) for x,y in l],w,g) for l,w,d in th if f(d))
    return f'<path d="{D(lambda d:d<2,.2,1.2)}" fill="#1d120a" opacity=".22"/><path d="{D(lambda d:d>1)}" fill="#efe5d2" opacity=".85"/><path d="{D(lambda d:d<2)}" fill="#fffaf0"/>'
def tiproot(part):
    """The thick side root that ends in the exuding tip; 0: whole root, 1: outer part for the icon, 3: coloured cap."""
    ex,ey=EU;l=dense(TIP,10);n=len(l)-1
    w=[3.3-1.1*i/n-(.5*((i/n-.9)/.1)**2 if i/n>.9 else 0) for i in range(n+1)];c=int(n*.66)
    if part==0: return l,w
    h=''
    cap=''.join(f'<path d="{rib(l[k:],w[k:])}" fill="#dc9a45" opacity="{a}"/>' for k,a in((int(n*.90),.16),(int(n*.92),.22),(int(n*.94),.34),(int(n*.96),.55)))+f'<path d="{rib(l[int(n*.90):],w[int(n*.90):],0,-.62,-.24)}" fill="#fff0c4" opacity=".75"/>'
    if part==3: return cap
    return rootlayers([(l[c-2:],w[c-2:])],f'<path d="{h}" fill="none" stroke="#f3e4bd" stroke-width=".6" stroke-linecap="round" opacity=".75"/>',0)+cap

# ---------- on top ----------
def tree(x,y,s=1,g='gCan'):
    a,b=P(x,y);q=random.Random(x*7+y);d,m,l=('#3a6a2b','#6d9a3b','#a4c456') if g=='gCan' else ('#1f5433','#3f7f42','#7bad54')
    o=ell(a+16*s,b+3,32*s,10*s,'#3f5e25','opacity=".38"')
    o+=f'<path d="M{a-7*s:.1f} {b+1:.1f}Q{a-3*s:.1f} {b-14*s:.1f} {a-3.4*s:.1f} {b-50*s:.1f}H{a+3.4*s:.1f}Q{a+3*s:.1f} {b-14*s:.1f} {a+7*s:.1f} {b+1:.1f}Q{a:.1f} {b+4*s:.1f} {a-7*s:.1f} {b+1:.1f}Z" fill="#7a4a2c"/>'
    o+=f'<path d="M{a+.5*s:.1f} {b+2.5*s:.1f}Q{a+1*s:.1f} {b-14*s:.1f} {a+.4*s:.1f} {b-50*s:.1f}H{a+3.4*s:.1f}Q{a+3*s:.1f} {b-14*s:.1f} {a+7*s:.1f} {b+1:.1f}Z" fill="#5c3620"/>'
    o+=blob(a,b-66*s,29*s,35*s,d,q,9,.05)+blob(a+3.5*s,b-70*s,23*s,28*s,m,q,9,.06)+blob(a+7.5*s,b-77*s,14*s,16*s,l,q,8,.07,0,'opacity=".85"')+blob(a+10*s,b-83*s,6*s,6.5*s,'#dcea9c',q,7,.08,0,'opacity=".55"')
    return o
def bush(x,y,s=1):
    a,b=P(x,y);q=random.Random(x+y)
    return ell(a+5,b+1,21*s,7*s,'#3f5e25','opacity=".38"')+blob(a,b-9*s,20*s,12*s,'#34652f',q,9,.08)+blob(a+3*s,b-12*s,15*s,8.5*s,'#55893b',q,9,.08)+blob(a+6*s,b-15*s,8*s,4.5*s,'#8fb64e',q,8,.08,0,'opacity=".85"')
def tuft(x,y,c='#5c8636'):
    a,b=P(x,y);return ''.join(f'<path d="M{a-1.4:.1f} {b:.1f}Q{a+d*.25-1:.1f} {b-h*.7:.1f} {a+d:.1f} {b-h:.1f}Q{a+d*.35+1.2:.1f} {b-h*.5:.1f} {a+1.4:.1f} {b:.1f}Z" fill="{c}"/>' for d,h in((-7,9),(-2.5,14),(3,12),(7.5,8)))
def flower(x,y,c):
    a,b=P(x,y);return line([(a,b),(a,b-13)],'#4d7a30',1.6)+''.join(ell(a+3.4*math.cos(k*1.257),b-14+3.4*math.sin(k*1.257),2.6,2.6,c) for k in range(5))+ell(a,b-14,2,2,'#f0c14b')
def stone(x,y,s=1):
    a,b=P(x,y);q=x*3+y;n=random.Random
    return ell(a+4,b+3,17*s,6*s,'#3f5e25','opacity=".38"')+blob(a,b-4*s,15*s,9.5*s,'#9c9a88',n(q),8,.1)+blob(a+1.5*s,b-6.5*s,11.5*s,6*s,'#c3c1ae',n(q),8,.1)+blob(a+3*s,b-8.5*s,6*s,2.6*s,'#e4e2d2',n(q),7,.1)
def pond():
    ring=[i*math.pi/10 for i in range(20)]
    l=[P(300+86*math.cos(q)*(1+.1*math.sin(3*q)),78+52*math.sin(q)*(1+.1*math.cos(2*q))) for q in ring]
    cx=sum(a for a,_ in l)/20;cy=sum(b for _,b in l)/20
    sc=lambda kx,ky,dy=0:smooth([(cx+(a-cx)*kx,cy+(b-cy)*ky+dy) for a,b in l],True)
    o=f'<path d="{sc(1.14,1.2,1)}" fill="#6c9039" opacity=".5"/><path d="{sc(1.09,1.12)}" fill="#e3d6a8"/><path d="{sc(1,1)}" fill="#256f92"/><path d="{sc(.97,.95,2.4)}" fill="url(#gPond)"/><path d="{sc(.6,.5,5)}" fill="#a6dcd6" opacity=".25"/>'
    for dx,dy,w in((-46,-3,30),(4,11,34),(-14,-13,18)): o+=f'<path d="M{cx+dx:.1f} {cy+dy:.1f}q{w/4:.1f} -2.6 {w/2:.1f} 0t{w/2:.1f} 0" fill="none" stroke="#e2f5f0" stroke-width="1.8" stroke-linecap="round" opacity=".8"/>'
    return o+ell(cx+22,cy-8,9,4,'#4d8638')+ell(cx+21,cy-8.8,7,2.6,'#79ab4a')+ell(cx+36,cy-3,7,3.2,'#5b9440')+ell(cx+35.4,cy-3.6,5.2,2,'#8fbd58')+ell(cx+20,cy-11,2.6,2.6,'#f4b9c4')+ell(cx+23.4,cy-11,2.6,2.6,'#f9d3da')

def greenhouse():
    x0,y0,x1,y1=70,120,210,250;h=62;r=104;ym=(y0+y1)/2
    W='stroke="#f7fbf4" stroke-width="3" stroke-linejoin="round"'
    o=poly([P(x0-8,y0-8),P(x1+8,y0-8),P(x1+8,y1+8),P(x0-8,y1+8)],'#cdbfa0')
    o+=poly([P(x0,y0),P(x0,y1),P(x0,y1,h),P(x0,ym,r),P(x0,y0,h)],'#b9ded0','opacity=".7"')+poly([P(x0,y0),P(x1,y0),P(x1,y0,h),P(x0,y0,h)],'#a9d4c8','opacity=".7"')
    for yy in (150,205):
        o+=box(x0+14,yy,x1-14,yy+22,0,20,'#5a3a24','#b5834e','#94683c')
        for k in range(5):
            a,b=P(x0+28+k*22,yy+11,20);o+=ell(a-4,b-6,7,8,'#3f7d3c')+ell(a+4,b-8,7,9,'#79ab45')
            if (k+yy)%2==0:o+=ell(a+3,b-11,2.6,2.6,'#e8603f')
    o+=poly([P(x0,y0,h),P(x1,y0,h),P(x1,ym,r),P(x0,ym,r)],'#e4f4ea',W+' opacity=".75"')
    o+=poly([P(x0,y1),P(x1,y1),P(x1,y1,h),P(x0,y1,h)],'#8fcabb',W+' fill-opacity=".38"')
    o+=poly([P(x1,y1),P(x1,y0),P(x1,y0,h),P(x1,ym,r),P(x1,y1,h)],'#c5e9dc',W+' fill-opacity=".45"')
    o+=poly([P(x0,y1,h),P(x1,y1,h),P(x1,ym,r),P(x0,ym,r)],'#a5d8c8',W+' fill-opacity=".55"')
    for k in range(1,4):
        x=x0+(x1-x0)*k/4;o+=line([P(x,y1),P(x,y1,h),P(x,ym,r)],'#f7fbf4',2.2)
    o+=line([P(x0,y1,h/2),P(x1,y1,h/2)],'#f7fbf4',2)+line([P(x1,y0,h),P(x1,y1,h)],'#f7fbf4',2.2)
    o+=poly([P(x1,ym+20),P(x1,ym-20),P(x1,ym-20,50),P(x1,ym+20,50)],'#1f5136','stroke="#f7fbf4" stroke-width="2.4"')
    a,b=P(x1,ym-12,25);return o+ell(a,b,2.2,2.2,'#f0c14b')

def rrect(x0,y0,x1,y1,rad,k=7):
    o=[]
    for cx,cy,a0 in((x1-rad,y1-rad,0),(x0+rad,y1-rad,90),(x0+rad,y0+rad,180),(x1-rad,y0+rad,270)):
        for i in range(k+1): a=math.radians(a0+90*i/k);o.append((cx+rad*math.cos(a),cy+rad*math.sin(a)))
    return o
GID=[0]
def solid(l,z0,z1,top,left,right,op=1,opt=None,ln='#ffffff',lw=.9):
    """Rounded block: one shaded wall wrapping the visible side, plus its top."""
    n=len(l);i=min(range(n),key=lambda q:l[q][0]-l[q][1]);j=max(range(n),key=lambda q:l[q][0]-l[q][1])
    ch=[l[(i-q)%n] for q in range((i-j)%n+1)]           # from the left silhouette past the front corner to the right one
    f=max(range(len(ch)),key=lambda q:ch[q][0]+ch[q][1]);a=P(*ch[0])[0];b=P(*ch[-1])[0];m=(P(*ch[f])[0]-a)/(b-a)*100
    GID[0]+=1;g=f'eg{GID[0]}'
    o=f'<linearGradient id="{g}"><stop offset="0" stop-color="{left}"/><stop offset="{m-5:.0f}%" stop-color="{left}"/><stop offset="{m+5:.0f}%" stop-color="{right}"/><stop offset="1" stop-color="{right}"/></linearGradient>'
    e=f'stroke="{ln}" stroke-width="{lw}" stroke-linejoin="round"'
    return o+poly([P(x,y,z0) for x,y in ch]+[P(x,y,z1) for x,y in ch[::-1]],f'url(#{g})',f'fill-opacity="{op}" {e}')+poly([P(x,y,z1) for x,y in l],top,f'fill-opacity="{op if opt is None else opt}" {e}')
def ringP(x,y,z,r,fill,st='none',w=1,extra=''):    # circle lying flat
    a,b=P(x,y,z);return ell(a,b,r*1.22,r*.57,fill,f'stroke="{st}" stroke-width="{w}" {extra}')
EK=.84
def ecoS(x,y): return 191+(x-191)*EK,422+(y-422)*EK     # shrinks toward the left corner of the plate
def chains(l):
    n=len(l);i=min(range(n),key=lambda q:l[q][0]-l[q][1]);j=max(range(n),key=lambda q:l[q][0]-l[q][1])
    return [l[(i-q)%n] for q in range((i-j)%n+1)],[l[(i+q)%n] for q in range((j-i)%n+1)]     # near and far edge, left to right
def hull(l,z0,z1): fr,bk=chains(l);return [P(x,y,z0) for x,y in fr]+[P(x,y,z1) for x,y in bk[::-1]]
def ecofab():
    """EcoFAB 2.0 in the language of the greenhouse: flat tinted panels, one tone per face, white frame on the near edges only."""
    for _ in range(36): R.random()
    q=random.Random(6);X0,Y0,X1,Y1=58,364,268,484;x0,y0,x1,y1=101,370,225,478;H=98;cy=(Y0+Y1)/2;cx=(x0+x1)/2
    FR='#f7fbf4'
    def pan(l,fill,op,lw=0,ex=''): return poly(l,fill,f'fill-opacity="{op}" '+(f'stroke="{FR}" stroke-width="{lw}" stroke-linejoin="round" {ex}' if lw else ''))
    ch=rrect(x0,y0,x1,y1,13);fr,bk=chains(ch)
    def rb(l,z0,z1,top,left,right,op,lw): return solid(l,z0,z1,top,left,right,op,op,FR if lw else 'none',lw)
    def column(a,b,wall,lw=1.3):     # post, and the chamber's tab lying over it as one slab, outer corners rounded
        R_=rrect(min(a,wall),b,max(a+18,wall),b+18,5);m=len(R_)//4
        f=(R_[:m]+[(wall,b+18),(wall,b)]+R_[3*m:]) if a>wall else ([(wall,b+18)]+R_[m:3*m]+[(wall,b)])
        return rb(rrect(a,b,a+18,b+18,5),11,35,'#d6ece2','#86bfae','#b2dacb',.80,lw)+rb(f,35,39,'#d9eee5','#93c8b8','#bfe2d5',.86,lw)
    def port(x,lw=1.3):
        a,b=P(x,cy,11);h,w,k=21,8,3.75
        return f'<path d="M{a-w:.1f} {b-h:.1f}V{b:.1f}A{w} {k} 0 0 0 {a+w:.1f} {b:.1f}V{b-h:.1f}Z" fill="#a4d2c3" fill-opacity=".85" stroke="{FR if lw else "none"}" stroke-width="{lw}" stroke-linejoin="round"/>'+ell(a,b-h,w,k,'#5f9a88',f'stroke="{FR if lw else "none"}" stroke-width="{lw}"')
    hx=hull(ch,11,H);hp=' L'.join(f'{a:.1f} {b:.1f}' for a,b in hx)
    o=f'<clipPath id="ecOut"><path clip-rule="evenodd" d="M0 0H1120V995H0ZM{hp}Z"/></clipPath><clipPath id="ecIn"><path d="M{hp}Z"/></clipPath>'
    o+=poly([P(x+3,y+8) for x,y in rrect(X0,Y0,X1,Y1,12)],'#4b6b2b','opacity=".30"')
    for clip,k in(('ecIn',0),('ecOut',1)):
        o+=f'<g clip-path="url(#{clip})">'+rb(rrect(X0,Y0,X1,Y1,12),0,11,'#b4d5c5','#7fae9c','#9cc5b4',.88,1.7*k)+column(x0-24,Y0+11,x0,1.3*k)+port(x0-15.5,1.3*k)+column(x0-24,Y1-29,x0,1.3*k)+'</g>'
    # far walls and floor, plain panels as in the greenhouse
    f=min(bk,key=lambda p:p[0]+p[1]);xa=P(*bk[0])[0];m=(P(*f)[0]-xa)/(P(*bk[-1])[0]-xa)*100
    o+=f'<linearGradient id="egb"><stop offset="0" stop-color="#b9ded0"/><stop offset="{m-4:.0f}%" stop-color="#b9ded0"/><stop offset="{m+4:.0f}%" stop-color="#a9d4c8"/><stop offset="1" stop-color="#a9d4c8"/></linearGradient>'
    o+=pan([P(x,y,11) for x,y in bk]+[P(x,y,H) for x,y in bk[::-1]],'url(#egb)',.74)+pan([P(x,y,11) for x,y in ch],'#a8cfbf',.75)
    o+=ringP(cx,cy,11.2,46,'#d3e8de')+ringP(cx,cy,11.4,42.5,'#5a3a24')
    for k in range(9):
        an=k*.698+q.uniform(-.1,.1);l=[(cx,cy)];tw=q.choice((-1,1))*q.uniform(.08,.18);L=q.randint(6,8)
        for i in range(L): an+=tw;l.append((l[-1][0]+5.0*math.cos(an),l[-1][1]+5.0*math.sin(an)))
        o+=f'<path d="{rib([P(a,b,11.6) for a,b in l],[max(.6,1.8-1.3*i/len(l)) for i in range(len(l))])}" fill="#f6ead0"/>'
    a,b=P(cx,cy,12)
    for d,hh,c in((-31,44,'#2f6e35'),(29,48,'#79ab45'),(-13,66,'#3f7d3c'),(13,70,'#5a9540'),(-40,23,'#3f7d3c'),(39,27,'#79ab45')):
        o+=f'<path d="M{a-2.2:.1f} {b:.1f}Q{a+d*.2:.1f} {b-hh*.9:.1f} {a+d:.1f} {b-hh:.1f}Q{a+d*.45:.1f} {b-hh*.55:.1f} {a+2.6:.1f} {b:.1f}Z" fill="{c}"/>'
    # near walls and lid with the white frame
    o+=solid(ch,11,H,'#e4f4ea','#8fcabb','#c5e9dc',.25,.44,'none',0)
    o+=line([P(*p,39) for p in fr],FR,1.2)+line([P(*p,H) for p in fr],FR,2.2)+poly(hx,'none',f'stroke="{FR}" stroke-width="2.3" stroke-linejoin="round"')
    o+=column(x1+6,Y0+11,x1)+port(x1+15.5)+column(x1+6,Y1-29,x1)
    a,b=ecoS(0,0);return f'<g transform="translate({a:.2f} {b:.2f}) scale({EK})">'+o+'</g>'

# ---------- California trees ----------
RWOPT='B'
def redwood(x,y,s=1,v=0):
    """Coast redwood (Sequoia sempervirens), after photographs: slim straight trunk, dense irregular crown of feathery sprays."""
    a,b=P(x,y);DK,MD,LT,HI=('#21502f','#36713d','#558f45','#84b256')
    def tree(dx,dy,s,seed,H,c0,wd,tw,flat=0,soft=None):
        q=random.Random(seed);X=lambda u:a+dx+u*s;Y=lambda h:b+dy-h*s;o=''
        W=[(0,2.15),(3,1.6),(9,1.24),(22,1.06),(H*.35,.94),(H*.6,.74),(H*.82,.46),(H-4,.14)];W=[(h,w*tw) for h,w in W]
        def band(k0,k1,c,op=1): return f'<path d="{smooth([(X(w*k0),Y(h)) for h,w in W])} L{smooth([(X(w*k1),Y(h)) for h,w in W][::-1])[1:]}Q{X(W[0][1]*(k0+k1)/2):.1f} {Y(-3.4*(1-abs(k0+k1)/2)):.1f} {X(W[0][1]*k0):.1f} {Y(0):.1f}Z" fill="{c}" opacity="{op}"/>'
        o+=band(-1,1,'#98604b')+band(.18,1,'#744536')+band(-.74,-.40,'#b88a72')
        for k,c in((-.18,'#5c3529'),(.06,'#b09384'),(.46,'#5c3529'),(.72,'#97756a')): o+=f'<path d="{smooth([(X(w*k+.25*math.sin(h/9+k*5)),Y(h)) for h,w in W[:6]])}" fill="none" stroke="{c}" stroke-width="{.75*s:.2f}" stroke-linecap="round" opacity=".55"/>'
        def frond(x0,h0,ang,L,th):
            """one flat feathery spray: a thin spine leaf with side leaflets, as one shape"""
            sg=1 if math.cos(ang)>=0 else -1;d=''
            def leaf(px,py,an,l,t):
                ex,ey=px+l*math.cos(an),py+l*math.sin(an)-l*.10;nx,ny=-math.sin(an)*t,math.cos(an)*t;mx,my=px+l*.45*math.cos(an),py+l*.45*math.sin(an)+l*.03
                return f'M{X(px):.1f} {Y(py):.1f}Q{X(mx+nx):.1f} {Y(my+ny):.1f} {X(ex):.1f} {Y(ey):.1f}Q{X(mx-nx):.1f} {Y(my-ny):.1f} {X(px):.1f} {Y(py):.1f}Z'
            d+=leaf(x0,h0,ang,L,th)
            for u,l in((.22,.50),(.42,.46),(.62,.36)):
                px,py=x0+L*u*math.cos(ang),h0+L*u*math.sin(ang)-L*.05*u
                d+=leaf(px,py,ang-sg*.62,L*l,th*.72)
                if u<.6: d+=leaf(px,py,ang+sg*.50,L*l*.72,th*.6)
            return d
        if soft:      # foliage masses hugging the trunk, merged like the oaks; feathery points below
            m=1 if seed%2 else -1;S_=[(m*x_*q.uniform(.85,1.15),y_+q.uniform(-1.2,1.2),rx*q.uniform(.93,1.08),ry) for x_,y_,rx,ry in soft]
            for c,ox,oy,k in(('#21502f',0,-1.5,1.05),('#39743c',.5,.5,.99),('#5a9444',2.2,1.6,.62),('#8ab957',3.4,3.0,.26)):
                if k>.9:
                    d=''
                    for x_,y_,rx,ry in S_:
                        for u in((-.95,-.55,-.1,.4,.85) if rx>5 else (-.8,0,.8)):
                            px,py=x_+u*rx*.86,y_-ry*.55*math.sqrt(max(0,1-u*u*.8));L=(4.6 if rx>5 else 3)*q.uniform(.85,1.15)*k;an=-1.57+u*.8;ex,ey=px+L*math.cos(an),py+L*math.sin(an);d+=f'M{X(px-1.9*k):.1f} {Y(py+1.4+oy):.1f}Q{X(px-.9):.1f} {Y(py-L*.4+oy):.1f} {X(ex):.1f} {Y(ey+oy):.1f}Q{X(px+1.1):.1f} {Y(py-L*.4+oy):.1f} {X(px+1.9*k):.1f} {Y(py+1.4+oy):.1f}Z'
                    o+=f'<path d="{d}" fill="{c}"/>'
                for i,(x_,y_,rx,ry) in enumerate(S_):
                    if k<.5 and (rx<6 or i%3): continue
                    if rx<5 and k<.7: continue
                    for ux,uy,kx,ky in(((-.46,-.16,.60,.74),(.46,-.12,.60,.76),(0,.16,.70,.94)) if k>.5 else ((0,0,1,.9),)):
                        o+=ell(X(x_+ox*rx/10+ux*rx*k),Y(y_+oy*ry/8.5+uy*ry*k),rx*kx*k*s,ry*ky*k*s,c)
            return o
        p1,p2=q.uniform(0,6),q.uniform(0,6);GP=(q.uniform(.12,.2),q.uniform(.34,.44),q.uniform(.56,.66))
        def env(h,side):
            u=(h-c0)/(H-c0);w=wd*min(1,.50+u*3.4)*max(0,1-u**(2.3 if flat else 1.15))**(.75 if flat else .92)+(2.2 if flat else .8)
            return w*(1+.24*math.sin(h/(3.1-.9*u)+p1+side*1.6)+.12*math.sin(h/7.3+p2-side))
        for c,k,gap,yo in((DK,1.04,6.2,-1.9),(MD,1.0,6.4,.2),('F',1,6,0),(LT,.86,9.5,1.6),(HI,.70,21,2.6)):
            d='';d2='';h=c0+(1.5 if c=='F' else 0)
            while h<H-2:
                u=(h-c0)/(H-c0)
                if c=='F':      # sprays facing us: they hide most of the trunk inside the crown
                    if not any(abs(u-g)<.028 for g in GP):
                        w=env(h,0);m=max(3.2,w*.60);d+=frond(q.uniform(-.7,.7),h+m*.55,-1.57+q.uniform(-.25,.25),m*1.05,3.6*min(1,.35+w/20))
                        for sd in(-1,1): d+=frond(-sd*w*.05,h+m*.45,-1.57+sd*q.uniform(.5,.95),m,2.1 if m>6 else 1.5)
                        if u<.86 and q.random()<.75: d2+=frond(w*q.uniform(-.12,.26),h+m*.5,-1.57+q.uniform(.1,.9),m*.8,1.6)
                else:
                    for sd in(-1,1):
                        if c in(LT,HI) and q.random()<(.5 if sd<0 else .12): continue
                        w=env(h,sd)*k*q.uniform(.9,1.1);el=-.44+1.0*u+q.uniform(-.13,.13);x0=sd*w*(.30 if c in(LT,HI) else .05)
                        L=max(2.6,(w-abs(x0))*1.04);d+=frond(x0,h+yo+q.uniform(-.8,.8),el if sd>0 else math.pi-el,L,(3.5 if L>9 else 2.8 if L>5 else 1.8)*(.8 if c in(LT,HI) else 1))
                h+=gap*(1-.62*u)
            o+=f'<path d="{d}" fill="{MD if c=="F" else c}"/>'
            if d2: o+=f'<path d="{d2}" fill="{LT}"/>'
        if flat:   # weathered dead spike above an old crown
            o+=f'<path d="M{X(-.9):.1f} {Y(H-3):.1f}L{X(-.2):.1f} {Y(H+9):.1f}L{X(.9):.1f} {Y(H-3):.1f}Z" fill="#a39488"/><path d="M{X(0):.1f} {Y(H+1.5):.1f}L{X(3.4):.1f} {Y(H+4.4):.1f}" stroke="#a39488" stroke-width="{.8*s:.2f}" stroke-linecap="round"/>'
        else: o+=f'<path d="{frond(0,H-9,1.57,14,1.7)}" fill="{MD}"/>'
        return o
    def ferns(l):
        o=''
        for dx,S_ in l:
            for i,an in enumerate((-74,-48,-20,14,42,70)):
                L=9*S_*s;t_=math.radians(an);ex,ey=a+dx*s+L*math.sin(t_),b+1-L*math.cos(t_)*.75;mx,my=a+dx*s+L*.45*math.sin(t_),b+1-L*.92
                o+=f'<path d="M{a+dx*s:.1f} {b+1.5:.1f}Q{mx-1.1:.1f} {my:.1f} {ex:.1f} {ey:.1f}Q{mx+.8:.1f} {my+3.2*S_*s:.1f} {a+dx*s:.1f} {b+1.5:.1f}Z" fill="{("#3f7a3d","#5c963f")[i%2]}"/>'
        return o
    sh=lambda w:ell(a+6*s,b+3,w*s,6.5*s,'#3f5e25','opacity=".38"');n=x*3+y
    if RWOPT=='A': return sh(20)+tree(0,0,s,n+1,150,64,19,4.5)
    if RWOPT=='B': return sh(30)+tree(0,0,s,n+2,180,33,26,8.6)
    big=s>1
    C1=[(5.6,47,3.6,3.6),(-6,56,5,4.8),(5.5,66,7,6.8),(-6,73,8,7.6),(4,81,9.6,8.4),(-5,88,10,9),(5,96,10.4,9.2),(-4.6,104,10,9.2),(4,112,9.4,9),(-3,120,8.6,8.6),(2.4,128,7.4,8.2),(-.8,136,5.8,7.6),(.4,143,4,6)]
    C2=[(4.4,57,3.2,3.4),(-4.6,66,5,5),(4,75,6.4,6.4),(-3.6,83,7.2,7),(3,91,7.2,7.2),(-2.4,99,6.6,7),(1.6,107,5.6,6.8),(0,115,4.2,6.4),(0,121,2.9,4.8)]
    o=sh(27 if big else 20)
    if big: o+=tree(23,1,s*.86,n+6,128,60,15,3.7,0,C2)
    return o+tree(0,0,s,n+4,148,60,19,5.2,0,C1)+ferns(((-12,.72),(11,.8)) if big else ((-11,.7),(11,.75)))
def oak(x,y,s=1):
    a,b=P(x,y);q=random.Random(x+y*5);o=ell(a+10*s,b+3,38*s,10*s,'#3f5e25','opacity=".38"')
    br=lambda l,w0,w1,c,dx=0:f'<path d="{rib(dense([(a+(x_+dx)*s,b+y_*s) for x_,y_ in l],7),[(w0+(w1-w0)*i/(7*(len(l)-1)))*s for i in range(7*(len(l)-1)+1)])}" fill="{c}"/>'
    T=[([(0,3),(-2,-14),(-6,-30),(-24,-52)],17,6),([(1,3),(2,-16),(5,-32),(27,-54)],15,6),([(0,0),(0,-20),(1,-40),(3,-62)],14,6)]
    o+=f'<path d="M{a-15*s:.1f} {b+3*s:.1f}Q{a-7*s:.1f} {b-3*s:.1f} {a-7*s:.1f} {b-16*s:.1f}H{a+8*s:.1f}Q{a+8*s:.1f} {b-3*s:.1f} {a+17*s:.1f} {b+3*s:.1f}Q{a:.1f} {b+7*s:.1f} {a-15*s:.1f} {b+3*s:.1f}Z" fill="#6b4a31"/>'
    for l,w0,w1 in T: o+=br(l,w0,w1,'#6b4a31')
    for l,w0,w1 in T: o+=br(l,w0*.4,w1*.4,'#8c6644',-2.6)
    C_=[(-36,-58,25,19),(35,-60,26,20),(-17,-79,28,22),(19,-82,29,22),(0,-63,31,19),(1,-95,23,16),(-50,-50,14,11),(51,-51,14,11)]
    for c,dx,dy,k in(('#2c5a2a',0,0,1),('#4d8034',2.5,-4,.86),('#74a340',6,-9,.60),('#a5c65a',9,-13,.30)):
        for i,(x_,y_,rx,ry) in enumerate(C_):
            if k<.5 and i==4: continue
            o+=blob(a+(x_+dx*rx/26)*s,b+(y_+dy*ry/20)*s,rx*k*s,ry*k*s,c,random.Random(i*7+int(x)),11,.085)
    for i in range(26):
        x_,y_,rx,ry=q.choice(C_[:6]);an=q.uniform(0,6.28);d=q.uniform(.2,.8);o+=ell(a+(x_+rx*d*math.cos(an))*s,b+(y_+ry*d*math.sin(an))*s,2.6*s,1.6*s,q.choice(['#8db54c','#86b04a','#b9d56e']),'opacity=".7"')
    return o

# ---------- people ----------
def snorkeler():
    """Swimming face-down across the pond, mask turned to the viewer."""
    x,y=P(300,78);x-=17;y+=6;o=''
    o+=f'<path class="wake" d="M{x-44} {y-12}q22 -9 46 2t44 20M{x-38} {y+6}q20 12 48 18" fill="none" stroke="#e2f5f0" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>'
    b=f'<g transform="translate({x:.1f} {y:.1f}) rotate(17)">'
    b+=ell(-3,5,36,8,'#164f6c','opacity=".35"')
    for sg in(-1,1):   # legs and fins
        b+=f'<path d="M-10 {sg*3}Q-22 {sg*5} -31 {sg*4.6}" fill="none" stroke="#1c2a33" stroke-width="5.2" stroke-linecap="round"/><path d="M-31 {sg*4.6-2.2}L-46 {sg*7.4-4.6}Q-48.500 {sg*7.4} -46 {sg*7.4+4}L-31 {sg*4.6+2.2}Z" fill="#f0b83c" stroke="#c98a22" stroke-width=".8" stroke-linejoin="round"/>'
    b+='<path d="M8 -6Q20 -12 29 -9" fill="none" stroke="#1c2a33" stroke-width="4.6" stroke-linecap="round"/><path d="M7 7Q15 14 25 15" fill="none" stroke="#1c2a33" stroke-width="4.6" stroke-linecap="round"/>'+ell(30.5,-8.7,2.7,2.3,'#f0c3a2')+ell(27,15.2,2.7,2.3,'#f0c3a2')
    b+='<path d="M-13 -5.500Q0 -10.500 12 -7Q16 0 12 7.500Q0 10.500 -13 5.500Q-16 0 -13 -5.500Z" fill="#22343f"/><path d="M-12 -3.500Q0 -7.500 11 -4.500" fill="none" stroke="#4b6473" stroke-width="2" stroke-linecap="round"/><path d="M-13 4Q0 8 12 5" fill="none" stroke="#35b3a4" stroke-width="2.4" stroke-linecap="round"/></g>'
    hx,hy=x+17,y+3.5
    b+=ell(hx,hy,9.4,9,'#22343f')+f'<path d="M{hx-6.600} {hy+1}Q{hx-6} {hy+8} {hx+.5} {hy+8.200}Q{hx+7} {hy+8} {hx+7.200} {hy+1}Z" fill="#f0c3a2"/>'
    b+=f'<rect x="{hx-7.4:.1f}" y="{hy-4.4:.1f}" width="15.200" height="7.800" rx="3.600" fill="#f0b83c"/><rect x="{hx-5.8:.1f}" y="{hy-3:.1f}" width="12" height="5" rx="2.400" fill="#bfe9f2"/><path d="M{hx-4} {hy-1}l2.600 -1.600" stroke="#fff" stroke-width="1.200" stroke-linecap="round"/>'+ell(hx-2.4,hy-.2,.9,1.1,'#26323a')+ell(hx+3,hy-.2,.9,1.1,'#26323a')
    b+=f'<path d="M{hx+1.500} {hy+5.800}Q{hx+9} {hy+7.500} {hx+10.600} {hy+1}Q{hx+11.500} {hy-8} {hx+9.500} {hy-17}" fill="none" stroke="#e2603c" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"/><path d="M{hx+9.900} {hy-13.500}L{hx+9.500} {hy-17}" stroke="#fff3d6" stroke-width="2.800" stroke-linecap="round"/>'
    # water line over the submerged side
    b+=f'<path d="M{x-30} {y+4}Q{x-6} {y+18} {x+20} {y+19}" fill="none" stroke="#bfe6e6" stroke-width="2" stroke-linecap="round" opacity=".8"/>'
    X,Y=x+41,y+12.5;q=random.Random(8);u=math.radians(17);c,n=math.cos(u),math.sin(u)     # where the water closes over them
    L_=lambda a,b_:(X+a*c-b_*n,Y+a*n+b_*c)
    clip=pts([L_(-150,-90),L_(-12,-90),L_(-2,-22),L_(1.5,-8),L_(1.5,8),L_(-2,22),L_(-12,90),L_(-150,90)])
    ring=lambda cx,cy,cl,a,b_:f'<g transform="translate({cx:.1f} {cy:.1f})"><ellipse class="{cl}" rx="{a}" ry="{b_}" fill="none" stroke="#e9f8f5" stroke-width="1.6"/></g>'
    sp=''
    for k in range(13):
        a=-1.25+2.5*k/12+q.uniform(-.08,.08);h=q.uniform(20,38)*(1-.35*abs(a));w=q.uniform(1.5,3)
        sp+=f'<ellipse class="drop" style="--dx:{h*1.05*math.sin(a):.1f}px;--dy:{-h:.1f}px" rx="{w*.85:.1f}" ry="{w*1.15:.1f}" fill="{q.choice(["#ffffff","#dff4f3","#bfe6ea"])}"/>'
    crown='<path class="crown" d="M-17 2Q-19 -9 -23 -15Q-13 -11 -10 -5Q-9 -17 -7 -23Q-1 -14 0 -6Q3 -18 9 -22Q8 -11 10 -5Q15 -12 23 -13Q18 -6 17 2Q0 8 -17 2Z" fill="#f4fcfb" fill-opacity=".92"/>'
    bub=''.join(f'<circle class="bub" style="--k:{k*.05:.2f}s" cx="{x+a}" cy="{y+b_}" r="{z}" fill="#dff4f3" fill-opacity=".5" stroke="#fff" stroke-width=".9"/>' for k,(a,b_,z) in enumerate(((26,5,2.4),(18,9,1.7),(12,2,2.1),(5,7,1.6))))
    under=f'<g transform="translate({x:.1f} {y+4:.1f}) rotate(17)"><ellipse class="under" rx="30" ry="7" fill="#123f58"/></g>'
    return o+f'<clipPath id="cDive"><polygon points="{clip}"/></clipPath><g id="diver">{under}{bub}<g clip-path="url(#cDive)"><g transform="translate({X:.1f} {Y:.1f})"><g class="dive"><g transform="translate({-X:.1f} {-Y:.1f})"><g class="bob">{b}</g></g></g></g></g>{ring(X,Y,"ring",26,11)}{ring(X,Y,"ring r2",26,11)}{ring(x+8,y+4,"ring r3",40,17)}<g transform="translate({X:.1f} {Y:.1f})">{crown}{sp}</g>'+ell(x+2,y+2,58,27,'#fff','fill-opacity="0" class="hit" transform="rotate(14 %.1f %.1f)"'%(x,y))+'</g>'
ME=(385,503)
def lightpatch():
    """Sunlit grass behind the figure, so the raised glove stands out."""
    a,b=P(*ME);l=[(-122,-54),(-96,-92),(-52,-126),(2,-136),(56,-122),(88,-88),(80,-52),(36,-28),(-16,-12),(-58,-4),(-102,-20)]
    d=smooth([(a+x,b+y) for x,y in l],True);g=smooth([(a-14+(x+14)*.74,b-80+(y+80)*.74) for x,y in l],True)
    return f'<path d="{d}" fill="#9cc05a" opacity=".36"/><path d="{g}" fill="#a6c865" opacity=".22"/>'
def me():
    """The site owner as a small figure: lab coat, olive shirt, purple gloves, a flask with a seedling."""
    a,b=P(*ME);o=ell(a+7,b+1,25,8,'#4b6b2b','opacity=".5"')+f'<g transform="translate({a:.1f} {b:.1f}) scale(1.08)">'
    # legs, shoes
    o+='<path d="M-9.500 -31L-8.500 -4H-1.200L-.4 -24L1 -4H8.400L9.500 -31Z" fill="#3b4a5e"/><path d="M1 -28L2 -4H8.400L9.500 -31Z" fill="#2d394a"/><path d="M-10.500 0Q-11 -5 -5 -5H-1V0ZM.8 0V-5H5Q10.500 -5 10.500 0Z" fill="#5a3d2a"/><path d="M-10.700 .3H-1M.8 .3H10.700" stroke="#f3e6c4" stroke-width="1.400" stroke-linecap="round"/>'
    # raised arm (viewer's right) goes behind the coat
    o+='<path d="M10 -52Q20 -47 22.500 -54" fill="none" stroke="#d9e2e0" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    # shirt
    o+='<path d="M-9 -58H9L8 -28H-8Z" fill="#7d6a35"/><path d="M-4.500 -58Q0 -53 4.500 -58Z" fill="#eab994"/>'
    # coat
    o+='<path d="M-6 -59Q-14 -58 -15 -50L-15.500 -19Q-10 -16.500 -3.200 -18L-3.600 -40Z" fill="#fdfefb"/><path d="M6 -59Q14 -58 15 -50L15.500 -19Q10 -16.500 3.200 -18L3.600 -40Z" fill="#e9efeb"/><path d="M-6 -59L-3.600 -40L-9 -47.500L-7.400 -50L-10.500 -51.500Z" fill="#dbe4df"/><path d="M6 -59L3.600 -40L9 -47.500L7.400 -50L10.500 -51.500Z" fill="#cfdad4"/>'
    o+='<path d="M-12.500 -31H-6.200V-25Q-9.400 -23.600 -12.500 -25ZM6.200 -31H12.500V-25Q9.400 -23.600 6.200 -25Z" fill="none" stroke="#bccac3" stroke-width="1"/><path d="M7.500 -44.500H12.500V-40H7.500Z" fill="none" stroke="#bccac3" stroke-width=".9"/><path d="M8.800 -47.500V-42" stroke="#1f5136" stroke-width="1.300" stroke-linecap="round"/><path d="M-3.300 -33h-1M-3.200 -26h-1" stroke="#9fb0a8" stroke-width="1.500" stroke-linecap="round"/>'
    # other arm, relaxed
    o+='<path d="M-9.700 -50Q-14.400 -42 -13.800 -31" fill="none" stroke="#cfdad4" stroke-width="1" stroke-linecap="round"/>'
    hand='<g class="hand">'+ell(0,15.6,3.7,4,'#7d4fc3')+'<path d="M-2.700 16.800L-3.800 20.600M-1 17.800L-1.400 22M.8 17.800L1.100 22.100M2.500 16.800L3.400 21M3 14.300L5.500 16.600" fill="none" stroke="#7d4fc3" stroke-width="1.700" stroke-linecap="round"/></g>'
    o+='<g transform="translate(-13 -52.500)"><g class="arm"><path d="M0 0Q-3.500 5 -4.700 10.500" fill="none" stroke="#f4f8f4" stroke-width="7.600" stroke-linecap="round"/><g transform="translate(-4.700 10.500)"><g class="fore">'+hand+'<path d="M0 0V9.500" fill="none" stroke="#f4f8f4" stroke-width="7.200" stroke-linecap="round"/><path d="M-3.300 12.300H3.300" stroke="#cfdad4" stroke-width="1.300" stroke-linecap="round"/></g></g></g></g>'
    # flask with a seedling in the raised hand
    o+='<path d="M20.500 -71H26V-65L31.500 -55.500Q32 -53 29.500 -53H17Q14.500 -53 15 -55.500L20.500 -65Z" fill="#e6f5f2" fill-opacity=".9" stroke="#9cc4b7" stroke-width="1"/><path d="M18 -60.500H28.500L31 -56Q31.500 -53.600 29.500 -53.600H17Q15 -53.600 15.500 -56Z" fill="#49b8a8"/><path d="M23.200 -62V-78" stroke="#245c2f" stroke-width="1.600"/><path d="M23.200 -73Q16 -74 14.500 -81Q22 -81 23.200 -73ZM23.200 -76Q24 -84 32 -84Q31 -76 23.200 -76Z" fill="#2f7a38"/>'+ell(22.8,-54,4.4,3.7,'#7d4fc3')
    # head: ears, bare scalp, full beard, smile
    y=-73
    o+=f'<path d="M-4.500 {y+8}H4.500V-57Q0 -53.500 -4.500 -57Z" fill="#dda37e"/>'+ell(-13.2,y+1,2.8,3.7,'#e9ae8a')+ell(13.2,y+1,2.8,3.7,'#dfa07c')
    o+=f'<path d="M-13 {y}C-13.500 {y-19} 13.500 {y-19} 13 {y}C13 {y+9} 7 {y+14} 0 {y+14}C-7 {y+14} -13 {y+9} -13 {y}Z" fill="#f6cdb0"/><path d="M5 {y-13}C11 {y-10.500} 13.300 {y-6} 13 {y}C13 {y+9} 7 {y+14} 2 {y+14}C10 {y+8} 11 {y-4} 5 {y-13}Z" fill="#e5ae8b" opacity=".7"/>'+ell(-4.5,y-9.5,4.4,2.4,'#fff','opacity=".45" transform="rotate(-18 -4.500 -82)"')
    o+=f'<path d="M-13 {y+.5}Q-10.800 {y+2} -10 {y+4.500}Q-6 {y+2.600} -3.500 {y+3.600}Q0 {y+2.400} 3.500 {y+3.600}Q6 {y+2.600} 10 {y+4.500}Q10.800 {y+2} 13 {y+.5}C13.400 {y+10} 7.500 {y+16.500} 0 {y+16.500}C-7.500 {y+16.500} -13.400 {y+10} -13 {y+.5}Z" fill="#6b4630"/><path d="M4 {y+15.800}Q12 {y+12} 13 {y+.5}Q11.400 {y+2} 10.600 {y+5}Q10 {y+12} 4 {y+15.800}Z" fill="#533422"/>'
    o+=f'<path d="M-4.600 {y+6.600}Q0 {y+11.200} 4.600 {y+6.600}Q0 {y+7.600} -4.600 {y+6.600}Z" fill="#fff" stroke="#a5584a" stroke-width=".9" stroke-linejoin="round"/>'
    o+=ell(-5,y-1.6,1.5,1.9,'#2c3a44')+ell(5,y-1.6,1.5,1.9,'#2c3a44')+ell(-4.5,y-2.3,.5,.6,'#fff')+ell(5.5,y-2.3,.5,.6,'#fff')
    o+=f'<path d="M-7.800 {y-5.400}Q-5.200 {y-7} -2.600 {y-5.600}M2.600 {y-5.600}Q5.200 {y-7} 7.800 {y-5.400}" fill="none" stroke="#7d5238" stroke-width="1.400" stroke-linecap="round"/><path d="M-.6 {y-1}Q-2 {y+2} .8 {y+2}" fill="none" stroke="#cf9270" stroke-width="1.100" stroke-linecap="round"/>'
    return o+'<rect x="-30" y="-92" width="66" height="96" rx="20" fill="#fff" fill-opacity="0" class="area"/></g>'

SX,SY=P(220,308)     # in front of the greenhouse
def student(dx,dy,k,skin,shade,hair,shirt,fold,pants,kind,side=0):
    """A pupil in the drawing style of the site owner; side=1/-1 leaves out one arm."""
    y=-73;o=f'<g transform="translate({dx} {dy}) scale({k})">'
    if kind=='long': o+=f'<path d="M-14.500 {y-2}C-16.500 {y+12} -15 {y+22} -11.500 {y+24}H11.500C15 {y+22} 16.500 {y+12} 14.500 {y-2}Z" fill="{hair}"/>'
    o+=f'<path d="M-9 -31L-8 -4H-1.200L-.4 -24L1 -4H8L9 -31Z" fill="{pants}"/><path d="M-10 0Q-10.500 -5 -5 -5H-1V0ZM.8 0V-5H5Q10 -5 10 0Z" fill="#f3f1e8"/><path d="M-10.200 .3H-1M.8 .3H10.200" stroke="#b9bfb4" stroke-width="1.300" stroke-linecap="round"/>'
    for g in(-1,1):
        if g!=side: o+=f'<path d="M{g*11.5} -52Q{g*15.6} -44 {g*15} -34" fill="none" stroke="{skin}" stroke-width="5.200" stroke-linecap="round"/><path d="M{g*11} -53Q{g*14.4} -49 {g*14.9} -43.500" fill="none" stroke="{fold}" stroke-width="7" stroke-linecap="round"/>'+ell(g*15,-32,3.2,3.5,'#7d4fc3')
    o+=f'<path d="M-6 -59Q-13.500 -58 -13.800 -50L-11.600 -47L-11.400 -28Q0 -25.500 11.400 -28L11.600 -47L13.800 -50Q13.500 -58 6 -59Z" fill="{shirt}"/><path d="M4 -58.800H6Q13.500 -58 13.800 -50L11.600 -47L11.400 -28Q8 -27 5 -26.800Q8 -42 4 -58.800Z" fill="{fold}"/><path d="M-4.600 -59.200Q0 -53.600 4.600 -59.200Z" fill="{shade}"/>'
    o+=f'<path d="M-4.200 {y+8}H4.200V-58Q0 -54.500 -4.200 -58Z" fill="{shade}"/>'+ell(-12.9,y+1,2.5,3.3,skin)+ell(12.9,y+1,2.5,3.3,shade)
    o+=f'<path d="M-12.800 {y}C-13.300 {y-19} 13.300 {y-19} 12.800 {y}C12.800 {y+9} 7 {y+14} 0 {y+14}C-7 {y+14} -12.800 {y+9} -12.800 {y}Z" fill="{skin}"/>'
    o+=ell(-4.8,y+.2,1.4,1.8,'#2c3a44')+ell(4.8,y+.2,1.4,1.8,'#2c3a44')+ell(-4.3,y-.5,.5,.6,'#fff')+ell(5.3,y-.5,.5,.6,'#fff')
    o+=f'<path d="M-7.200 {y-3.600}Q-5 {y-5} -2.800 {y-3.900}M2.800 {y-3.900}Q5 {y-5} 7.200 {y-3.600}" fill="none" stroke="{hair}" stroke-width="1.200" stroke-linecap="round"/><path d="M-3.800 {y+6.400}Q0 {y+10.200} 3.800 {y+6.400}Q0 {y+7.400} -3.800 {y+6.400}Z" fill="#fff" stroke="#a5584a" stroke-width=".9" stroke-linejoin="round"/>'
    if kind=='glasses': o+=f'<path d="M-8.300 {y+.2}a3.500 3.500 0 1 0 7 0a3.500 3.500 0 1 0 -7 0M1.300 {y+.2}a3.500 3.500 0 1 0 7 0a3.500 3.500 0 1 0 -7 0M-1.300 {y-.3}Q0 {y-1} 1.300 {y-.3}" fill="none" stroke="#3b4a5e" stroke-width=".9"/>'
    if kind=='curly': o+=''.join(ell(a_,y+b_,c_,c_*.92,hair) for a_,b_,c_ in((-11.5,-6,4.4),(-8.500,-11.5,5.2),(-2.500,-14.5,5.8),(4,-14.3,5.8),(9.300,-10.8,5),(11.700,-5.5,4)))
    elif kind=='long': o+=f'<path d="M-14.400 {y+3}C-16.500 {y-22} 16.500 {y-22} 14.400 {y+3}Q12.500 {y-5} 5 {y-10.500}Q-3 {y-5.500} -10.500 {y-5}Q-13.200 {y-3} -14.400 {y+3}Z" fill="{hair}"/>'
    else: o+=f'<path d="M-13.800 {y-.5}C-16 {y-21} 13 {y-23} 13.800 {y-.5}Q12.600 {y-6} 9 {y-8.500}Q3 {y-6} -4 {y-9}Q-9 {y-8} -11.200 {y-5}Q-13 {y-3.500} -13.800 {y-.5}Z" fill="{hair}"/>'
    return o+'</g>'
def looker(dx,dy,k,skin,shade,hair,shirt,fold,pants,kind,point=False):
    """Same pupil, head turned to the left and slightly down, hands free."""
    y=-73;g=student(dx,dy,k,skin,shade,hair,shirt,fold,pants,kind,-1 if point else 0).replace('#7d4fc3',skin)
    a=g.index(ell(-4.8,y+.2,1.4,1.8,'#2c3a44'));m='stroke="#a5584a" stroke-width=".9" stroke-linejoin="round"/>';b=g.index(m,a)+len(m)
    if kind=='glasses': b=g.index('stroke="#3b4a5e" stroke-width=".9"/>',b)+len('stroke="#3b4a5e" stroke-width=".9"/>')
    face=g[a:b].replace(ell(-4.3,y-.5,.5,.6,'#fff'),ell(-5.3,y+.1,.5,.6,'#fff')).replace(ell(5.3,y-.5,.5,.6,'#fff'),ell(4.3,y+.1,.5,.6,'#fff'))
    nose=f'<path d="M-1.200 {y+1.2}Q-3 {y+4} -.4 {y+4}" fill="none" stroke="{shade}" stroke-width="1.100" stroke-linecap="round"/>'
    g=g[:a]+f'<g transform="translate(-4.600 1.600) scale(.94 1)">'+face+nose+'</g>'+g[b:]
    e1,e2=ell(-12.9,y+1,2.5,3.3,skin),ell(12.9,y+1,2.5,3.3,shade);assert e1 in g and e2 in g
    g=g.replace(e1,'').replace(e2,'')
    ear=ell(9.4,y+2,2.3,3.2,shade)
    back={'curly':''.join(ell(p,y+q,c,c,hair) for p,q,c in((11.6,-2.5,4),(11.8,2,3.2))),'long':f'<path d="M14.400 {y+3}C15.500 {y-6} 12 {y-9} 7.500 {y-9}Q10.500 {y-2} 9.500 {y+9}Q12 {y+16} 11.500 {y+24}Q15.500 {y+16} 14.400 {y+3}Z" fill="{hair}"/>','glasses':f'<path d="M13.800 {y-.5}Q13.500 {y-8} 8.500 {y-9}Q10 {y-3} 11.400 {y+.5}Q13 {y+3} 12.700 {y+3.500}Z" fill="{hair}"/>'}[kind]
    if kind=='glasses': back+=f'<path d="M3.600 {y+1.7}L9 {y+.8}" stroke="#3b4a5e" stroke-width=".9"/>'
    arm=f'<path d="M-11 -52L-19.500 -46.500L-27.500 -47.500" fill="none" stroke="{skin}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M-10.500 -53L-17.500 -48.500" stroke="{shirt}" stroke-width="7.200" stroke-linecap="round"/>'+ell(-29,-47.8,3,2.6,skin)+f'<path d="M-30 -48.200L-34 -48.600" stroke="{skin}" stroke-width="1.800" stroke-linecap="round"/>' if point else ''
    return g[:-4]+(back+ear if kind!='long' else back)+arm+'</g>'
def visitors():
    o=f'<g transform="translate({SX:.1f} {SY:.1f})">'
    for x,y in((4,-12),(-27,5),(37,7)): o+=ell(x,y,20,6.3,'#4b6b2b','opacity=".42"')
    o+=looker(1,-13,.92,'#a9714f','#8d5b3e','#33241d','#e2b04a','#c9953a','#46566b','curly')
    o+=looker(-31,4,.92,'#f3c7a6','#dda37e','#4a3024','#d9694f','#bd5440','#3b4a5e','long',True)
    o+=looker(33,6,.92,'#e8b48d','#cf9871','#8a5a34','#4f9f97','#3f857f','#5b5348','glasses')
    return o+'<rect x="-62" y="-102" width="118" height="112" rx="24" fill="#fff" fill-opacity="0" class="area"/></g>'
MY0,MY1,MXB,MZ0,MZ1=364,480,74,54,106     # map board
LAND=[[(-166,66),(-150,71),(-125,70),(-95,72),(-80,66),(-79,57),(-65,60),(-56,51),(-66,44),(-75,38),(-81,31),(-81,25),(-90,30),(-97,26),(-95,18),(-87,17),(-79,8),(-92,13),(-105,20),(-114,30),(-124,40),(-126,50),(-140,59),(-160,57)],
[(-54,60),(-42,60),(-22,70),(-26,79),(-55,79),(-56,70)],
[(-78,8),(-62,10),(-50,1),(-35,-7),(-40,-21),(-55,-34),(-66,-45),(-69,-54),(-74,-48),(-71,-25),(-81,-6)],
[(-17,16),(-8,33),(10,36),(32,31),(43,12),(51,11),(40,-5),(38,-18),(27,-33),(18,-34),(12,-15),(9,4),(-8,5)],
[(-9,38),(-2,46),(2,51),(9,56),(5,61),(18,70),(40,67),(70,72),(105,76),(140,72),(178,67),(160,60),(142,54),(134,43),(122,38),(121,29),(108,20),(107,10),(103,3),(98,13),(90,22),(79,8),(72,20),(60,25),(54,17),(44,14),(35,31),(34,37),(24,37),(14,41),(4,43),(-5,37)],
[(114,-22),(130,-12),(142,-11),(153,-27),(148,-38),(136,-33),(116,-34)]]
ISLES=[(-3,55,4,5),(138,37,4,7),(47,-19,3.5,8),(102,-1,7,4),(114,1,6,6),(140,-5,9,4),(173,-42,4,7)]
PINS=[(-122,38),(-79,36),(-3,49),(17,52),(145,-37)]     # Berkeley, North Carolina, Juelich, Cologne (spread apart to be readable), Melbourne
def mapstand():
    """The five-lab study: a world map with five pins and, on a table in front of it, the EcoFAB they all used."""
    y0,y1,x,z0,z1=MY0,MY1,MXB,MZ0,MZ1     # the board runs from the back (right) to the front (left) and faces the path
    W=lambda lo,la:P(x,y1-6-(lo+172)/354*(y1-y0-12),z0+5+(la+58)/140*(z1-z0-10))
    o=''.join(poly([P(x-22,y-1),P(x-22,y+13),P(x+18,y+17),P(x+18,y+3)],'#4b6b2b','opacity=".25"') for y in(y0+18,y1-24))
    for y in(y0+18,y1-24): o+=box(x-20,y,x+14,y+6,0,4,'#c79a63','#b8834b','#94683c')+box(x-5,y,x-1,y+6,4,z1-4,'#c79a63','#b8834b','#94683c')
    o+=box(x-4,y0,x,y1,z0,z1,'#2b6a48','#17402a','#1f5136')+poly([P(x,y0+4,z0+4),P(x,y1-4,z0+4),P(x,y1-4,z1-4),P(x,y0+4,z1-4)],'#d9eceb')
    for l in LAND: o+=f'<path d="{smooth([W(*p) for p in l],True)}" fill="#7fae6a"/>'
    for lo,la,a,b in ISLES: o+=poly([W(lo+a*math.cos(t*.785),la+b*math.sin(t*.785)) for t in range(8)],'#7fae6a')
    for k,p in enumerate(PINS):
        a,b=W(*p);o+=f'<g class="pin" style="animation-delay:{k*.12:.2f}s"><g transform="translate({a:.1f} {b:.1f}) scale(.76) translate({-a:.1f} {-b:.1f})"><path d="M{a:.1f} {b:.1f}C{a-1.2:.1f} {b-4:.1f} {a-4.6:.1f} {b-5.6:.1f} {a-4.6:.1f} {b-9:.1f}A4.6 4.6 0 0 1 {a+4.6:.1f} {b-9:.1f}C{a+4.6:.1f} {b-5.6:.1f} {a+1.2:.1f} {b-4:.1f} {a:.1f} {b:.1f}Z" fill="#d9502f" stroke="#fff" stroke-width=".8"/>'+ell(a,b-9.2,1.7,1.7,'#fff')+'</g></g>'
    # table
    a0,b0,a1,b1,h=104,392,218,458,27;o+=poly([P(a0-2,b0),P(a1+8,b0),P(a1+8,b1+9),P(a0-2,b1+9)],'#4b6b2b','opacity=".3"')
    for u,v in((a0+4,b0+4),(a1-9,b0+4),(a0+4,b1-9),(a1-9,b1-9)): o+=box(u,v,u+5,v+5,0,h-4,'#a87540','#b8834b','#94683c')
    o+=box(a0,b0,a1,b1,h-4,h,'#dcb47c','#b8834b','#94683c')
    for k in(1,2,3): v=b0+(b1-b0)*k/4;o+=line([P(a0+1.5,v,h),P(a1-1.5,v,h)],'#c0925a',1)     # planks
    f=.43;cx,cy=P((a0+a1)/2,(b0+b1)/2,h);u,v=ecoS(*P(163,424,0))
    return o+f'<g class="lift"><g transform="translate({cx:.1f} {cy:.1f}) scale({f}) translate({-u:.1f} {-v:.1f})">{SP["ecofab0"]}</g></g>'+poly([P(x,y1,z1),P(x,y0,z1),P(x,y0,z0),P(a0,b0,h),P(a1,b0,h),P(a1,b0),P(a1,b1),P(a0,b1),P(a0,b1,h),P(x,y1,z0)],'#fff','fill-opacity="0" class="area"')
def mushroom(a,b,s):
    o=ell(a+6*s,b+2,22*s,7*s,'#4b6b2b','opacity=".5"')
    o+=f'<path d="M{a-7*s:.1f} {b:.1f}Q{a-4*s:.1f} {b-25*s:.1f} {a-5*s:.1f} {b-48*s:.1f}H{a+5*s:.1f}Q{a+5*s:.1f} {b-25*s:.1f} {a+8*s:.1f} {b:.1f}Q{a:.1f} {b+5*s:.1f} {a-7*s:.1f} {b:.1f}Z" fill="#f5ead0"/>'
    o+=f'<path d="M{a-7*s:.1f} {b:.1f}Q{a-4*s:.1f} {b-25*s:.1f} {a-5*s:.1f} {b-48*s:.1f}H{a-1*s:.1f}Q{a-1*s:.1f} {b-25*s:.1f} {a-1*s:.1f} {b+3*s:.1f}Z" fill="#d8c49c"/>'
    y=b-46*s
    o+=ell(a,y,33*s,9*s,'#e7d3ab')+ell(a,y+1*s,22*s,5*s,'#cfb585')
    o+=f'<path d="M{a-34*s:.1f} {y:.1f}C{a-32*s:.1f} {y-46*s:.1f} {a+32*s:.1f} {y-46*s:.1f} {a+34*s:.1f} {y:.1f}Q{a:.1f} {y+9*s:.1f} {a-34*s:.1f} {y:.1f}Z" fill="url(#gCap)"/>'
    for dx,dy,r in((-15,13,4.6),(3,24,5),(17,11,4),(-3,8,3),(-24,4,2.6),(26,3,2.4)): o+=ell(a+dx*s,y-dy*s,r*s*1.15,r*s*.8,'#fbeedd')
    return o
MX,MY=540,118
def mushrooms():
    o=''
    for x,y,s in((MX-12,MY-62,.74),(MX,MY,1.12),(MX+6,MY+52,.62)):
        a,b=P(x,y);o+=mushroom(a,b,s)
    a,b=P(MX,MY)
    return o+''.join(f'<circle class="spore" style="animation-delay:-{k*.7:.1f}s" cx="{a+R.uniform(-34,34):.0f}" cy="{b-84+R.uniform(-8,8):.0f}" r="2.4" fill="#b8402e"/>' for k in range(7))
def mushcorner():
    q=random.Random(3);a,b=P(*MC[1][:2])
    return ''.join(mushroom(*P(x,y),s) for x,y,s in MC)+''.join(f'<circle class="spore" style="animation-delay:-{k*.7:.1f}s" cx="{a+q.uniform(-26,26):.0f}" cy="{b-62+q.uniform(-6,6):.0f}" r="2" fill="#b8402e"/>' for k in range(7))
def mycelium():
    out=[]
    def hy(t,v,ang,L,w):
        l=[(t,v)];bend=0
        for i in range(int(L/7)):
            bend=bend*.8+R.uniform(-.13,.13);ang+=bend;t+=7*math.cos(ang);v+=7*math.sin(ang)
            if v<16: ang=abs(ang);v=16;bend=0
            if t<S+205 or t>2*S-8 or v>196: break
            l.append((t,v))
            if w>.8 and R.random()<.24: hy(t,v,ang+R.choice([-1,1])*R.uniform(.5,1),L*.5,w*.72)
        if len(l)>2: out.append(f'<path d="{smooth([F(*p) for p in l])}" fill="none" stroke="#fdf6e6" stroke-width="{w:.1f}" stroke-linecap="round" opacity=".88"/>')
    for k in range(7): hy(2*S-MY+R.uniform(-46,34),12,math.pi/2+R.uniform(-.95,.8),R.uniform(110,200),2.2)
    return ''.join(out)

def plant():
    a,b=P(520,520)
    o=f'<g transform="translate({a*.5:.1f} {b*.5:.1f}) scale(.5)">'+ell(a+16,b+3,62,19,'#4b6b2b','opacity=".55"')
    def blade(dx,h,w,c1,c2,droop=0):
        tx,ty=a+dx,b-h+droop;mx,my=a+dx*.28,b-h*1.02
        l=f'M{a-w:.1f} {b:.1f}Q{mx-w:.1f} {my:.1f} {tx:.1f} {ty:.1f}Q{mx+w*.2:.1f} {my+w*2.2:.1f} {a:.1f} {b:.1f}Z'
        r=f'M{a:.1f} {b:.1f}Q{mx+w*.2:.1f} {my+w*2.2:.1f} {tx:.1f} {ty:.1f}Q{mx+w*1.4:.1f} {my+w*4:.1f} {a+w:.1f} {b:.1f}Z'
        return f'<path d="{l}" fill="{c1}"/><path d="{r}" fill="{c2}"/>'
    def spike(dx,h,n,lean):
        def at(f): return a+dx*f**1.6, b-h*f
        o=f'<path d="{smooth([at(i/6) for i in range(7)])}" fill="none" stroke="#4b7f36" stroke-width="3.2" stroke-linecap="round"/>'
        for k in range(n):
            x,y=at(.76+.24*k/(n-1))
            for s in((-1,1) if k<n-1 else (0,)):
                o+=f'<g transform="translate({x+s*6:.1f} {y-5:.1f}) rotate({lean+s*36:.0f})">'+line([(0,-12),(0,-27)],'#cfd98a',1.1)+ell(0,-4,5.2,13,'#7da645')+ell(1.8,-4,2.6,11,'#bdd06c')+'</g>'
        return o
    o+='<g class="sway">'
    for z in((-118,118,8,'#2c6636','#3d7d3c',50),(122,124,8,'#4b8a3c','#76a944',48),(-84,168,7,'#2f6e37','#4b8b3d',26),(92,172,7,'#5b9840','#8cba4a',28)): o+=blade(*z)
    o+=spike(-34,236,4,-12)+spike(40,222,4,14)+spike(4,262,5,2)
    for z in((-52,186,7,'#347439','#5a9841',10),(60,178,7,'#4e8f3e','#9ac651',12),(-134,66,7,'#25592f','#37743a',38),(136,70,7,'#5f9b41','#86b548',40),(-18,150,6.5,'#3f823b','#6ea644',0),(24,142,6.5,'#4b8d3d','#a5cd58',0)): o+=blade(*z)
    return o+'</g>'+''.join(line([(a+d,b+3),(a+d*1.7,b-h)],c,3) for d,h,c in((-9,12,'#3b7a38'),(-4,17,'#5a9841'),(2,14,'#76a944'),(7,16,'#8cba4a'),(11,10,'#5b9840')))+'</g>'

# ---------- in the soil ----------
def rod(x,y,L,w,rot,g,fl=True):
    o=f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot})">'
    if fl:o+=f'<path d="M{-L/2:.0f} 0q-6 -7 -12 0t-12 0M{-L/2:.0f} 3q-5 7 -11 3t-10 4" fill="none" stroke="#fff3d6" stroke-width="1.5" opacity=".8" stroke-linecap="round"/>'
    return o+f'<rect x="{-L/2}" y="{-w/2}" width="{L}" height="{w}" rx="{w/2}" fill="url(#{g})"/><rect x="{-L/2+w*.35:.1f}" y="{-w*.32:.1f}" width="{L*.55:.1f}" height="{w*.2:.1f}" rx="{w*.1:.1f}" fill="#fff" opacity=".6"/></g>'
def pocket(x,y,a,b,rot,seed):
    n=random.Random
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot})">'+blob(1,3,a*1.03,b*1.05,'#1d120a',n(seed),10,.05,0,'opacity=".3"')+blob(0,0,a,b,'#c99a5e',n(seed),10,.05)+blob(-.5,-1,a*.97,b*.96,'#dcb27a',n(seed),10,.05)+blob(0,1,a*.92,b*.89,'#2c1b10',n(seed),10,.05)+blob(2,b*.16,a*.8,b*.66,'#47301f',n(seed),10,.05)+'</g>'
BU0=F(S+178,168);PU0=F(S+392,196);BU=F(200,150);PU=F(S+322,207);EU=F(366,166)
def bacteria():
    x,y=BU;o=pocket(x,y,78,50,20,3)
    for i,(dx,dy,L,rot,g) in enumerate(((-38,14,30,-35,'gBac'),(-10,-15,32,12,'gBac2'),(28,-26,30,-24,'gBac'),(8,12,32,-8,'gBac3'),(44,0,26,40,'gBac2'),(-18,34,26,8,'gBac2'),(-46,-8,22,55,'gBac3'))):
        o+=f'<g class="wig" style="animation-delay:-{i*.45:.2f}s">'+rod(x-dx,y+dy,L,12,-rot,g)+'</g>'
    return o
def phage(x,y,s,rot):
    hx=[(13*math.cos(math.radians(60*k-90)),13*math.sin(math.radians(60*k-90))-22) for k in range(6)];m=(0,-22)
    h=poly(hx,'#7a5bb0')+poly([hx[0],hx[1],m],'#b49ade')+poly([hx[1],hx[2],m],'#9478c8')+poly([hx[5],hx[0],m],'#a186d2')+poly([hx[3],hx[4],m],'#5f4394')
    h+='<rect x="-3" y="-10" width="6" height="20" fill="#cbb8ec"/>'+''.join(f'<rect x="-3" y="{-7+k*5}" width="6" height="1.6" fill="#7a5bb0"/>' for k in range(4))+'<rect x="-6" y="9" width="12" height="3" rx="1" fill="#7a5bb0"/>'
    for d in(-1,1):h+=line([(d*4,11),(d*13,4),(d*17,19)],'#cbb8ec',1.8)+line([(d*3,11),(d*7,7),(d*9,19)],'#cbb8ec',1.6)
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot}) scale({s})">{h}</g>'
def phages():
    x,y=PU;o=pocket(x,y,70,46,-20,8)+rod(x+2,y+20,76,24,-20,'gBac3',False)
    for i,(dx,dy,s,r) in enumerate(((-18,4,.95,-20),(22,-9,.95,-16),(-48,-4,.6,-60),(52,6,.55,48))): o+=f'<g class="bob" style="animation-delay:-{i*.8:.1f}s">'+phage(x+dx,y+dy,s,r)+'</g>'
    return o
def iconroot():
    """Root for the research page: thick, gently bent, with side roots; no root hairs."""
    tx,ty=TIP[-1];l=dense([(tx+94,ty-58),(tx+70,ty-45),(tx+47,ty-35),(tx+26,ty-17),(tx,ty)],12);n=len(l)-1
    w=[8.4-3.6*i/n-(1.5*((i/n-.88)/.12)**2 if i/n>.88 else 0) for i in range(n+1)];rs=[]
    for f,c in((.30,[(-3,9),(-1,19),(-6,29),(-5,40)]),(.36,[(-9,-5),(-19,-6),(-28,-12)]),(.52,[(-1,9),(-6,18),(-5,28),(-9,36)]),(.60,[(-9,-4),(-17,-9),(-27,-9)]),(.74,[(-1,8),(-6,14),(-7,22)])):
        x,y=l[int(n*f)];p=dense([(x,y)]+[(x+a,y+b) for a,b in c],6);m=len(p)-1;rs.append((p,[2.9-1.9*i/m for i in range(m+1)]))
    k=lambda f:int(n*f)
    return rootlayers(rs+[(l,w)],'',0)+''.join(f'<path d="{rib(l[k(f):],w[k(f):])}" fill="#dc9a45" opacity="{a}"/>' for f,a in((.86,.16),(.89,.22),(.92,.34),(.95,.5)))
def glow(): x,y=EU;return ell(x,y,64,56,'#f3dc9a','opacity=".26"')+ell(x,y,44,38,'#f3dc9a','opacity=".34"')
def exud(rs=1):
    tx,ty=TIP[-1];o='' if rs==1 else glow()
    if rs!=1: o+=iconroot()
    if rs==1:
        for i in range(18):      # keeps the random sequence, so nothing else in the picture moves
            R.uniform(0,1);R.uniform(0,1);R.choice([0,1,2,3])
            if i%3: R.uniform(0,1)
    M=[(2.62,9,1),(3.55,10,0),(1.72,10,0),(4.35,12,0),(2.15,17,0),(3.1,19,1),(3.95,20,1),(1.45,21,1),(2.62,26,0),(3.5,28,0),(1.95,28,1),(4.4,25,0)]
    K=['#8fd6c0','#ef8a5a','#f0c14b','#fff3d6']
    for i,(an,d,hx) in enumerate(M):
        dx,dy=math.cos(an)*17,math.sin(an)*16;px,py=tx-2+math.cos(an)*d,ty+1+math.sin(an)*d;c=K[(i*3+i//4)%4]
        st=f'style="--dx:{dx:.0f}px;--dy:{dy:.0f}px;animation-delay:-{(i*5%12)*.417:.2f}s"'
        if hx:o+=f'<polygon class="exu" {st} points="{pts([(px+5.4*math.cos(math.radians(60*k)),py+5.4*math.sin(math.radians(60*k))) for k in range(6)])}" fill="none" stroke="{c}" stroke-width="1.8"/>'
        else:o+=f'<circle class="exu" {st} cx="{px:.1f}" cy="{py:.1f}" r="{(3.4,2.7,3.9)[i%3]}" fill="{c}"/>'
    return o
def monarch():
    """Monarch in profile, flying right: orange wings with black veins, black borders with two rows of white dots; carries the letter."""
    x,y=905,128;K_='#231a17'
    o=f'<path d="M{x-250} {y+72}C{x-190} {y-54} {x-150} {y+66} {x-106} {y+22}S{x-84} {y-6} {x-70} {y+10}" fill="none" stroke="#1f5136" stroke-width="2.4" stroke-dasharray="2 9" stroke-linecap="round" opacity=".55"/>'
    dots=lambda l,rr:''.join(f'<circle cx="{a}" cy="{b}" r="{rr}"/>' for a,b in l)
    wing=(f'<path d="M2 1C14 -5 34 -6 42 1C48 9 44 22 35 29C26 35 14 33 9 24C5 16 3 9 2 1Z" fill="{K_}"/>'
      '<path d="M4 3C14 -2 31 -3 37 3C41 9 38 18 31 23.500C24 28 15 27 11.500 20.500C8 14 5.500 9 4 3Z" fill="#ee8a25"/><path d="M4 3C10 0 17 -1.200 24 -1C20 6 18 16 19.500 25.800C16 25.300 13 23.400 11.500 20.500C8 14 5.500 9 4 3Z" fill="#f6a63c"/>'
      f'<path d="M4 3Q16 3 22 8M22 8L38 5M22 8L37.500 15M22 8Q28 14 31 23.500M22 8Q21 16 22 27M4 3Q12 12 14 24.500" fill="none" stroke="{K_}" stroke-width="1.300" stroke-linecap="round" stroke-linejoin="round"/>'
      '<g fill="#fff">'+dots(((41.8,5),(42.4,10.5),(41,16),(38.2,21.2),(34.2,25.8),(29,29),(23.2,30.6),(17.4,30)),.95)+dots(((39.6,8),(39.4,13.4),(36.9,18.8),(32.8,23.7),(26.6,27.2),(20.2,28.2)),.65)+'</g>'
      f'<path d="M1 -9C10 -24 32 -44 52 -45C60 -45 60 -36 56 -28C52 -18 50 -8 44 -3C34 3 14 2 2 0Z" fill="{K_}"/>'
      '<path d="M3 -8C11 -20 26 -33 38 -38.500C41 -33 44 -27 47 -22.500C46 -16 44 -10 40.500 -6.500C31 -1 14 -1.500 3.500 -2.500Z" fill="#ee7d1c"/><path d="M3 -8C11 -20 26 -33 38 -38.500C39 -36 40.300 -33.500 41.600 -31C28 -25 14 -14 3.500 -4.500Z" fill="#f59a33"/>'
      f'<path d="M3 -6Q18 -17 29 -20M29 -20L41 -33M29 -20L47 -22.500M29 -20Q38 -15 44.500 -12M3 -4.500Q20 -9 29 -20M17 -10.200Q29 -8 39 -5M10 -6.600Q20 -4 27 -2" fill="none" stroke="{K_}" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round"/>'
      '<g fill="#ffd9a0"><ellipse cx="45.500" cy="-38" rx="2.700" ry="1.500" transform="rotate(-35 45.500 -38)"/><ellipse cx="48.800" cy="-33.500" rx="2.300" ry="1.300" transform="rotate(-25 48.800 -33.500)"/><ellipse cx="50.200" cy="-28.800" rx="1.900" ry="1.100"/></g>'
      '<g fill="#fff">'+dots(((50,-42.3),(54.6,-40.6),(56,-35.8),(54.2,-30.4),(52,-24.6),(50.2,-18.8),(48.4,-13),(45.8,-7.8)),1.05)+dots(((52.6,-37.4),(51.8,-24),(48.6,-20.2),(46.8,-14.6),(43.6,-9)),.7)+'</g>')
    far=wing
    for a,b in(('#f6a63c','#d9832a'),('#ee8a25','#c96d1c'),('#f59a33','#d67c22'),('#ee7d1c','#c4631a')): far=far.replace(a,b)
    near=wing.replace('#f6a63c','#f9bd62').replace('#ee8a25','#f3a23c')     # paler hindwing, as on the underside
    leg=lambda l:line(l,K_,1.5)
    y+=9;o+=f'<g class="bob"><g transform="translate({x} {y})"><g transform="rotate(-7)">'
    o+=f'<g transform="translate(7 -4)"><g class="flap2"><g transform="rotate(57) scale(-.9 .9)">{far}</g></g></g>'
    # body in profile: abdomen, thorax, head
    o+=f'<path d="M4 -5C-8 -6 -24 -2 -35 5C-38 7.500 -36 10.500 -32 10C-20 9.500 -5 7 5 4Z" fill="{K_}"/><path d="M-7 -3.500L-5.500 5.500M-14 -2L-12.500 7M-21 .8L-19.500 8.300M-27.500 3.800L-26.500 9" stroke="#6b5a50" stroke-width="1" stroke-linecap="round"/>'
    o+=f'<g transform="translate(3 -4)"><g class="flap1"><g transform="rotate(41) scale(-.96 .96)">{near}</g></g></g>'
    o+=f'<path d="M-3 0C-3 -8 5 -11 12 -9C18 -7 19 -1 15 3C10 7 -2 7 -3 0Z" fill="{K_}"/>'+ell(20,-6,5.4,5.2,K_)+ell(22,-7,1.9,2.2,'#6b5a50')+ell(22.5,-7.8,.7,.8,'#fff')
    o+='<g fill="#fff">'+dots(((11,-5.6),(14,-1.6),(8.6,1.2),(3.2,2.6),(17.4,-3)),1)+'</g>'
    o+=f'<path d="M24.500 -3Q28 -1 26.500 1.500Q25 3 24 1.400" fill="none" stroke="{K_}" stroke-width="1.200" stroke-linecap="round"/>'
    for d,(a,b) in(('M21 -11C24 -20 31 -28 40 -31',(40.6,-31.2)),('M23 -10C29 -17 37 -21 46 -21.500',(46.6,-21.5))): o+=f'<path d="{d}" fill="none" stroke="{K_}" stroke-width="1.400" stroke-linecap="round"/>'+ell(a,b,2.2,1.5,K_)
    o+='</g>'+leg([(4,4),(-2,13),(1,22),(-3,30)])+leg([(9,4),(7,14),(10,21),(8,29)])
    o+='<g transform="translate(1 0)"><g transform="rotate(-6 2 43)"><rect x="-22" y="27" width="48" height="32" rx="2" fill="#fffdf4" stroke="#1f5136" stroke-width="1.600"/><path d="M-22 28L2 47L26 28" fill="none" stroke="#1f5136" stroke-width="1.600" stroke-linejoin="round"/><circle cx="2" cy="46" r="4.500" fill="#d9603f"/></g></g>'
    o+=leg([(0,3),(-7,12),(-5,22),(-9,33)])+leg([(12,3),(15,13),(13,21),(16,32)])
    return o+'</g></g>'+ell(x,y-2,60,68,'#fff','fill-opacity="0" class="area"')

# ---------- vegetable bed: cabbage, carrot, potato ----------
def leaflet(x,y,an,l,c):
    """One flat oval leaflet."""
    R_=lambda u,v:f'{x+l*(u*math.cos(an)-v*math.sin(an)):.1f} {y+l*(u*math.sin(an)+v*math.cos(an)):.1f}'
    return f'<path d="M{R_(0,0)}C{R_(.05,-.50)} {R_(.68,-.46)} {R_(1,0)}C{R_(.68,.46)} {R_(.05,.50)} {R_(0,0)}Z" fill="{c}"/>'
def potplant(a,b,k):
    """Potato plant, as plain as the carrots: five leaves, each with a pair of leaflets and a larger one at the tip."""
    o=ell(a,b+.5,9,3.4,'#2b1c12','opacity=".45"')
    for an,L,c in((-2.02,21,'#2f7038'),(-1.10,21,'#2f7038'),(-1.56,23,'#3f8541'),(-2.62,16,'#5a9b48'),(-.52,16,'#74ad50')):
        x,y=a+math.cos(an)*L*.5,b-2+math.sin(an)*L*.5
        o+=line([(a,b-1),(x,y)],c,1.8)
        for sg in(-1,1): o+=leaflet(x,y,an+sg*1.0,L*.42,c)
        o+=leaflet(x,y,an,L*.62,c)
    if k%2==0:
        x,y=a+1,b-25
        o+=''.join(ell(x+2.3*math.cos(z*1.257-1.57),y+2.2*math.sin(z*1.257-1.57),1.9,1.8,'#f8f3fb') for z in range(5))+ell(x,y,1.4,1.4,'#f0b93a')
    return o
def vegbed():
    q=random.Random(4);x0,y0,x1,y1=415,222,532,328
    o=poly([P(x0+4,y0+10),P(x1+16,y0+10),P(x1+16,y1+6),P(x0+4,y1+6)],'#4b6b2b','opacity=".45"')
    o+=box(x0,y0,x1,y1,0,22,'#d9a566','#8f5f35','#b57d48')
    o+=poly([P(x0+7,y0+7,22),P(x1-7,y0+7,22),P(x1-7,y1-7,22),P(x0+7,y1-7,22)],'#4d3322')
    o+=line([P(x0,y1,11),P(x1,y1,11)],'#74492a',1.6)+line([P(x1,y1,11),P(x1,y0,11)],'#93633a',1.6)
    for k in range(4):   # potato plants, back row
        a,b=P(x0+20+k*26,y0+21,22);o+=potplant(a,b,k)
    for k in range(6):   # carrots, middle row
        a,b=P(x0+15+k*17.5,y0+53,22)
        o+=ell(a,b-1,4.6,4.2,'#e8803a')+ell(a+1.2,b-2,2.4,2,'#f6a866')
        o+=''.join(line([(a,b-4),(a+d*.5,b-h*.7),(a+d,b-h)],c,1.9) for d,h,c in((-7,17,'#3f7f38'),(-2.5,22,'#5a9841'),(3,21,'#74a944'),(7.5,15,'#8cba4a')))
    for k in range(4):   # cabbages, front row
        a,b=P(x0+20+k*26,y0+84,22)
        o+=ell(a-8,b-4,9,6.5,'#5f9f78')+ell(a+8,b-4,9,6.5,'#86c096')+ell(a,b-1,10,5.5,'#74b089')+ell(a,b-9,9.5,8.5,'#a9d6a4')+ell(a+2.5,b-11,5.5,5,'#cbe8bf')
        o+=line([(a-5,b-5),(a-1,b-12),(a+4,b-15)],'#74b089',1.2)
    return o
def potato(x,y,n):
    """A lumpy oval with a lit top, a shaded underside, shallow eyes at uneven places and a few skin specks."""
    sh,ang,sc=[([(-14,.5),(-11,-6),(-4,-8.4),(4,-7.4),(11,-5.6),(14.5,.4),(11,6.2),(3,7.6),(-6,8),(-12,5.6)],-26,.9),
               ([(-15.5,0),(-12,-6.6),(-5,-8.6),(3,-7.6),(10,-7),(15.5,-1),(13,5.6),(5,8.4),(-4,7.6),(-12,6)],14,.98),
               ([(-12.5,.5),(-10,-6),(-3,-8.6),(5,-8),(11.4,-3.6),(12,2.6),(7,7.4),(-1,8.2),(-9,6.4)],-40,.86)][n]
    marks=[[(-8.6,-1.5,60,1.5),(1.6,-4.6,-8,1.1),(3.4,3.6,25,1.7),(9.8,.4,75,1.1),(-4,4.8,-10,1)],
           [(-10.4,1.8,70,1.3),(-5.6,-4.6,-20,1.6),(-.6,1.2,15,1.2),(6.6,-3.4,5,1.1),(9.6,2.6,-50,1.7),(2,5.8,5,1)],
           [(-7.6,-1,65,1.4),(-.6,-5,-10,1.1),(1.4,2.2,35,1.7),(7.6,-1.6,80,1)]][n]
    C=lambda f,dx=0,dy=0:smooth([(a*f+dx,b*f+dy) for a,b in sh],True)
    g=f'<path d="{C(1.05,.8,1.8)}" fill="#1d120a" opacity=".3"/><path d="{C(1)}" fill="#a9793f"/><path d="{C(.91,-.5,-.8)}" fill="#c99a59"/><path d="{C(.66,-1.6,-2)}" fill="#d8ae6c" opacity=".75"/>'
    for a,b,t,h in marks: g+=f'<ellipse cx="{a}" cy="{b}" rx="{h}" ry=".42" transform="rotate({t} {a} {b})" fill="#94683a" opacity=".8"/>'
    for a,b in((-9.5,-3.6),(-2,5.8),(4.6,-5.6),(7,5),(11.4,-1.6),(-3.4,-6.6),(-6.4,2.4),(4.8,.2)): g+=f'<circle cx="{a}" cy="{b}" r=".38" fill="#94683a" opacity=".6"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang}) scale({sc})">{g}</g>'
TUB=((S+217,57),(S+256,87),(S+285,54))
def tubers():
    a,b=F(S+252,4);A=(a,b);rs=[]
    def run(c,w0,w1):
        l=dense(c,8);n=len(l)-1;rs.append((l,[w0+(w1-w0)*i/n for i in range(n+1)]))
    T=[F(*z) for z in TUB];(lx,ly),(mx,my),(rx,ry)=T
    run([A,(a-3,b+17),(a-15,b+32),(lx+14,ly-13),(lx+8,ly-3)],1.8,1.2)
    run([A,(a+1,b+22),(a-2,b+44),(mx-6,my-18),(mx-6,my-4)],1.9,1.2)
    run([A,(a+5,b+15),(a+13,b+25),(rx-8,ry-6),(rx-3,ry-1)],1.8,1.2)
    run([(a-7,b+24),(a-9,b+34),(a-14,b+42),(a-14,b+51)],1.1,.5)
    run([(a,b+30),(a+7,b+38),(a+9,b+47),(a+15,b+54)],1.1,.5)
    run([(a-1,b+12),(a-11,b+18),(a-21,b+21),(a-29,b+28)],1.2,.5)
    run([(a+8,b+20),(a+11,b+29),(a+18,b+35)],1.0,.5)
    return '<g id="u-veg">'+rootlayers(sorted(rs,key=lambda z:max(z[1])))+''.join(potato(x,y,n) for n,(x,y) in enumerate(T))+'</g>'

acc=[]
for dt,ang,L_,w in((-34,2.35,300,8),(-14,1.85,285,9),(4,1.55,265,10),(20,1.2,285,9),(40,.82,250,8)): root(S+dt,10,ang,L_,w,0,acc)
# thick lateral root that ends in the exuding tip
cp=[F(S-26,10),F(S-62,18),F(S-98,34),(EU[0]+84,EU[1]-73),(EU[0]+56,EU[1]-53)]
def dense(l,k=6):
    o=[]
    for i in range(len(l)-1):
        g=lambda j:l[min(max(j,0),len(l)-1)]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for z in range(k):
            u=z/k;o.append(tuple(.5*(2*b[m]+(c[m]-a[m])*u+(2*a[m]-5*b[m]+4*c[m]-d[m])*u*u+(3*b[m]-a[m]-3*c[m]+d[m])*u**3) for m in(0,1)))
    return o+[l[-1]]
q=dense(cp)
ROOTL=taper([(x+1.4,y+2.6) for x,y in q],12,12,'#1d120a','opacity=".3"')+taper(q,11,11,'#b08a57')+taper(q,11,11,'#efe0bb','',.2,.8)+taper(q,11,11,'#fbf3dc','opacity=".75"',.5,.2)
roots=drawroots(acc)
extra=[]
for t in(70,225): root(t,12,math.pi/2+R.uniform(-.3,.3),92,3,1,extra)
small=drawroots(extra,'#e3cf9f','#9c7a4b')

SP=dict(plant=plant(),roots=exud(),bacteria=bacteria(),ecofab=ecofab(),greenhouse=greenhouse(),mushrooms=mushrooms(),phages=phages(),monarch=monarch(),me=me(),veg=vegbed())
SP['bed']=vegbed()
# the scene shows small versions; the page icons and the enlarged view keep the detailed originals
SP['ecofab0']=SP['ecofab']
SP['mushrooms']=mushcorner();SP['ecofab']=mapstand();SP['students']=visitors()
MYC=mycelium()
L=[('students','teaching.html','Teaching & mentoring',(SX,SY-122)),
('mushrooms','research.html#ongoing','Ongoing work',P(MC[1][0],MC[1][1],90)),
('ecofab','research.html#reproducible','Reproducible science',P(MXB,(MY0+MY1)/2,MZ1+22)),
('veg','research.html#isotopes','Isotopes & food',P(474,275,72)),
('me','about.html','About me',P(ME[0],ME[1],130)),
('plant','publications.html','All publications',P(520,520,160)),
('roots','research.html#exudates','Root exudates',(EU[0],EU[1]-74)),
('bacteria','research.html#microbes','Microbial responses',(BU[0],BU[1]-66)),
('phages','research.html#phages','Phages & nitrogen',(PU[0],PU[1]-66)),
('monarch','contact.html','Get in touch!',(905,36))]
def decor_back():
    o=pond()
    o+=redwood(30,30,1.02)+redwood(104,30,.86)+redwood(32,104,.82)+oak(198,26,1.08)+oak(26,300,1.12)+snorkeler()
    o+=bush(400,40)+bush(428,64,.8)+stone(232,100,.7)
    for i in range(7):
        a,b=P(226+i*31,186+i*31+8*math.sin(i*2));n=random.Random;o+=blob(a+1,b+2,14,6.8,'#4f7030',n(i),8,.09,0,'opacity=".45"')+blob(a,b,13.5,6.4,'#bdb694',n(i),8,.09)+blob(a,b-1.8,12.6,5.4,'#e2dcbd',n(i),8,.09)
    return o
def decor_mid():
    o=oak(34,520,.62)+bush(236,532,.7)+stone(400,420,.7)+stone(520,392,.6)
    for i in range(60):
        x,y=R.uniform(16,S-14),R.uniform(16,S-14)
        if (x<255 and y<265)or(50<x<285 and 352<y<500)or(330<x<410 and 455<y<535)or(455<x and 50<y<205)or(200<x<400 and 10<y<150)or(400<x and 70<y<350)or(440<x<500 and 440<y<500): continue
        o+=tuft(x,y,R.choice(['#5c8636','#6b9540','#4d7630'])) if i%3 else flower(x,y,R.choice(['#fff6e4','#f4b9c4','#d9603f','#b49ade']))
    return o
def amp(t): return t.replace('&','&amp;')
HIT={'plant':'<ellipse cx="560" cy="560" rx="44" ry="66" fill="none" pointer-events="all"/>'};HIT['mushrooms']='<polygon fill="none" pointer-events="all" points="'+pts([F(S+400,16),F(2*S-6,16),F(2*S-6,150),F(S+430,120)])+'"/>';HIT['veg']='<g fill="none" pointer-events="all">'+''.join(f'<ellipse cx="{F(*z)[0]:.0f}" cy="{F(*z)[1]:.0f}" rx="19" ry="17"/>' for z in TUB)+'</g>'
HIT['roots']=f'<g fill="none" pointer-events="all"><ellipse cx="{EU[0]:.0f}" cy="{EU[1]:.0f}" rx="66" ry="58"/><path d="{smooth(TIP)}" stroke="#000" stroke-opacity="0" stroke-width="15" pointer-events="stroke"/></g>'     # stays still, so the hover cannot flicker
def spot(id):
    s=next(z for z in L if z[0]==id);return f'\n<a class="spot" id="s-{id}" data-id="{id}" href="{s[1]}" aria-label="{amp(s[2])}">{HIT.get(id,"")}<g class="obj">{SP[id]}</g></a>\n'
def labels():
    o=''
    for id,_,t,(x,y) in L:
        w=len(t)*10.3+34;x=min(max(x,w/2+4),1116-w/2)
        o+=f'<g class="lab" id="l-{id}"><rect x="{x-w/2:.0f}" y="{y-22:.0f}" width="{w:.0f}" height="36" rx="18"/><text x="{x:.0f}" y="{y+2:.0f}" text-anchor="middle">{amp(t)}</text></g>'
    return o
def scene():
    return scene0().replace('@@SHADE',SHADE)
def scene0():
    return f'<svg class="scene" viewBox="0 0 1120 995" role="group" aria-label="Interactive cutaway of a soil block: a grass, its roots, and the organisms around them">{DEFS}'+'<clipPath id="cSoil">'+face(lambda t:-1,'#000')+'</clipPath><g clip-path="url(#cSoil)">'+ground()+'<g id="u-mushrooms">'+newmyc()+'</g>'+'@@SHADE'+newroots()+'</g>'+turfs()+lightpatch()+decor_back()+SP['greenhouse']+spot('mushrooms')+decor_mid()+spot('ecofab')+spot('students')+spot('veg')+spot('roots')+spot('bacteria')+spot('phages')+spot('me')+spot('plant')+spot('monarch')+labels()+'</svg>'
def icon(id,vb):
    art=exud(3.2) if id=='roots' else SP.get(id+'0',SP[id])
    bg=pocket(EU[0],EU[1],70,64,0,5) if id=='roots' else ''
    a,z=(f'<clipPath id="cPk"><ellipse cx="{EU[0]:.0f}" cy="{EU[1]:.0f}" rx="63" ry="56"/></clipPath><g clip-path="url(#cPk)">','</g>') if id=='roots' else ('','')
    return f'<svg class="hero-icon" viewBox="{vb}" aria-hidden="true">{DEFS}{bg}{a}{art}{z}</svg>'
