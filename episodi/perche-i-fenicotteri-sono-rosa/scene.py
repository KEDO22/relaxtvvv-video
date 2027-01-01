from base import *
# mangrovia: verde bottiglia e lime, rosa corallo; il filo del racconto e un puntino arancione (pigmento) da seguire
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): k=min(1,max(0,k)); return tuple(x*(1-k)+y*k for x,y in zip(a,b))
VB,VB2,VM,LM,RO,RO2,AR,GR,GR2,SC_,PA=(.03,.22,.20),(.09,.40,.33),(.16,.55,.38),(.80,.93,.42),(1,.50,.56),(.93,.30,.42),(1,.58,.14),(.70,.71,.72),(.52,.53,.56),(.02,.12,.12),(1,.93,.80)
R=np.random.default_rng(41).uniform(0,1,(700,6))
def fondo(c,a=VB2,b=VB):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def tit(c,s,y,z,col=WH,a=1):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>940: z*=940/w;font(c,z);w=c.text_extents(s)[4]
    c.new_path();c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.18);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,SC_,.92*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def targa(c,s,x,y,z=42,col=WH,a=1,fo=SC_):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4];rr(c,x-w/2-24,y-z*1.08,w+48,z*1.55,z*.6);rgba(c,fo,.94*a);c.fill();text(c,s,x,y,z,col,a)
