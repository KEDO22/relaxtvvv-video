from base import *
from scipy.ndimage import gaussian_filter
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
AM,LI,TE,RS=(1,.80,.42),(.80,.76,.95),(.42,.92,.78),(1,.47,.42)
def tit(c,s,y,z,col=WH,a=1):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>930: z*=930/w;font(c,z);w=c.text_extents(s)[4]
    c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.14);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(.03,.02,.09,.7*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def nota(c,s): text(c,s,W/2,1322,32,LI,.75,False)
ST=np.random.default_rng(2).uniform(0,1,(170,4))
def spazio(c,g,a=(.05,.03,.12),b=(.17,.09,.27)):
    q=C.LinearGradient(0,0,0,H);q.add_color_stop_rgb(0,*a);q.add_color_stop_rgb(1,*b);c.set_source(q);c.paint()
    for x,y,r,p in ST: c.arc(x*W,y*H,1+2.4*r*r,0,7);c.set_source_rgba(1,.96,.88,.35+.35*math.sin(g*(1+2*p)+p*40)**2);c.fill()
# --- superficie lunare: mappa longitudine/latitudine con i mari principali nelle posizioni reali
def mappa():
    h,w=720,1440;la=np.radians(90-(np.arange(h)+.5)*180/h)[:,None];lo=np.radians((np.arange(w)+.5)*360/w-180)[None];rg=np.random.default_rng(7)
    V=np.stack([np.cos(la)*np.sin(lo),np.sin(la)*np.ones_like(lo),np.cos(la)*np.cos(lo)],-1)
    def dist(a,o): a,o=np.radians(a),np.radians(o);return np.degrees(np.arccos(np.clip(V@np.array([np.cos(a)*np.sin(o),np.sin(a),np.cos(a)*np.cos(o)]),-1,1)))
    nz=sum(k*gaussian_filter(rg.normal(0,1,(h,w)),q,mode='wrap')*q for k,q in ((1,3),(1.2,9),(1.5,24)));nz/=nz.std()
    m=np.full((h,w),.82)+.022*nz
    for a,o,r,d in ((33,-16,19,.30),(28,17,11,.32),(8,31,13,.34),(17,59,8,.33),(-8,51,11,.28),(-15,35,6,.28),(-21,-17,11,.24),(-24,-39,7,.31),(20,-57,14,.30),(4,-50,15,.29),(40,-60,10,.25),(-10,-35,10,.24),(13,4,5,.22),(56,-20,5,.20),(57,0,5,.20),(56,20,5,.20),(27,147,5,.30),(-20,129,3.5,.36),(-19,-93,5,.26),(-50,-170,20,.09)):
        m-=(d*(1/(1+np.exp((dist(a,o)+1.9*nz-r)/1.1))))*np.where(m<.62,.25,1)
    for i in range(420):
        o=rg.uniform(-180,180);a=np.degrees(np.arcsin(rg.uniform(-1,1)));r=1.1+4.2*rg.uniform()**4
        far=abs(o)>90
        if not far and rg.uniform()<.45: continue
        d=dist(a,o);m+=.10*np.exp(-((d-r)/(.22*r+.25))**2)-.085*(d<r*.85)
    for a,o,r in ((-43,-11,34),(10,-20,13),(8,-38,9),(-9,61,8)):   # crateri a raggiera
        d=dist(a,o);an=np.arctan2(la-np.radians(a),(lo-np.radians(o))*np.cos(np.radians(a)))
        m+=.17*np.exp(-d/(r*.45))*(.35+.65*np.clip(np.sin(an*9+a)+.5*np.sin(an*17),0,1.2))*(d>1.5)-.10*(d<1.2)
    return np.clip(m,.25,1.05)
MP=mappa()
_G={}
def griglia(r):
    if r not in _G:
        n=int(2*r+4);q=(np.arange(n)+.5-n/2)/r;x=np.tile(q,(n,1));y=-x.T;d=x*x+y*y;z=np.sqrt(np.clip(1-d,0,1));_G[r]=(n,x,y,z,np.clip((1-np.sqrt(d))*r+.5,0,1))
    return _G[r]
def luna(c,x0,y0,r,lon=0,lat=0,sole=(0,0,1),fondo=.07,tinta=(1,.965,.88)):
    """vista dalla Terra, nord in alto, est lunare a destra. lon/lat: punto al centro del disco"""
    r=int(r);n,x,y,z,al=griglia(r);b=math.radians(lat);Y=y*math.cos(b)+z*math.sin(b);Z=z*math.cos(b)-y*math.sin(b)
    lo=(np.degrees(np.arctan2(x,Z))+lon+180)%360;la=np.degrees(np.arcsin(np.clip(Y,-1,1)))
    v=MP[np.clip(((90-la)*4).astype(int),0,719),(lo*4).astype(int)%1440]
    l=np.clip((x*sole[0]+y*sole[1]+z*sole[2])*2.2+.02,0,1)**.8*(.72+.28*z);k=v*(fondo+(1-fondo)*l)
    o=np.zeros((n,n,4),np.uint8)
    for i,t in enumerate(tinta[::-1]): o[...,i]=np.clip(k*t*al*255,0,255*al)
    o[...,3]=al*255;im=C.ImageSurface.create_for_data(bytearray(o.tobytes()),C.FORMAT_ARGB32,n,n);c.set_source_surface(im,round(x0-n/2),round(y0-n/2));c.paint()
def alone(c,x,y,r,a=.35,col=AM):
    q=C.RadialGradient(x,y,r*.8,x,y,r*1.9);q.add_color_stop_rgba(0,*col,a);q.add_color_stop_rgba(1,*col,0);c.set_source(q);c.arc(x,y,r*1.9,0,7);c.fill()
def fase(e): e=math.radians(e);return (math.sin(e),0,-math.cos(e))
def tetti(c,g):
    for lay,(col,b) in enumerate((((.12,.07,.21),1130),((.06,.035,.12),1220))):
        rg=np.random.default_rng(20+lay);x=-30
        rgba(c,col)
        fin=[]
        while x<W:
            w=rg.uniform(95,170);h=rg.uniform(0,95);c.rectangle(x,b-h,w+1,H);c.fill()
            if rg.uniform()<.55: c.move_to(x-10,b-h+1);c.line_to(x+w/2,b-h-55);c.line_to(x+w+10,b-h+1);c.close_path();c.fill()
            for i in range(2):
                for j in range(3):
                    if rg.uniform()<.4: fin.append((x+w*(.22+.36*i),b-h+28+j*48))
            x+=w
        for a,q in fin:
            if q<1250: rr(c,a,q,20,26,4);rgba(c,AM,.75 if lay else .45);c.fill();rgba(c,col)
def s0(c,t,g,s):
    spazio(c,g,(.06,.035,.15),(.36,.17,.38));alone(c,W/2,790,235,.25);luna(c,W/2,790,235,0,0,fase(62+88*t),.13);tetti(c,g)
    tit(c,'Perché la Luna mostra',280,84);tit(c,'sempre la stessa',370,84);tit(c,'faccia?',475,112,AM);nota(c,'le fasi cambiano, il disegno no')
def freccia(c,x,y,rx,ry,a0,a1,col,sp=10):
    """arco con punta, angoli in schermo"""
    n=40;P=[(x+rx*math.cos(a0+(a1-a0)*i/n),y+ry*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
    c.set_line_width(sp);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,col);c.new_path()
    for p in P: c.line_to(*p)
    c.stroke();h=math.atan2(P[-1][1]-P[-3][1],P[-1][0]-P[-3][0]);X,Y=P[-1]
    c.move_to(X+sp*2.4*math.cos(h),Y+sp*2.4*math.sin(h))
    for d in (2.3,-2.3): c.line_to(X+sp*2.4*math.cos(h+d),Y+sp*2.4*math.sin(h+d))
    c.close_path();c.fill()
def s1(c,t,g,s):
    t1=t_(1,1);spazio(c,g);k=ease((t-t1+.1)/1.35);x,y=W/2,890
    alone(c,x,y,290,.2);luna(c,x,y,290,-360*k)
    if t<t1: tit(c,'Non gira?',360,128,RS)
    else: tit(c,'E invece gira!',360,118,TE);
    if k>0: freccia(c,x,y+60,350,90,math.pi*.93,math.pi*(.93-.86*k)-.001,TE,14)
    nota(c,'rotazione accelerata, vista dallo spazio' if t>=t1 else 'dalla Terra sembra immobile')
def terra(c,x,y,r,an):
    """vista da sopra il polo nord"""
    q=C.RadialGradient(x-r*.3,y-r*.3,r*.1,x,y,r*1.1);q.add_color_stop_rgb(0,.38,.72,.98);q.add_color_stop_rgb(1,.10,.30,.68);c.arc(x,y,r,0,7);c.set_source(q);c.fill()
    c.save();c.arc(x,y,r,0,7);c.clip();c.translate(x,y);c.rotate(-an);c.scale(r,r)
    for P in (((.18,.12),(.75,.05),(1.05,.35),(.7,.75),(.3,.62)),((-.2,.25),(-.05,.8),(-.5,.95),(-.85,.5),(-.5,.2)),((-.15,-.25),(-.75,-.2),(-.9,-.6),(-.35,-.85),(-.1,-.55)),((.3,-.35),(.65,-.45),(.55,-.75),(.28,-.65))):
        n=len(P);c.new_path();M=[((P[i][0]+P[(i+1)%n][0])/2,(P[i][1]+P[(i+1)%n][1])/2) for i in range(n)];c.move_to(*M[-1])
        for i in range(n): c.curve_to(*[P[i][0]]*1,P[i][1],P[i][0],P[i][1],*M[i])
        c.close_path();c.set_source_rgb(.36,.74,.46);c.fill()
    c.arc(0,0,.2,0,7);rgba(c,WH,.95);c.fill();c.restore()
def lunina(c,x,y,r,ver,a=1):
    """dall'alto: meta ambra = faccia visibile, ver = direzione (schermo) della sua punta"""
    c.arc(x,y,r,0,7);c.set_source_rgba(.47,.44,.60,a);c.fill();c.arc(x,y,r,ver-math.pi/2,ver+math.pi/2);c.close_path();rgba(c,AM,a);c.fill()
    c.set_line_width(max(3,r*.09));c.arc(x,y,r,0,7);rgba(c,WH,.85*a);c.stroke()
    c.move_to(x+r*1.62*math.cos(ver),y+r*1.62*math.sin(ver))
    for d in (.42,-.42): c.line_to(x+r*1.12*math.cos(ver+d),y+r*1.12*math.sin(ver+d))
    c.close_path();rgba(c,RS,a);c.fill()
CX,CY_,RO_=335,800,232
def orbita(c,g,th,blocc,rot0=math.pi/2):
    """th: angolo orbitale antiorario visto da nord"""
    c.set_dash([14,16]);c.set_line_width(5);rgba(c,LI,.5);c.arc(CX,CY_,RO_,0,7);c.stroke();c.set_dash([])
    n=int((th-rot0)/(math.pi/2)+1e-6)
    pos=lambda a:(CX+RO_*math.cos(a),CY_-RO_*math.sin(a));ver=lambda a:math.pi-(a if blocc else rot0)
    for i in range(min(4,n+1)):
        a=rot0+i*math.pi/2
        if th-a>.25: lunina(c,*pos(a),50,ver(a),.38)
    terra(c,CX,CY_,92,g*.9);p=pos(th)
    c.set_dash([4,14]);c.set_line_width(5);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,TE,.9);dx,dy=p[0]-CX,p[1]-CY_;c.move_to(CX+dx*.40,CY_+dy*.40);c.line_to(CX+dx*.70,CY_+dy*.70);c.stroke();c.set_dash([])
    lunina(c,*p,54,ver(th));lon=0 if blocc else math.degrees(th-rot0)
    IX,IY=790,1125;c.arc(IX,IY,150,0,7);c.set_source_rgba(.02,.01,.06,.85);c.fill();luna(c,IX,IY,136,lon);c.arc(IX,IY,150,0,7);c.set_line_width(7);rgba(c,TE);c.stroke();text(c,'vista dalla Terra',IX,945,38,TE)
def s2(c,t,g,s):
    spazio(c,g);D=s['end']-s['start'];k=ease((t-.35)/(D-.75));orbita(c,g,math.pi/2+2*math.pi*k,False)
    tit(c,'Se non girasse',320,104);b=abs(((360*k+180)%360)-180)>100;tit(c,'vedremmo il retro' if b else 'su sé stessa',425,72,RS if b else LI);nota(c,'schema semplificato, non in scala')
def s3(c,t,g,s):
    spazio(c,g);t2=t_(3,2);D=s['end']-s['start'];k=min(1,max(0,(t-.3)/(D-1.0)));k=.6*k+.4*ease(k);orbita(c,g,math.pi/2+2*math.pi*k,True)
    if t<t2: tit(c,'1 orbita',320,112,TE);tit(c,'= 1 giro su sé stessa',430,76,AM)
    else: tit(c,'27,3 giorni',340,132*max(.4,pop((t-t2)/.35)),AM);tit(c,'per tutti e due i giri',440,60,LI)
    text(c,'giorno',285,1180,40,LI,.9,False);text(c,f'{27.3*k:.1f}'.replace('.',','),285,1270,88,WH);nota(c,'schema semplificato, non in scala')
def s4(c,t,g,s):
    t1=t_(4,1);spazio(c,g,(.10,.03,.09),(.30,.10,.16));D=s['end']-s['start']
    tf=D-1.15;w0=7.5
    # rotazione rispetto alla Terra: rallenta fino a fermarsi con la faccia ambra verso la Terra
    u=min(t,tf);resto=w0*(tf-u)**2/(2*tf);sp=w0*(1-u/tf);bl=1-u/tf
    x,y,r=700,900,190;def_=ease((t-.5)/1.2);el=.17*def_;lag=.38*bl
    terra(c,190,900,125,g*1.6)
    for i in range(3):
        q=((g*.7+i/3)%1);xx=470-130*q;c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,TE,.9*math.sin(math.pi*q));c.move_to(xx+16,874);c.line_to(xx-8,900);c.line_to(xx+16,926);c.stroke()
    cal=1-ease((t-1.5)/(tf-1.5)) if t>1.5 else 1
    alone(c,x,y,r*1.1,.55*cal+.1,(1,.45,.20))
    c.save();c.translate(x,y);c.rotate(-lag);c.scale(1+el,1-el*.6);c.arc(0,0,r,0,7);c.restore();c.save();c.clip();c.translate(x,y)
    q=C.RadialGradient(-50,-60,20,0,0,r*1.25);mx=lambda a,b:tuple(p*cal+o*(1-cal) for p,o in zip(a,b));q.add_color_stop_rgb(0,*mx((1,.80,.40),(.90,.87,.82)));q.add_color_stop_rgb(1,*mx((.80,.22,.12),(.50,.47,.55)));c.set_source(q);c.paint()
    c.rotate(resto);rg=np.random.default_rng(4)
    for i in range(13): a,d,z=rg.uniform(0,6.3),rg.uniform(40,r*.95),rg.uniform(14,34);c.arc(d*math.cos(a),d*math.sin(a),z,0,7);rgba(c,mx((1,.62,.25),(.62,.59,.62)),.55);c.fill()
    c.restore();ver=math.pi+resto;R=r*(1+el)+14;c.move_to(x+(R+52)*math.cos(ver),y+(R+52)*math.sin(ver))
    for d in (.13,-.13): c.line_to(x+R*math.cos(ver+d),y+R*math.sin(ver+d))
    c.close_path();rgba(c,RS if bl>0 else AM);c.fill()
    if bl>.03:
        L=.35+1.5*bl;freccia(c,x,y,r+98,r+98,-.7+L*.0+.5,-.7+.5-L,WH,10)
    if t<t1: tit(c,'La gravità terrestre',340,92,TE)
    elif bl>0: tit(c,'la deforma e la frena',340,92,RS)
    else: tit(c,'Sincronizzata!',340,112,AM)
    text(c,'Terra',190,1085,42,LI);text(c,'Luna giovane' if cal>.5 else 'Luna',x,1235,42,LI);nota(c,'deformazione esagerata, non in scala')
