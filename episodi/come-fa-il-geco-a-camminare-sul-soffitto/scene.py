from base import *
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): k=min(1,max(0,k)); return tuple(x*(1-k)+y*k for x,y in zip(a,b))
SC_,CA,AV,PU=(.05,.17,.15),(.99,.98,.88),(1,.47,.16),(.86,.12,.36)
CO,CS,PA=(.42,.56,.66),(.27,.38,.49),(.80,.86,.84)   # geco tokay: grigio-azzurro, puntini arancio
RN=np.random.default_rng(5).uniform(0,1,(500,5))
def fondo(c,a=(.86,.94,.55),b=(.45,.75,.42)):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def tit(c,s,y,z,col=SC_,a=1):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>940: z*=940/w;font(c,z);w=c.text_extents(s)[4]
    c.new_path();c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.17);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,CA,.95*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def nota(c,s):
    font(c,32,False);w=c.text_extents(s)[4];rr(c,W/2-w/2-22,1282,w+44,48,24);rgba(c,CA,.8);c.fill();text(c,s,W/2,1316,32,SC_,.95,False)
def targa(c,s,x,y):
    font(c,42);w=c.text_extents(s)[4];rr(c,x-w/2-24,y-46,w+48,66,26);rgba(c,SC_,.92);c.fill();text(c,s,x,y,42,CA)
def alone(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.4,*col,a*.35);g.add_color_stop_rgba(1,*col,0);c.new_path();c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def spl(P,n=60):
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for u in np.linspace(0,len(P)-1-1e-6,n):
        i=int(u);t=u-i;a,b,d,e=Q[i:i+4];o.append(.5*((2*b)+(-a+d)*t+(2*a-5*b+4*d-e)*t*t+(-a+3*b-3*d+e)*t**3))
    return np.array(o)
def tubo(c,P,col,n=60,dr=0,dx=0,dy=0,a=1):
    """forma morbida: punti (x,y,raggio) uniti da una curva"""
    S=spl(P,n);c.new_path()
    for x,y,r in S: c.new_sub_path();c.arc(x+dx*r,y+dy*r,max(.5,r*(1-dr)),0,2*math.pi)
    for (x,y,r),(u,v,q) in zip(S,S[1:]):
        L=math.hypot(u-x,v-y)
        if L<1e-6: continue
        nx,ny=-(v-y)/L*(1-dr),(u-x)/L*(1-dr);x+=dx*r;y+=dy*r;u+=dx*q;v+=dy*q
        c.new_sub_path();c.move_to(x+nx*r,y+ny*r);c.line_to(x-nx*r,y-ny*r);c.line_to(u-nx*q,v-ny*q);c.line_to(u+nx*q,v+ny*q);c.close_path()
    c.set_fill_rule(C.FILL_RULE_WINDING);rgba(c,col,a)
    # orientamenti misti: riempi pezzo per pezzo con un gruppo
    p=c.copy_path();c.new_path();c.append_path(p);c.fill_preserve();c.set_line_width(2);c.stroke()
PER,DUT,PAS=.95,.62,62
VEL=2*PAS/(DUT*PER)
def passo(g,ph):
    """spostamento della zampa rispetto al corpo e sollevamento: a terra resta fissa sul soffitto"""
    u=(g/PER+ph)%1
    if u<DUT: return PAS-2*PAS*u/DUT,0
    v=(u-DUT)/(1-DUT);return -PAS+2*PAS*ease(v),math.sin(math.pi*v)