def nota(c,s): targa(c,s,W/2,1316,30,WH,.85)
def cer(c,x,y,r,col,a=1): c.new_path();c.arc(x,y,max(.1,r),0,7);rgba(c,col,a);c.fill()
def ell(c,x,y,rx,ry,col,a=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(max(.01,rx),max(.01,ry));c.new_path();c.arc(0,0,1,0,7);c.restore();rgba(c,col,a);c.fill()
def tondo(c): c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
def pig(c,x,y,r,col=AR,a=1):
    g=C.RadialGradient(x,y,0,x,y,r*2.6);g.add_color_stop_rgba(0,*col,.5*a);g.add_color_stop_rgba(1,*col,0);c.new_path();c.arc(x,y,r*2.6,0,7);c.set_source(g);c.fill();cer(c,x,y,r,col,a);cer(c,x-r*.3,y-r*.35,r*.3,WH,.85*a)
def bez(P,u): a,b,d,e=map(np.array,P);return a*(1-u)**3+3*b*u*(1-u)**2+3*d*u*u*(1-u)+e*u**3
def curva(c,P): c.new_path();c.move_to(*P[0]);c.curve_to(*P[1],*P[2],*P[3])
def testa(c,col,be,g,ap=0):
    """testa dritta, rivolta a destra; raggio 100; ap: apertura del becco"""
    c.save();c.rotate(.10*ap);c.new_path();c.move_to(74,22);c.curve_to(130,40,168,62,188,160);c.curve_to(150,140,118,96,60,62);c.close_path();rgba(c,mix(be,(.1,.08,.1),.12));c.fill()
    c.new_path();c.move_to(150,66);c.curve_to(172,90,182,120,188,160);c.curve_to(160,146,140,120,122,92);c.close_path();rgba(c,(.10,.09,.12));c.fill();c.restore()
    c.new_path();c.move_to(66,-58);c.curve_to(150,-48,214,-20,224,60);c.curve_to(228,110,214,150,194,172);c.curve_to(188,110,168,56,70,26);c.close_path();rgba(c,be);c.fill()
    c.new_path();c.move_to(222,38);c.curve_to(230,100,216,150,194,172);c.curve_to(190,120,180,88,160,62);c.close_path();rgba(c,(.10,.09,.12));c.fill()
    ell(c,0,-8,104,84,col);cer(c,34,-26,17,(1,.90,.42));cer(c,37,-26,9,(.08,.05,.08));cer(c,41,-30,3.5,WH)
def mangrovie(c,g,y=900):
    for L,(k,col) in enumerate(((0,(.12,.44,.36)),(7,(.07,.33,.28)))):
        for i in range(9): q=R[i+k*9];cer(c,i*145-40+40*q[0],y-130+70*L-60*q[1],110+40*q[2],col)
        c.rectangle(0,y-120+70*L,W,160);rgba(c,col);c.fill()
def acqua(c,y,g,col=(.10,.50,.46)):
    c.rectangle(0,y,W,H);q=C.LinearGradient(0,y,0,H);q.add_color_stop_rgb(0,*mix(col,LM,.18));q.add_color_stop_rgb(.5,*mix(col,VB,.5));q.add_color_stop_rgb(1,*VB);c.set_source(q);c.fill();tondo(c)
    for i in range(30): q=R[i+120];x=(q[0]*W+g*18*(1+q[3]))%(W+160)-80;Y=y+18+q[1]**1.5*700;c.set_line_width(5);rgba(c,WH,.28);c.move_to(x,Y);c.line_to(x+40+60*q[2],Y);c.stroke()
NK=[(128,-520),(330,-560),(70,-720),(176,-868)]
def fen(c,x,y,z,g,pi=1,za=1,be=1,fl=1,base=GR,rosa=RO,semi=1):
    """fenicottero intero, piedi in (x,y); pi, za, be: quanto sono rosa piume, zampe e becco"""
    P=mix(base,rosa,pi);P2=mix(mix(base,(.3,.3,.35),.18),mix(rosa,RO2,.55),pi);Z=mix(GR2,RO2,za);B=mix((.80,.79,.77),(1,.78,.76),be)
    c.save();c.translate(x,y);c.scale(z*fl,z);tondo(c);b=5*math.sin(g*1.6+x)
    for d,q in ((-26,-10),(30,14)):
        c.set_line_width(17);rgba(c,mix(Z,(.2,.1,.15),.16 if d<0 else 0));c.move_to(d,-400);c.line_to(d+q,-205);c.line_to(d,-8);c.stroke();cer(c,d+q,-205,15,Z);c.set_line_width(13);c.move_to(d-8,-5);c.line_to(d+52,-3);c.stroke()
    c.translate(0,b)
    c.new_path();c.move_to(-90,-540);c.curve_to(-180,-530,-235,-470,-262,-410);c.curve_to(-180,-400,-100,-410,-40,-430);c.close_path();rgba(c,P2);c.fill()
    ell(c,0,-482,172,104,P,1,-.10);curva(c,NK);c.set_line_width(52);rgba(c,P);c.stroke()
    c.new_path();c.move_to(112,-535);c.curve_to(20,-590,-120,-570,-225,-425);c.curve_to(-120,-395,40,-400,112,-535);rgba(c,P2);c.fill()
    c.set_line_width(7);rgba(c,mix(P2,WH,.35),.8)
    for k in range(3): c.move_to(60-k*50,-520+k*16);c.curve_to(0-k*50,-540+k*24,-60-k*42,-500+k*22,-95-k*38,-452+k*8);c.stroke()
    c.save();c.translate(196,-880);c.scale(.52,.52);testa(c,P,B,g);c.restore();c.restore()
def pulcino(c,x,y,z,g,fl=1):
    c.save();c.translate(x,y);c.scale(z*fl,z);tondo(c);b=4*math.sin(g*3)
    for d in (-28,26): c.set_line_width(22);rgba(c,(.42,.40,.43));c.move_to(d,-130);c.line_to(d,-10);c.line_to(d+34,-6);c.stroke()
    c.translate(0,b);ell(c,-4,-195,128,98,GR);ell(c,-36,-205,72,52,mix(GR,WH,.35),1,.2)
    for i in range(12): a=2.2+i*.24;cer(c,-4+122*math.cos(a),-195-92*math.sin(a-2.9),20,mix(GR,WH,.15))
    c.set_line_width(52);rgba(c,GR);c.move_to(84,-235);c.curve_to(140,-270,100,-330,122,-360);c.stroke();cer(c,130,-376,60,mix(GR,WH,.12))
    c.new_path();c.move_to(176,-402);c.line_to(252,-370);c.line_to(176,-352);c.close_path();rgba(c,(.32,.30,.34));c.fill();cer(c,146,-388,10,(.08,.07,.09));cer(c,149,-392,3.5,WH);c.restore()
def s0(c,t,g,s):
    """primo piano sott'acqua: testa capovolta, il collo si riempie di rosa"""
    t1=t_(0,1);fondo(c,(.62,.86,.62),(.30,.66,.52));YA=640
    for i in range(8): cer(c,i*160-20,600,95+30*R[i][1],(.20,.52,.38))
    c.rectangle(0,YA,W,H);q=C.LinearGradient(0,YA,0,1500);q.add_color_stop_rgb(0,.20,.64,.56);q.add_color_stop_rgb(1,.03,.24,.24);c.set_source(q);c.fill()
    for i in range(4): c.new_path();x=120+i*270+40*math.sin(g*.5+i);c.move_to(x,YA);c.line_to(x+70,YA);c.line_to(x-240,H);c.line_to(x-460,H);c.close_path();rgba(c,LM,.09);c.fill()
    k=.08+.92*ease((t-.35)/3.0);P=mix(GR,RO,k);tondo(c)
    # collo dal corpo (fuori campo in alto a destra) giu davanti, testa rivolta verso le zampe
    X,Y=400+6*math.sin(g*2.2),1035+10*math.sin(g*2.2);N=[(1160,640),(720,400),(90,430),(X-70,Y-55)]
    c.set_line_width(118);curva(c,N);rgba(c,mix(P,(.2,.1,.2),.22));c.stroke();c.set_line_width(96);curva(c,N);rgba(c,P);c.stroke()
    bx,by=X+300,Y-118
    for i in range(60):
        q=R[i+200];p=(g*.62+q[2])%1;x0=W+60-60*q[0]-120*q[3];y0=760+500*q[1];e=p**1.5;x=x0*(1-e)+bx*e;y=y0*(1-e)+by*e+16*math.sin(g*3+i)*(1-e)
        if i%3: pig(c,x,y,10+5*q[4],AR if i%2 else LM,min(1,p*6))
        else: ell(c,x,y,24,8,(.50,.80,.30),min(1,p*6),q[5]*6+g);cer(c,x,y,6,AR,min(1,p*6))
    for i in range(7):
        u=(g*.55+i/7)%1;x,y=bez(N,1-u);pig(c,x,y,15,AR,.95*min(1,u*6)*(1-max(0,u-.8)*5))
    c.save();c.translate(X,Y);c.rotate(.30);c.scale(1.42,-1.42);testa(c,P,mix((.84,.82,.80),(1,.80,.78),k),g,.5+.5*math.sin(g*9));c.restore()
    c.set_line_width(10);rgba(c,WH,.75);c.new_path()
    for i in range(55): c.line_to(i*20,YA+wave(i*20,g,7))
    c.stroke()
    if t<t1-.05: tit(c,'Mangia',300,128);tit(c,'a testa in giù',435,112,LM)
    else: tit(c,'E intanto',300,112);tit(c,'si colora',435,136,(1,.66,.70))
    nota(c,'colorazione molto accelerata')
def s1(c,t,g,s):
    t1=t_(1,1);fondo(c,(.98,.86,.52),(.96,.60,.44));cer(c,540,800,330,(1,.95,.72),.75);mangrovie(c,g,960);acqua(c,1000,g)
    kp=t1+.15;kg=t1+1.35
    e=pop((t+.1)/.5);ell(c,270,1262,150,18,SC_,.35);pulcino(c,262,1262,1.02*max(.01,e),g)
    e=pop((t-.25)/.5);ell(c,775,1252,170,18,SC_,.35);fen(c,800,1250,.72*max(.01,e),g,1,1,1,-1)
    # da grigio a rosa: domanda sospesa
    a=ease((t-kp)/.3)
    for i in range(5): u=i/4;v=ease((t-kp-.1*i)/.25);cer(c,330+40*i,790-60*math.sin(u*math.pi),(12+4*i)*v,mix(GR,RO,u))
    targa(c,'la domanda di ieri',W/2,215,44,SC_,1,LM);tit(c,'Perché sono rosa,',330,100,WH,ease((t-t1+.1)/.25));tit(c,'se nascono grigi?',440,104,(1,.70,.74),ease((t-kg)/.25))
def alga(c,i,x,y,r,rot,k,g):
    """tre forme: diatomea, filamento a elica, cellula tonda"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(r,r);tondo(c);D=[]
    if i%3==0:
        c.new_path();c.move_to(-1.5,0);c.curve_to(-.7,-.55,.7,-.55,1.5,0);c.curve_to(.7,.55,-.7,.55,-1.5,0);c.close_path();rgba(c,(.66,.78,.28),.92);c.fill_preserve();c.set_line_width(.07);rgba(c,(.93,1,.70));c.stroke()
        for j in range(-4,5): c.set_line_width(.035);rgba(c,(.30,.45,.15),.7);q=.36*(1-(j/5)**2);c.move_to(j*.25,-q);c.line_to(j*.25,q);c.stroke()
        D=[(-.75,0),(-.25,.08),(.25,-.08),(.75,0)]
    elif i%3==1:
        c.new_path()
        for j in range(60): u=j/59*4-2;c.line_to(u,.34*math.sin(u*6.3))
        c.set_line_width(.24);rgba(c,(.12,.60,.48));c.stroke_preserve();c.set_line_width(.09);rgba(c,(.45,.88,.68));c.stroke();D=[(u,.34*math.sin(u*6.3)) for u in (-1.75,-1.05,-.3,.45,1.2,1.75)]
    else:
        c.new_path();c.arc(0,0,.85,0,7);rgba(c,(.36,.70,.30),.95);c.fill_preserve();c.set_line_width(.09);rgba(c,(.84,1,.60));c.stroke();cer(c,.2,.15,.28,(.18,.44,.20),.8);D=[(-.4,-.35),(.1,-.5),(-.45,.2),(.42,-.1),(-.02,.56)]
    for a,b in D: cer(c,a,b,.13,AR,.55+.45*k)
    c.restore()
    if k>0:
        for a,b in D: X=x+r*(a*math.cos(rot)-b*math.sin(rot));Y=y+r*(a*math.sin(rot)+b*math.cos(rot));pig(c,X,Y,r*.17*k*(1+.14*math.sin(g*7+a*5)),AR,k)
def s2(c,t,g,s):
    """campo del microscopio"""
    t1=t_(2,1);k=ease((t-t1+.05)/.45);fondo(c,(.05,.16,.17),(.02,.09,.10));cx,cy,rr_=540,872,374
    c.save();c.new_path();c.arc(cx,cy,rr_,0,7);c.clip();q=C.RadialGradient(cx,cy,40,cx,cy,rr_);q.add_color_stop_rgb(0,.90,.98,.78);q.add_color_stop_rgb(1,*mix((.55,.80,.58),(.30,.55,.45),k));c.set_source(q);c.paint()
    z=1.0+.30*k+.03*t
    PO=[(-150,-180,0),(150,-215,1),(-255,30,2),(20,-20,0),(245,20,2),(-130,190,1),(150,190,0),(-20,-330,2),(10,330,2),(330,-170,0),(-340,-170,1),(330,210,1)]
    for i,(a,b,w) in enumerate(PO): alga(c,w,cx+z*(a+12*math.sin(g*.9+i)),cy+z*(b+10*math.cos(g*.8+2*i)),z*(66 if w else 78),i*.9+.16*math.sin(g*.7+i),k,g)
    c.restore();c.new_path();c.arc(cx,cy,rr_+14,0,7);c.set_line_width(34);rgba(c,(.14,.17,.19));c.stroke();c.new_path();c.arc(cx,cy,rr_+34,0,7);c.set_line_width(7);rgba(c,LM,.8);c.stroke()
    if t<t1-.05: tit(c,'Tutto parte',300,112);tit(c,'dalle alghe',430,124,LM)
    else: tit(c,'Pigmenti:',300,112);tit(c,'i carotenoidi',430,118,AR,ease((t-t1-.75)/.25))
    nota(c,'al microscopio, schema semplificato')
def artemia(c,x,y,z,g,n,fl=1):
    """gamberetto di acqua salata: nuota sul dorso, zampette in alto; n: pigmento accumulato"""
    c.save();c.translate(x,y);c.scale(z*fl,z);c.rotate(.05*math.sin(g*3));tondo(c);col=mix((.86,.88,.80),(1,.66,.44),n)
    for i in range(11):
        X=118-i*23;a=.5*math.sin(g*11-i*.6);L=72-2.6*i;c.set_line_width(13);rgba(c,mix(col,WH,.3),.9);c.move_to(X,-10);c.curve_to(X-6,-L*.5,X-L*.35+22*a,-L*.8,X-L*.5+34*a,-L);c.stroke()
    c.set_line_width(46);rgba(c,col);c.move_to(130,2);c.curve_to(40,16,-60,16,-120,8);c.stroke();c.set_line_width(24);c.move_to(-120,8);c.curve_to(-190,2,-240,-6,-290,4);c.stroke();c.set_line_width(10)
    for d in (-1,1): c.move_to(-290,4);c.line_to(-334,4+d*20);c.stroke()
    ell(c,150,2,38,31,col);c.set_line_width(10);rgba(c,col)
    for d in (-1,1): c.move_to(158,2+d*18);c.line_to(182,2+d*48);c.stroke();cer(c,185,2+d*52,14,(.10,.07,.09))
    c.set_line_width(6);c.move_to(184,-8);c.curve_to(220,-14,236,-28,246,-44);c.stroke()
    c.set_line_width(10);rgba(c,AR,.25+.75*n);c.move_to(128,6);c.curve_to(40,20,-120,14,-270,4);c.stroke()
    c.restore()
    for i in range(7):
        if n>i/7: u=i/6;pig(c,x+fl*z*(112-250*u),y+z*(12-4*u),z*13,AR,min(1,(n-i/7)*7))
def s3(c,t,g,s):
    t1=t_(3,1);fondo(c,(.16,.58,.52),(.03,.25,.24))
    for i in range(5): x=i*260+40*math.sin(g*.5+i);c.new_path();c.move_to(x,480);c.line_to(x+60,480);c.line_to(x-240,H);c.line_to(x-460,H);c.close_path();rgba(c,LM,.07);c.fill()
    k=ease((t-t1+.1)/.5);n=ease((t-.1)/1.5)
    if k<1:
        # primo piano: un gamberetto che avanza tra le alghe e le mangia
        c.push_group();x=430+70*t;artemia(c,x,930,1.35,g,n)
        for i in range(26):
            q=R[i+300];X=560+620*q[0]+(0 if q[2]>.5 else 0)-150*t;Y=560+700*q[1];mx,my=x+235,900
            d=math.hypot(X-mx,Y-my)
            if X<x+210 and abs(Y-930)<150: continue
            e=ease((260-d)/260);X+=(mx-X)*e*.8;Y+=(my-Y)*e*.8
            if d>70: alga(c,i,X,Y,24,i+g*.5,0,g)
        for i in range(8):
            q=R[i+340];alga(c,i,60+q[0]*960,(540+q[1]*110) if i%2 else (1120+q[1]*110),22,i+g*.4,0,g)
        c.pop_group_to_source();c.paint_with_alpha(1-k)
    if k>0:
        c.push_group();tondo(c);X,Y=300,930+12*math.sin(g*2.4)+300*(1-k)*-1;N=[(1160,640),(700,440),(40,430),(X-58,Y-40)]
        c.set_line_width(96);curva(c,N);rgba(c,mix(RO,(.3,.1,.2),.2));c.stroke();c.set_line_width(78);curva(c,N);rgba(c,RO);c.stroke();bx,by=X+255,Y-95
        for i in range(13):
            q=R[i+380];p=(g*.42+q[2])%1;e=p**1.5;x0,y0=1160-60*q[0],790+470*q[1];x=x0*(1-e)+bx*e;y=y0*(1-e)+by*e;a=min(1,p*6)*(1-max(0,p-.9)*8)
            z=1-.45*e
            if i%2==0: c.save();artemia(c,x,y,.40*z,g+i,1,-1);c.restore()
            else: alga(c,i,x,y,26*z,i+g,0,g)
        for i in range(8): u=(g*.5+i/8)%1;x,y=bez(N,1-u);pig(c,x,y,13,AR,min(1,u*6))
        c.save();c.translate(X,Y);c.rotate(.30);c.scale(1.2,-1.2);testa(c,RO,(1,.80,.78),g,.5+.5*math.sin(g*9));c.restore();c.pop_group_to_source();c.paint_with_alpha(k)
    if t<t1-.05: tit(c,'I gamberetti',300,112);tit(c,'mangiano le alghe',430,104,LM)
    else: tit(c,'Il fenicottero',300,112,(1,.70,.74));tit(c,'mangia tutti e due',430,104)
    nota(c,'ingranditi, non in scala')
def s4(c,t,g,s):
    """radiografia: collo -> fegato -> piume, zampe, becco"""
    t1=t_(4,1);tp,tz,tb=t1+.95,t1+1.5,t1+2.1;fondo(c,(.10,.30,.32),(.03,.15,.17))
    for i in range(1,12): c.set_line_width(2);rgba(c,LM,.10);c.move_to(0,480+i*72);c.line_to(W,480+i*72);c.move_to(i*90,480);c.line_to(i*90,1330);c.stroke()
    x,y,z=500,1272,.80;pi,za,be=ease((t-tp)/.55),ease((t-tz)/.5),ease((t-tb)/.35);fen(c,x,y,z,0,pi,za,be);p=lambda a,b:(x+z*a,y+z*b)
    # fegato
    LX,LY=p(62,-470);pu=1+.05*math.sin(g*6);c.save();c.translate(LX,LY);c.scale(1.05*pu,1.05*pu);c.new_path();c.move_to(-62,8);c.curve_to(-60,-52,30,-60,66,-22);c.curve_to(76,12,30,26,6,44);c.curve_to(-20,58,-58,44,-62,8);c.close_path();rgba(c,(.52,.16,.16));c.fill_preserve();c.set_line_width(7);rgba(c,(1,.84,.72));c.stroke();c.restore()
    for i in range(12):
        u=(g*.55+i/12)%1;P=bez(NK,1-u);X,Y=p(*P);
        if u>.85: v=(u-.85)/.15;X=X*(1-v)+LX*v;Y=Y*(1-v)+LY*v
        pig(c,X,Y,11,AR,min(1,u*8))
    # uscita: pigmenti rosa verso le mete
    DE=[((-200,-430),tp),((-90,-520),tp),((-60,-440),tp),((20,-60),tz),((-26,-150),tz),((30,-250),tz)]
    for j,((a,b),t0) in enumerate(DE):
        for i in range(4):
            u=(t-t0+.35-.16*i)/.75
            if 0<u<1:
                X1,Y1=p(a,b);XM,YM=(LX+X1)/2,LY+20;X,Y=(1-u)**2*LX+2*u*(1-u)*XM+u*u*X1,(1-u)**2*LY+2*u*(1-u)*YM+u*u*Y1;pig(c,X,Y,11,(1,.45,.58),1)
    for i in range(6):
        u=(t-tb+.45-.10*i)/.7
        if 0<u<1: X,Y=p(*bez(NK,u));pig(c,X,Y,12,(1,.45,.58))
    a=ease((t-.5)/.3);c.set_line_width(5);rgba(c,WH,.9*a);c.move_to(LX+66,LY+12);c.line_to(800,LY+70);c.stroke();targa(c,'fegato',855,LY+92,46,WH,a,(.60,.18,.18))
    targa(c,'piume',240,850,46,SC_,ease((t-tp)/.25),(1,.70,.74));targa(c,'zampe',240,1180,46,SC_,ease((t-tz)/.25),(1,.70,.74));targa(c,'becco',870,720,46,SC_,ease((t-tb)/.25),(1,.70,.74))
    if t<t1-.05: tit(c,'Il fegato',300,116);tit(c,'trasforma i pigmenti',430,100,AR)
    else: tit(c,'E il colore',300,112);tit(c,'si deposita',430,122,(1,.66,.70))
    nota(c,'schema semplificato')
def s5(c,t,g,s):
    """sei sagome: prendono colore, poi lo perdono"""
    t1=t_(5,1);ta=1.75;sb=ease((t-t1-.25)/1.5);fondo(c,mix((.99,.80,.50),(.76,.80,.76),sb),mix((.94,.50,.42),(.52,.62,.60),sb));cer(c,540,640,170,(1,.95,.75),.8*(1-.5*sb))
    c.rectangle(0,1010,W,1000);rgba(c,mix((.12,.46,.44),(.30,.44,.45),sb));c.fill()
    tondo(c)
    for i in range(26): q=R[i+420];c.set_line_width(5);rgba(c,WH,.3);X=(q[0]*W+g*16)%W;Y=1030+q[1]*800;c.move_to(X,Y);c.line_to(X+60,Y);c.stroke()
    CO=[(1,.56,.60),(1,.42,.42),(1,.66,.70),(1,.52,.64),(1,.62,.58),(1,.72,.74)];ZZ=[.52,.50,.47,.44,.44,.40]
    for o,i in enumerate((3,4,5,0,1,2)):
        r=i//3;X=((160,500,835),(330,655,930))[r][i%3];Y=1262 if r==0 else 1040;v=pop((t-.15-.17*i)/.35)
        if t<.15+.17*i: continue
        k=(.10+.90*ease((t-ta+.1)/1.0))*(1-.86*sb);b=mix(GR,(.93,.91,.90),.75*sb);ell(c,X,Y,90,10,SC_,.3);fen(c,X,Y,ZZ[i]*v,g+i,k,k,k,1,b,CO[i])
    if t<ta: tit(c,'6 specie',310,136);tit(c,'stesso trucco',435,100,LM)
    elif t<t1-.05: tit(c,'Ci vogliono',300,108);tit(c,'anni',435,140,LM)
    else: tit(c,'Senza quel cibo',300,108);tit(c,'il rosa sbiadisce',430,106,(1,.82,.84),ease((t-t1-.8)/.25))
    nota(c,'sagome semplificate')
def conchiglia(c,x,y,z,g):
    """grande chiocciola marina vista dall'apertura"""
    c.save();c.translate(x,y);c.scale(z,z);c.rotate(-.18);tondo(c);c.new_path();c.move_to(0,-330);c.curve_to(60,-290,95,-230,120,-180);c.curve_to(215,-150,270,-60,262,30);c.curve_to(250,160,120,260,20,330);c.curve_to(-20,250,-60,220,-120,160);c.curve_to(-220,80,-225,-60,-130,-165);c.curve_to(-95,-230,-55,-290,0,-330);c.close_path();q=C.LinearGradient(-220,-200,260,200);q.add_color_stop_rgb(0,1,.90,.74);q.add_color_stop_rgb(.6,.97,.68,.48);q.add_color_stop_rgb(1,.80,.42,.34);c.set_source(q);c.fill_preserve();c.set_line_width(9);rgba(c,(.48,.22,.22));c.stroke()
    for a,b,w in ((-238,62,42),(-190,104,60),(-132,150,78)): c.set_line_width(9);rgba(c,(.62,.30,.26));c.move_to(-b,a+28);c.curve_to(-b*.4,a+w*.9,b*.4,a+w*.7,b,a);c.stroke()
    for i in range(5): c.set_line_width(13);rgba(c,(.72,.36,.28),.55);a=-70+i*52;c.move_to(-178+i*16,a);c.curve_to(-140+i*12,a+22,-112+i*12,a+26,-84+i*14,a+22);c.stroke()
    c.new_path();c.move_to(92,-96);c.curve_to(190,-80,225,0,205,70);c.curve_to(180,160,90,220,26,286);c.curve_to(20,190,-30,120,-10,40);c.curve_to(0,-30,40,-80,92,-96);c.close_path();q=C.LinearGradient(0,-90,200,200);q.add_color_stop_rgb(0,.55,.20,.26);q.add_color_stop_rgb(1,1,.62,.56);c.set_source(q);c.fill_preserve();c.set_line_width(13);rgba(c,(1,.88,.78));c.stroke();c.restore()
def s6(c,t,g,s):
    """davanzale in citta, di sera: dalla conchiglia escono onde"""
    t1=t_(6,1);fondo(c,(.16,.12,.34),(.58,.30,.46));cer(c,860,590,56,(1,.94,.76))
    for L in range(2):
        for i in range(9):
            q=R[i+500+20*L];w=150;h=260+230*q[0]-90*L;X=i*135-50+60*L;c.rectangle(X,1120-h,w-12,h+40);rgba(c,((.22,.17,.42),(.13,.10,.29))[L]);c.fill()
            for a in range(3):
                for b in range(int(h/52)):
                    if R[(i*31+a*7+b*3+L*99)%700][3]>.52: c.rectangle(X+22+a*40,1140-h+b*50,20,26);rgba(c,(1,.84,.46),.85);c.fill()
    c.rectangle(0,1120,W,70);rgba(c,(.92,.80,.66));c.fill();c.rectangle(0,1190,W,800);rgba(c,(.20,.12,.26));c.fill()
    # onde: musica di mare stilizzata
    k=ease((t-1.25)/.5)
    for j in range(5):
        p=(g*.45+j/5)%1;X=560+430*p;h=150+120*p;c.new_path();tondo(c)
        for i in range(25): u=i/24*2-1;c.line_to(X+26*math.sin(u*7+g*4)-60*u*u,850+u*h)
        c.set_line_width(20*(1-p)+6);rgba(c,mix((.35,.90,.95),WH,.3*(j%2)),k*min(1,p*5)*(1-p)**.7);c.stroke()
    conchiglia(c,390,870+6*math.sin(g*2),.80*pop((t+.15)/.5),g)
    tit(c,'Perché in una conchiglia',300,90);tit(c,'si sente il mare?',430,108,(.50,.93,.96),ease((t-.95)/.25))
    targa(c,'anche in città',800,1100,42,SC_,ease((t-2.0)/.3)*(1-ease((t-t1+.1)/.25)),(1,.84,.46))
    q=ease((t-t1)/.3)
    if q>0: rr(c,60,1180,960,150,40);rgba(c,SC_,.96*q);c.fill();text(c,'Scrivi la tua ipotesi',W/2,1240,52,(.50,.93,.96),q);text(c,'Iscriviti: domani la risposta',W/2,1304,46,WH,ease((t-t1-1.3)/.3))
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('plop',.15+.33*k,.11) for k in range(10)]+[('ding',f(0,1)+1.2,.06,1100),('plop',T[1]['start']+.05,.2),('plop',T[1]['start']+.3,.2),('ding',f(1,1)+1.35,.06,880)]+[('ding',f(2,1)+.1*k,.04,780+110*k) for k in range(5)]+[('plop',T[3]['start']+.2+.28*k,.10) for k in range(5)]+[('plop',f(3,1)+.3*k,.12) for k in range(6)]+[('ding',T[4]['start']+.5,.05,660),('ding',f(4,1)+.95,.07,880),('ding',f(4,1)+1.5,.07,1108),('ding',f(4,1)+2.1,.07,1320)]+[('plop',T[5]['start']+.15+.17*k,.13) for k in range(6)]+[('ding',f(5,1)+.3,.05,520),('ding',f(5,1)+.9,.05,440),('plop',T[6]['start']+.05,.2),('ding',f(6,1),.07,880),('ding',f(6,1)+1.3,.08,1320)]