def s5(c,t,g,s):
    t1=t_(5,1);spazio(c,g,(.03,.05,.12),(.08,.17,.25));x,y,r=W/2,810,270;a=2*math.pi*t/2.6;lo,la=7.7*math.sin(a),6.6*math.sin(a*1.09+1)
    alone(c,x,y,r,.18,TE);luna(c,x,y,r,lo,la)
    # croce fissa al centro del disco e segno fissato sul suolo lunare: si vede il dondolio
    p=math.radians(-lo);q=math.radians(-la);mx,my=x+r*math.sin(p)*math.cos(q),y-r*math.sin(q)
    c.set_line_width(4);rgba(c,WH,.55);c.set_dash([10,12]);c.move_to(x-r-40,y);c.line_to(x+r+40,y);c.move_to(x,y-r-30);c.line_to(x,y+r+30);c.stroke();c.set_dash([])
    c.arc(mx,my,15,0,7);rgba(c,RS);c.fill_preserve();c.set_line_width(5);rgba(c,WH);c.stroke()
    if t<t1: tit(c,'Però dondola',350,116,TE)
    else:
        k=ease((t-t1-.9)/1.6);tit(c,f'{round(50+9*k)}%',345,150,AM);tit(c,'visibile nel tempo' if k>.05 else 'visibile in ogni istante',435,62,LI)
        b=ease((t-t1)/.3);c.push_group();rr(c,120,1165,840,64,32);c.save();c.clip();c.set_source_rgb(.30,.29,.42);c.paint();c.rectangle(120,1165,840*(.5+.09*k),64);rgba(c,AM);c.fill();c.rectangle(538,1165,4,64);rgba(c,INKB);c.fill();c.restore()
        text(c,'visibile',330,1212,42,INKB);text(c,'mai visibile',800,1212,38,WH);c.pop_group_to_source();c.paint_with_alpha(b)
    nota(c,'dondolio accelerato')