def geco(c,x,y,s,g,k=1):
    """di profilo, appeso al soffitto: y=0 e il soffitto, y cresce verso il basso (lontano dalla superficie)"""
    c.save();c.translate(x,y);c.scale(s,s);b=3*math.sin(g*2*math.pi/PER*2)
    def zampa(sx,ph,col,ant,d):
        dx,al=passo(g,ph);fx=sx+dx+(38 if ant else -30)+d;fy=13+40*al;gx=(sx+fx)/2+(-46 if ant else 46);gy=96+18*al
        tubo(c,[(sx,86+b,34),(gx,gy,23),(fx,fy+6,15)],col,24)
        for q in (-1,-.45,.2,.75,1.15):
            tilt=al*16*q;ex=fx+q*50;ey=fy-4-tilt*.3;tubo(c,[(fx,fy+4,9),((fx+ex)/2,fy+1,8),(ex,ey,12)],col,10)
            c.save();c.translate(ex,ey-7);c.scale(1,.42);c.new_path();c.arc(0,0,13,0,7);c.restore();rgba(c,PA);c.fill()
    lon=mix(CS,(.15,.22,.3),.35)
    zampa(165,.5,lon,True,26);zampa(-165,0,lon,False,26)
    w=10*math.sin(g*2*math.pi/PER)
    tubo(c,[(-150,92+b,48),(-250,98+b,34),(-350,122+w*.5,25),(-440,150+w,16),(-520,160+w*1.6,5)],CO,70)
    for i in range(7): q=i/7;c.new_path();c.arc(-240-i*40,112+b*(1-q)+42*q**1.0+w*q*1.2,10-6*q,0,7);rgba(c,AV,.9);c.fill()
    tubo(c,[(-190,88+b,46),(-90,96+b,66),(30,98+b,68),(140,90+b,54),(215,84+b,43)],CO,60)
    tubo(c,[(-170,70+b,24),(-60,60+b,30),(60,60+b,30),(190,66+b,24)],PA,50)
    tubo(c,[(205,84+b,42),(262,90+b,58),(320,82+b,42),(362,76+b,25)],CO,40)
    tubo(c,[(230,62+b,20),(300,58+b,22),(360,66+b,14)],PA,30)
    for i in range(26):
        px=-190+400*RN[i][0];py=100+52*RN[i][1]+b
        if ((px-10)/215)**2+((py-96-b)/60)**2<.9: c.new_path();c.arc(px,py,5+5*RN[i][2],0,7);rgba(c,AV if i%3 else CA,.95);c.fill()
    # muso: bocca vicino al soffitto, occhio verso il dorso
    c.set_line_width(5);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,(.16,.24,.32));c.new_path();c.move_to(383,72+b);c.curve_to(340,80+b,300,76+b,262,66+b);c.stroke()
    ey=112+b;c.new_path();c.arc(292,ey,27,0,7);rgba(c,(1,.80,.25));c.fill_preserve();c.set_line_width(5);rgba(c,(.16,.24,.32));c.stroke()
    bl=1 if (g%2.6)>.14 else .1;c.save();c.translate(292,ey);c.scale(.30*bl+.02,1);c.new_path();c.arc(0,0,21,0,7);c.restore();rgba(c,(.05,.05,.08));c.fill();c.new_path();c.arc(300,ey+8,5,0,7);rgba(c,WH);c.fill()
    zampa(150,0,CS,True,0);zampa(-150,.5,CS,False,0);c.restore()
CEI=600
def stanza(c,g):
    """una veranda: il soffitto scorre, il geco resta al centro"""
    fondo(c);off=g*VEL*.95
    for i in range(6):
        x=(i*300-off*.45)%1800-300;rr(c,x,770,210,420,24);rgba(c,(.78,.93,.98),.8);c.fill();c.set_line_width(14);rgba(c,CA);rr(c,x,770,210,420,24);c.stroke();c.move_to(x+105,770);c.line_to(x+105,1190);c.move_to(x,980);c.line_to(x+210,980);c.stroke()
        c.save();rr(c,x+7,777,196,406,20);c.clip()
        for j in range(3): c.new_path();c.arc(x+30+j*75,1200,70+14*j%30,0,7);rgba(c,(.25,.62,.35),.55);c.fill()
        c.restore()
    c.rectangle(0,CEI-120,W,120);q=C.LinearGradient(0,CEI-120,0,CEI);q.add_color_stop_rgb(0,.80,.52,.30);q.add_color_stop_rgb(1,.95,.70,.44);c.set_source(q);c.fill()
    for i in range(9): x=(i*160-off)%1440-180;c.rectangle(x,CEI-120,6,120);rgba(c,(.52,.30,.15),.6);c.fill()
    c.rectangle(0,CEI-9,W,9);rgba(c,(.52,.30,.15));c.fill()
    for i in range(2):
        x=(i*1000+840-off)%2000-300;c.rectangle(x-3,CEI,6,330);rgba(c,SC_);c.fill();alone(c,x,985,170,(1,.95,.6),.7);c.new_path();c.arc(x,975,40,0,7);rgba(c,(1,.95,.68));c.fill();c.new_path();c.move_to(x-26,CEI+330);c.line_to(x+26,CEI+330);c.line_to(x+78,CEI+385);c.line_to(x-78,CEI+385);c.close_path();rgba(c,PU);c.fill()
def barrato(c,x,y,r,k,cosa):
    if k<=0: return
    c.save();c.translate(x,y);c.scale(k,k);c.new_path();c.arc(0,0,r,0,7);rgba(c,CA);c.fill()
    if cosa=='colla':
        rr(c,-30,-28,60,88,14);rgba(c,(.98,.76,.2));c.fill();c.new_path();c.move_to(-20,-30);c.line_to(20,-30);c.line_to(8,-70);c.line_to(-8,-70);c.close_path();rgba(c,PU);c.fill();rr(c,-22,0,44,34,6);rgba(c,CA);c.fill()
    else:
        c.new_path();c.move_to(-58,46);c.curve_to(-48,-20,-20,-24,-12,-34);c.line_to(12,-34);c.curve_to(20,-24,48,-20,58,46);c.close_path();rgba(c,(.35,.72,.82));c.fill();rr(c,-15,-62,30,34,10);rgba(c,(.2,.5,.62));c.fill()
    c.new_path();c.arc(0,0,r,0,7);c.set_line_width(15);rgba(c,(.88,.14,.14));c.stroke();c.move_to(-r*.7,-r*.7);c.line_to(r*.7,r*.7);c.stroke();c.restore()
def s0(c,t,g,s):
    t1=t_(0,1);stanza(c,g);geco(c,W/2+40,CEI,.98,g);
    if t<t1: tit(c,'A testa in giù',360,124)
    else:
        tit(c,'Niente colla,',300,96);tit(c,'niente ventose',410,96,PU,ease((t-t1-1.0)/.25));barrato(c,340,1110,100,pop((t-t1-.1)/.35) if t>t1+.1 else 0,'colla');barrato(c,740,1110,100,pop((t-t1-1.1)/.35) if t>t1+1.1 else 0,'ventosa')
# visto da sotto: guardiamo il soffitto dal basso
def dita(c,x,y,an,s,col,k=1,lam=True):
    for q in (-1.15,-.58,0,.58,1.15):
        a=an+q*.95;L=74*s*(1 if abs(q)<1 else .86);ex,ey=x+L*math.cos(a),y+L*math.sin(a);tubo(c,[(x,y,13*s),((x+ex)/2,(y+ey)/2,9*s),(ex,ey,19*s)],col,14)
        if lam:
            c.save();c.translate(ex,ey);c.rotate(a);c.scale(1.15,1);c.new_path();c.arc(0,0,15*s,0,7);c.restore();rgba(c,CA,k);c.fill()
            c.set_line_width(2.6*s);rgba(c,(.55,.62,.62),k)
            for j in range(-2,3): u=j*5.5*s;w=12*s*math.sqrt(1-(j/3.2)**2);c.new_path();c.move_to(ex+u*math.cos(a)-w*math.sin(a),ey+u*math.sin(a)+w*math.cos(a));c.line_to(ex+u*math.cos(a)+w*math.sin(a),ey+u*math.sin(a)-w*math.cos(a));c.stroke()