INKB=(.10,.05,.18)
def s6(c,t,g,s):
    t1=t_(6,1);spazio(c,g);D=s['end']-s['start'];k=ease((t-t1+.3)/(D-t1-.5));a=math.radians(128-90*k);x,y,r=W/2,880,280
    alone(c,x,y,r,.05+.22*k);luna(c,x,y,r,180,0,(math.sin(a),.25*k,math.cos(a)),.10)
    sx=1150-170*ease((t-t1+.3)/.8)
    if t>t1-.3:
        q=C.RadialGradient(sx,600,30,sx,600,190);q.add_color_stop_rgba(0,1,.88,.5,.8);q.add_color_stop_rgba(1,1,.8,.4,0);c.set_source(q);c.arc(sx,600,190,0,7);c.fill();c.arc(sx,600,62,0,7);c.set_source_rgb(1,.93,.66);c.fill()
    if t<t1: tit(c,'La faccia nascosta',350,100,LI)
    else: tit(c,'Nascosta,',320,108,LI);tit(c,'ma non buia',435,116,AM)
    nota(c,'ricostruzione semplificata del lato nascosto')
SC=[s0,s1,s2,s3,s4,s5,s6]
def f(i,j): return T[i]['frasi'][j][1]
FX=[('ding',.1,.07,523),('plop',f(1,1),.16),('ding',f(1,1)+.9,.06,784)]+[('plop',T[2]['start']+.9*k+.5,.07) for k in range(4)]+[('ding',T[3]['start']+1.6*k+.3,.045,587+98*k) for k in range(4)]+[('ding',f(3,2)+.1,.09,988),('plop',T[4]['start']+.6,.12),('ding',T[4]['end']-1.1,.10,880),('ding',f(5,1)+2.3,.08,988),('ding',f(6,1),.07,659)]