def pancia(c,x,y,s,g,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=2*math.pi*g/PER
    def lat(u): return 20*math.sin(w+u*.006)
    for sx,sd,ph,fr in ((130,-1,0,1),(130,1,.5,1),(-140,-1,.5,0),(-140,1,0,0)):
        dx,al=passo(g,ph);fx=sx+dx*1.0+(45 if fr else -25);fy=sd*(188-14*al);gx=sx+(10 if fr else 0)+dx*.3;gy=sd*112
        tubo(c,[(sx,sd*30+lat(sx),32),(gx,gy,24),(fx,fy,17)],CO,24);dita(c,fx,fy,sd*(1.0 if fr else 1.75),.86*(1+.12*al),CO,1-.5*al)
    tubo(c,[(-150,lat(-150),46),(-260,lat(-260),32),(-370,1.6*lat(-370),23),(-480,2.2*lat(-480),13),(-560,2.6*lat(-560),4)],CO,70)
    tubo(c,[(-170,lat(-170),46),(-60,lat(-60),68),(60,lat(60),66),(160,lat(160),46),(215,lat(215),44)],CO,60);tubo(c,[(-165,lat(-165),30),(-60,lat(-60),50),(60,lat(60),48),(170,lat(170),32)],PA,50)
    h=lat(230);tubo(c,[(210,h,42),(262,h,64),(325,h,46),(368,h,24)],CO,40);tubo(c,[(225,h,30),(270,h,48),(328,h,32),(360,h,14)],PA,40)
    for d in (-1,1): c.new_path();c.arc(284,h+d*58,17,0,7);rgba(c,(1,.80,.25));c.fill();c.new_path();c.arc(287,h+d*61,7,0,7);rgba(c,(.05,.05,.08));c.fill()
    for i in range(30):
        px=-150+330*RN[i+50][0];py=lat(px)+(RN[i+50][1]-.5)*70;c.new_path();c.arc(px,py,4+4*RN[i+50][2],0,7);rgba(c,AV,.8);c.fill()
    c.restore()
def soffitto(c,g):
    fondo(c,(.97,.80,.52),(.88,.58,.32));a=-.95;v=g*VEL*.92
    c.save();c.translate(W/2,900);c.rotate(a)
    for i in range(-9,10):
        c.rectangle(-1500,i*150,3000,7);rgba(c,(.60,.34,.16),.45);c.fill()
        for j in range(5): x=(j*640+(i%2)*320-v)%3200-1600;c.rectangle(x,i*150,7,150);rgba(c,(.60,.34,.16),.45);c.fill()
    c.restore()
def s1(c,t,g,s):
    soffitto(c,g);pancia(c,W/2+25,890,.86,g,-.95);tit(c,'Come fa il geco',300,104);tit(c,'a non cadere?',430,122,PU);nota(c,'visto da sotto')
def lente(c,x,y,r,k,dis):
    if k<=0: return
    c.save();c.translate(x,y);c.scale(k,k);c.new_path();c.arc(0,0,r,0,7);rgba(c,(.10,.26,.24));c.fill();c.save();c.new_path();c.arc(0,0,r,0,7);c.clip();dis();c.restore();c.new_path();c.arc(0,0,r,0,7);c.set_line_width(14);rgba(c,CA);c.stroke();c.restore()
def s2(c,t,g,s):
    t1=t_(2,1);fondo(c,(.72,.90,.74),(.28,.62,.52))
    if t<t1-.05:
        z=1+.05*ease(t/2);tubo(c,[(W/2-60,2000,120),(W/2-20,1450,92),(W/2-5,1220,76),(W/2,1080,66)],CO,40);dita(c,W/2,1050,-1.57,4.3*z,CO);k=ease((t-.35)/1.4);n=int(500000*max(.1,k))
        tit(c,f'{"quasi " if k>.995 else ""}{n:,}'.replace(',','.'),340,112,PU);tit(c,'peli per zampa',440,68)
        def peli():
            for i in range(110):
                x=-200+(i%22)*19+(i//22%2)*9;y=-150+(i//22)*82;c.set_line_width(5);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,mix(AV,CA,RN[i][0]*.7));c.new_path();c.move_to(x,y+62);c.curve_to(x,y+30,x+6,y+12,x+20+5*math.sin(g*3+x*.02),y);c.stroke()
        kk=pop((t-.9)/.45) if t>.9 else 0
        if kk>0: c.set_line_width(8);rgba(c,CA);c.new_path();c.move_to(W/2+15,735);c.line_to(800,1050);c.stroke();c.new_path();c.arc(W/2,732,30,0,7);c.stroke()
        lente(c,815,1115,170,kk,peli);nota(c,'zampa vista da sotto, schema semplificato')
    else:
        u=t-t1+.05;h=ease(u/.5);a=330
        for x,w,col in ((a,250,(.45,.26,.16)),(800,25,AV)):
            c.save();c.rectangle(x-w/2-10,540+(1-h)*640,w+20,640*h);c.clip();q=C.LinearGradient(x-w/2,0,x+w/2,0);q.add_color_stop_rgb(0,*mix(col,(0,0,0),.35));q.add_color_stop_rgb(.35,*mix(col,WH,.35));q.add_color_stop_rgb(1,*mix(col,(0,0,0),.4));c.set_source(q);c.rectangle(x-w/2,540,w,640);c.fill()
            if w>100:
                c.set_line_width(5);rgba(c,(.2,.1,.05),.45)
                for j in range(9): y=560+j*76-(g*20)%76+40;c.new_path();c.move_to(x-w/2,y);c.curve_to(x-40,y+34,x+40,y+10,x+w/2,y+26);c.stroke()
            c.restore()
        text(c,'capello',a,1250,54,SC_);text(c,'pelo del geco',790,1250,54,SC_);tit(c,'10 volte',320,124,PU);tit(c,'più sottile',440,92);nota(c,'spessori a confronto')
# un pelo (seta): in alto si divide in punte sempre piu sottili, a contatto col soffitto
def albero():
    r=np.random.default_rng(11);S=[]
    def ramo(x,y,x2,n,w,d):
        # x2: ampiezza delle punte servite
        if n==0: S.append((d,(x,y),(x+r.uniform(-3,3),632),w,True));return
        for k in (-1,1):
            u=x2+k*0;nx=x+k*AMP[d]+r.uniform(-5,5);ny=y-ALT[d];S.append((d,(x,y),(nx,ny),w,False));ramo(nx,ny,0,n-1,w*.66,d+1)
    AMP=[205,102,52,26,13,6.5];ALT=[150,95,66,44,30,18]
    ramo(W/2,1050,0,6,24,0);return S
AL=albero()
def muro(c,y,amp=5,top=470,z=1):
    c.new_path();c.move_to(0,top);c.line_to(W,top);c.line_to(W,y)
    for i in range(80,-1,-1): x=W*i/80;c.line_to(x,y+amp*math.sin(x*.021*z+1)+amp*.6*math.sin(x*.053*z))
    c.close_path();q=C.LinearGradient(0,top,0,y);q.add_color_stop_rgb(0,.72,.42,.22);q.add_color_stop_rgb(1,.95,.68,.42);c.set_source(q);c.fill_preserve();c.set_line_width(8);rgba(c,(.52,.28,.13));c.stroke()
def spat(c,x,y,s,col):
    """punta a spatola, vista di lato: gambo sottile e piattello largo"""
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(20*s);rgba(c,col);c.new_path();c.move_to(x-34*s,1195);c.curve_to(x-30*s,y+300*s,x-10*s,y+150*s,x,y+60*s);c.stroke()
    c.new_path();c.move_to(x-12*s,y+80*s);c.curve_to(x-30*s,y+40*s,x-95*s,y+26*s,x-100*s,y+8*s);c.curve_to(x-60*s,y,x+60*s,y,x+100*s,y+8*s);c.curve_to(x+95*s,y+26*s,x+30*s,y+40*s,x+12*s,y+80*s);c.close_path();c.fill()
def s3(c,t,g,s):
    t1=t_(3,1);fondo(c,(.80,.92,.60),(.36,.68,.44))
    if t<t1+.05:
        muro(c,628,2);k=(t-.1)/1.5*6;c.set_line_cap(C.LINE_CAP_ROUND)
        def pun(d,A,B,w):
            q=ease(k-d);return (A[0]+(B[0]-A[0])*q,A[1]+(B[1]-A[1])*q),q
        c.set_line_width(28);rgba(c,mix(AV,(.4,.1,0),.25));c.new_path();c.move_to(W/2-110,1290);c.curve_to(W/2-80,1200,W/2,1130,W/2,1050);c.stroke()
        for d,A,B,w,pt in AL:
            P,q=pun(d,A,B,w)
            if q<=0: continue
            c.set_line_width(max(3,w));rgba(c,mix(mix(AV,(.4,.1,0),.25),(1,.80,.35),d/6));c.new_path();c.move_to(*A);c.line_to(*P);c.stroke()
            if pt and q>.95: c.new_path();c.move_to(P[0]-6,P[1]+2);c.line_to(P[0]+6,P[1]+2);c.set_line_width(5);c.stroke()
        tit(c,'Un solo pelo',310,104);tit(c,'centinaia di punte',415,72,PU,ease((t-1.0)/.3))
        text(c,'soffitto',150,570,42,CA);nota(c,'molto ingrandito, schema semplificato')
    else:
        u=t-t1-.05;d=95*(1-ease((u-.2)/.9));muro(c,690,9)
        for i,x in enumerate((130,400,670,940)):
            yy=690+9*math.sin(x*.021+1)+5.4*math.sin(x*.053)+10+d+3*math.sin(g*3+i);spat(c,x,yy,1.15,mix(AV,(1,.8,.35),.35))
        tit(c,'Vicinissime',320,120,PU);tit(c,'alla superficie',430,76);text(c,'soffitto',150,590,42,CA);targa(c,'punte del pelo',W/2,1240);nota(c,'ancora più ingrandito, schema semplificato')
def palla(c,x,y,r,col):
    q=C.RadialGradient(x-.35*r,y-.4*r,.05*r,x,y,r);q.add_color_stop_rgb(0,*mix(col,WH,.65));q.add_color_stop_rgb(1,*mix(col,(0,0,0),.18));c.new_path();c.arc(x,y,r,0,7);c.set_source(q);c.fill()
def s4(c,t,g,s):
    t1=t_(4,1);fondo(c,(.90,.95,.66),(.45,.74,.50))
    if t<t1-.05:
        k=ease((t-.1)/.9);gap=30+120*(1-k);R=41
        for r in range(3):
            for i in range(-1,14): palla(c,i*88+(r%2)*44+2*math.sin(g*7+i+r),545+r*76+2*math.cos(g*6+i*2),R,(.86,.52,.28))
        y0=545+152+2*R+gap
        for i in range(-1,13):
            a=k*(.75+.25*math.sin(g*8+i*1.9));c.set_line_cap(C.LINE_CAP_ROUND);c.set_dash([3,17]);c.set_line_width(12);rgba(c,PU,a);c.new_path();c.move_to(i*88+44*0,545+152+R-2);c.line_to(i*88+22,y0-R+4);c.stroke();c.set_dash([])
        for r in range(5):
            for i in range(-1,14): palla(c,i*88+22+(r%2)*44+2*math.sin(g*6+i*1.4+r),y0+r*76+2*math.cos(g*7+i),R,(1,.66,.22))
        tit(c,'Le molecole',310,100);tit(c,'si attirano',430,116,PU,ease((t-.8)/.3));rr(c,60,520,250,68,26);rgba(c,SC_,.9);c.fill();text(c,'soffitto',185,568,42,CA);rr(c,W-420,1210,360,68,26);rgba(c,SC_,.9);c.fill();text(c,'punta del pelo',W-240,1258,42,CA);nota(c,'schema semplificato')
    else:
        u=t-t1+.05;m=ease((u-1.5)/.9);muro(c,620,3)
        if m<1:
            c.push_group();spat(c,W/2,634,1.3,mix(AV,(1,.8,.35),.3));c.set_line_width(12);rgba(c,PU);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);b=6*math.sin(g*8);c.new_path();c.move_to(W/2+210,745+b);c.line_to(W/2+210,665+b);c.move_to(W/2+190,687+b);c.line_to(W/2+210,665+b);c.line_to(W/2+230,687+b);c.stroke();text(c,'pochissimo',W/2+235,810,50,PU);c.pop_group_to_source();c.paint_with_alpha(1-m)
        if m>0:
            n=int(560*m);c.set_line_width(5);c.set_line_cap(C.LINE_CAP_ROUND)
            for i in range(n):
                r=i//36;x=(i%36)*31+(r%2)*15;y=642+r*40;c.new_path();c.move_to(x-6,y+32);c.line_to(x,y+4);c.move_to(x-9,y+3);c.line_to(x+9,y+3);rgba(c,mix(PU,AV,(r/16+.12*math.sin(g*6+x*.02))%1));c.stroke()
        if m<.4: tit(c,'Ogni punta tira poco',350,100,SC_)
        else: tit(c,'1.000.000.000',330,124,PU);tit(c,'di punte, circa',440,72)
        nota(c,'schema semplificato')
def dito(c,k,g):
    """dito di profilo contro il soffitto (y=CEI). k: quanto la punta e arrotolata verso il basso, lontano dalla superficie"""
    n=46;L=720;P=[];x,y,a=150.,CEI+78.,0.;ds=L/n
    for i in range(n+1):
        P.append((x,y,a));u=i/n;a+=ds*.0105*k*ease((u-(1-.92*k))/.12) if u>1-.92*k else 0;x+=ds*math.cos(a);y+=ds*math.sin(a)
    return P
def s5(c,t,g,s):
    t1=t_(5,1);fondo(c,(.74,.90,.66),(.30,.62,.48))
    if t<t1-.05:
        k=.72*ease((t-.9)/1.7);muro(c,CEI,2);P=dito(c,k,g);c.set_line_cap(C.LINE_CAP_ROUND)
        for i,(x,y,a) in enumerate(P):
            if i<3: continue
            for j in (0,.5):
                bx=x+j*16*math.cos(a)+34*math.sin(a);by=y+j*16*math.sin(a)-34*math.cos(a);ta=a-1.15
                ex,ey=bx+46*math.cos(ta),by+46*math.sin(ta);c.set_line_width(4.5);rgba(c,AV);c.new_path();c.move_to(bx,by);c.line_to(ex,ey);c.stroke()
        tubo(c,[(-80,CEI+190,80),(40,CEI+120,60),(150,CEI+80,42)],CO,30);tubo(c,[(x,y,40-8*i/len(P)) for i,(x,y,a) in enumerate(P)][::3],CO,90)
        x,y,a=P[-1];c.save();c.translate(x,y);c.rotate(a);c.new_path();c.move_to(18,14);c.line_to(66,30);c.line_to(20,34);c.close_path();rgba(c,(.16,.24,.32));c.fill();c.restore()
        tit(c,'E per staccarsi?',320,108)
        if t>1.3: tit(c,'arrotola le dita',430,76,PU,ease((t-1.3)/.3))
        text(c,'soffitto',900,565,42,CA);nota(c,'dito di profilo, schema semplificato')
    else:
        u=t-t1+.05;k=ease((u-.25)/1.1);an=math.radians(18+34*k);st=an>math.radians(30.6);v=ease((math.degrees(an)-30.6)/20) if st else 0;muro(c,CEI+40,0);dy=90*v
        for i in range(4):
            x=130+i*245;y=CEI+48+dy;L=300;bx,by=x-L*.62*math.cos(an)*.6,y+L*math.sin(an)+60
            # gambo inclinato: l'angolo e quello tra il pelo e il soffitto
            fx,fy=x+185,y;gx,gy=fx-L*math.cos(an),fy+L*math.sin(an);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(20);rgba(c,mix(AV,(.4,.1,0),.15));c.new_path();c.move_to(gx-30,1150);c.curve_to(gx-30,gy+60,gx-20*math.cos(an),gy+20*math.sin(an),gx,gy);c.line_to(fx,fy+8);c.stroke();c.set_line_width(12);c.new_path();c.move_to(fx-26,fy+4);c.line_to(fx+26,fy+4);c.stroke()
        if not st or v<1:
            fx=130+2*245+185;c.set_line_width(9);rgba(c,PU,1-v);c.new_path();c.arc(fx,CEI+50,215,math.pi-an,math.pi);c.stroke()
        c.rectangle(0,1130,W,64);rgba(c,CO);c.fill()
        tit(c,'oltre 30°' if st else f'{round(math.degrees(an))}°',340,150,PU if st else SC_);tit(c,'si staccano' if st else 'attaccati',450,72,PU if st else SC_);text(c,'soffitto',150,565,42,CA);nota(c,'angolo tra pelo e soffitto, schema semplificato')
def s6(c,t,g,s):
    t1=t_(6,1);stanza(c,g);geco(c,W/2+40,CEI,.98,g)
    if t<t1: tit(c,'Un passo, e via',360,112,PU)
    else: tit(c,'A testa in giù',360,124)
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('plop',.12,.16),('plop',f(0,1)+.1,.20),('plop',f(0,1)+1.1,.20),('ding',f(1,0)+.1,.06,880),('ding',T[2]['start']+1.7,.07,1180),('plop',T[2]['start']+.95,.16),('plop',f(2,1),.16)]+[('plop',T[3]['start']+.2+.24*k,.07+.01*k) for k in range(6)]+[('ding',f(3,1)+1.0,.06,740),('ding',T[4]['start']+.9,.06,990),('ding',f(4,1)+1.6,.08,1320),('plop',T[5]['start']+1.3,.18),('plop',f(5,1)+.85,.22),('ding',f(6,1),.06,1180)]+[('plop',T[6]['start']+.3+.475*k,.08) for k in range(5)]
