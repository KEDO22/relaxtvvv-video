from base import *
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): k=min(1,max(0,k)); return tuple(x*(1-k)+y*k for x,y in zip(a,b))
CR,BU,AR,MA,AQ=(1,.96,.84),(1,.80,.28),(.96,.58,.12),(.36,.12,.06),(.35,.78,1)
R1,R2=(.80,.13,.16),(.42,.04,.09)
RN=np.random.default_rng(31).uniform(0,1,(400,5))
def fondo(c,a=R1,b=R2):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def tenda(c,g):
    """fondo a righe larghe, da sala cinematografica"""
    fondo(c)
    for i in range(7):
        x=i*180-90;q=C.LinearGradient(x,0,x+180,0);q.add_color_stop_rgba(0,0,0,0,.16);q.add_color_stop_rgba(.5,1,.4,.35,.13);q.add_color_stop_rgba(1,0,0,0,.16);c.set_source(q);c.rectangle(x,0,180,H);c.fill()
def tit(c,s,y,z,col=CR,a=1):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>940: z*=940/w;font(c,z);w=c.text_extents(s)[4]
    c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.15);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(.22,.01,.03,.85*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def nota(c,s): text(c,s,W/2,1316,32,CR,.8,False)
def alone(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.4,*col,a*.35);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def forma(c,r):
    c.new_path();c.move_to(-.17*r,1.04*r);c.curve_to(-.55*r,.80*r,-.98*r,.28*r,-.90*r,-.25*r);c.curve_to(-.82*r,-.86*r,-.36*r,-1.0*r,0,-.92*r)
    c.curve_to(.36*r,-1.0*r,.82*r,-.86*r,.90*r,-.25*r);c.curve_to(.98*r,.28*r,.55*r,.80*r,.17*r,1.04*r);c.close_path()
def crepe(c,r,k):
    """crepe che si allungano dal centro della buccia"""
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    for a,l,z in ((-1.9,.75,1),(-.5,.7,2),(.7,.62,3),(2.3,.66,4),(3.3,.6,5)):
        P=[(0,-.1*r)]
        for j in range(1,6): q=j/5*l*r*k;b=a+(RN[z*7+j][0]-.5)*.75;P.append((q*math.cos(b),-.1*r+q*math.sin(b)))
        for w,col in ((.10,(.45,.16,.03)),(.05,CR)):
            c.new_path()
            for p in P: c.line_to(*p)
            c.set_line_width(r*w*k);rgba(c,col);c.stroke()
def chicco(c,x,y,r,ro=0,cr=0):
    c.save();c.translate(x,y);c.rotate(ro);forma(c,r)
    g=C.RadialGradient(-.3*r,-.4*r,.05*r,0,0,1.15*r);g.add_color_stop_rgb(0,1,.88,.42);g.add_color_stop_rgb(.55,.98,.68,.16);g.add_color_stop_rgb(1,.80,.40,.06);c.set_source(g);c.fill_preserve();c.set_line_width(r*.045);rgba(c,(.50,.20,.04));c.stroke()
    c.save();forma(c,r*.97);c.clip();c.save();c.translate(0,1.05*r);c.scale(1,.75);c.arc(0,0,.42*r,0,7);c.restore();rgba(c,(1,.93,.72),.85);c.fill();c.restore()
    c.set_line_width(r*.09);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,WH,.75);c.arc(0,0,.68*r,3.5,4.15);c.stroke()
    if cr>0: crepe(c,r,cr)
    c.restore()
LB=[(2.5,.74,.36),(-2.5,.70,.44),(-.35,.80,.38),(1.25,.72,.42),(-1.45,.52,.58),(.45,.56,.50),(2.0,.50,.52),(3.35,.58,.50),(-.75,.34,.46)]
def fiocco(c,x,y,r,ro=0,k=1,fr=0):
    """popcorn: lobi di schiuma chiara, resti di buccia al centro. k: quanto e aperto"""
    c.save();c.translate(x,y);c.rotate(ro)
    for i,(a,d,q) in enumerate(LB):
        kk=ease(k*1.5-.5*RN[i+90][0]);px,py=d*r*kk*math.cos(a),d*r*kk*math.sin(a);R=max(1,q*r*(.35+.65*kk)*(1+fr*math.sin(i*2)))
        g=C.RadialGradient(px-.35*R,py-.4*R,.05*R,px,py,R);g.add_color_stop_rgb(0,1,1,.97);g.add_color_stop_rgb(.62,1,.95,.80);g.add_color_stop_rgb(1,.93,.76,.48)
        c.arc(px,py,R,0,7);c.set_source(g);c.fill()
        for j in range(3):
            b=a+(j-1)*.9;u,v=px+.55*R*math.cos(b),py+.55*R*math.sin(b);c.arc(u,v,.34*R,b+1.9,b+3.9);c.set_line_width(r*.022);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,(.86,.66,.36),.65);c.stroke()
    R=.30*r*(.4+.6*k);g=C.RadialGradient(-.1*r,-.12*r,0,0,0,R*1.15);g.add_color_stop_rgb(0,1,.98,.90);g.add_color_stop_rgb(1,.97,.85,.60);c.arc(0,0,R,0,7);c.set_source(g);c.fill()
    for a,d,q in ((.4,.16,.17),(2.6,.20,.15),(4.6,.12,.13)):
        c.save();c.translate(d*r*math.cos(a),d*r*math.sin(a));c.rotate(a);c.scale(1,.55);c.arc(0,0,q*r,.2,3.5);c.close_path();c.restore();rgba(c,(.82,.42,.08));c.fill()
    c.restore()
def scoppio(c,x,y,r,k,ro=0,cr=1):
    """dal chicco (k=0) al fiocco (k=1): il raggio diventa circa il doppio"""
    if k<=0: chicco(c,x,y,r,ro,cr)
    else:
        if k<.5: c.push_group();chicco(c,x,y,r*(1+.2*k),ro,1);c.pop_group_to_source();c.paint_with_alpha(1-ease((k-.2)/.3))
        fiocco(c,x,y,r*(.55+1.4*pop(k)),ro,ease(k))
def padella(c,y,g,fuoco=1):
    for i in range(9):
        x=190+i*88;h=(62+22*math.sin(g*11+i*1.7)+12*math.sin(g*17+i))*fuoco
        for q,col in ((1,(1,.52,.10)),(.55,(1,.88,.40))):
            c.new_path();c.move_to(x-26*q,y+128);c.curve_to(x-34*q,y+128-h*.5*q,x-6,y+128-h*.7*q,x+4*math.sin(g*9+i),y+128-h*q);c.curve_to(x+8,y+128-h*.6*q,x+34*q,y+128-h*.5*q,x+26*q,y+128);c.close_path();rgba(c,col,.95);c.fill()
    rr(c,130,y+124,820,24,12);rgba(c,(.13,.05,.07));c.fill()
    c.new_path();c.move_to(70,y-70);c.line_to(118,y+22);c.curve_to(126,y+44,140,y+50,160,y+50);c.line_to(W-160,y+50);c.curve_to(W-140,y+50,W-126,y+44,W-118,y+22);c.line_to(W-70,y-70);c.line_to(W-100,y-70);c.line_to(W-146,y+12);c.line_to(146,y+12);c.line_to(100,y-70);c.close_path()
    q=C.LinearGradient(0,y-70,0,y+50);q.add_color_stop_rgb(0,.40,.40,.45);q.add_color_stop_rgb(1,.16,.15,.19);c.set_source(q);c.fill()
def s0(c,t,g,s):
    t1=t_(0,1);k=(t-t1-.12)/.75;cr=ease((t-.5)/(t1-.4));tenda(c,g);alone(c,W/2,900,620,BU,.35)
    padella(c,1160,g)
    for i in range(7):
        x=205+i*112
        if abs(x-W/2)<130: continue
        b=abs(math.sin(g*(8+i%3)+i))*14;chicco(c,x,1132-b,36,.9*math.sin(i*2)+.12*math.sin(g*13+i))
    # chicchi che saltano dietro
    for i in range(5):
        u=(t*.75+i*.2+.1)%1;x=130+i*205+40*(u-.5);y=1120-560*4*u*(1-u)*(.8+.2*RN[i][1]);fiocco(c,x,y,58,g*3+i)
    tr=(6+10*cr)*(k<0);x=W/2+tr*math.sin(g*47);y=925+tr*.7*math.sin(g*61)
    if k>0: alone(c,W/2,900,540,CR,.8*(1-ease(k)))
    scoppio(c,x,y-35*ease(k),178,k,.05*math.sin(g*39)*(k<0)+.25*ease(k),cr)
    tit(c,'Sta per rivoltarsi',340,112,BU)
def secchio(c,x,y,w,h):
    n=7
    for i in range(n):
        a,b=i/n,(i+1)/n;c.new_path();c.move_to(x-w/2+a*w,y);c.line_to(x-w/2+b*w,y);c.line_to(x-w*.37+b*w*.74,y+h);c.line_to(x-w*.37+a*w*.74,y+h);c.close_path();rgba(c,CR if i%2 else (.93,.24,.22));c.fill()
    q=C.LinearGradient(x-w/2,0,x+w/2,0);q.add_color_stop_rgba(0,.2,0,0,.35);q.add_color_stop_rgba(.3,0,0,0,0);q.add_color_stop_rgba(.75,0,0,0,0);q.add_color_stop_rgba(1,.2,0,0,.4);c.move_to(x-w/2,y);c.line_to(x+w/2,y);c.line_to(x+w*.37,y+h);c.line_to(x-w*.37,y+h);c.close_path();c.set_source(q);c.fill()
def goccia(c,x,y,r,a=1):
    c.new_path();c.move_to(x,y-1.5*r);c.curve_to(x+.35*r,y-.8*r,x+r,y-.3*r,x+r,y+.15*r);c.arc(x,y+.15*r,r,0,math.pi);c.curve_to(x-r,y-.3*r,x-.35*r,y-.8*r,x,y-1.5*r);c.close_path()
    q=C.LinearGradient(0,y-r,0,y+r);q.add_color_stop_rgba(0,.70,.94,1,a);q.add_color_stop_rgba(1,.14,.55,.95,a);c.set_source(q);c.fill()
    c.arc(x-.1*r,y+.15*r,.62*r,2.0,3.1);c.set_line_width(r*.16);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,WH,.8*a);c.stroke()
def s1(c,t,g,s):
    t1=t_(1,1);fondo(c,(.98,.76,.30),(.86,.40,.13));alone(c,W/2,860,640,CR,.6)
    for i in range(7):
        u=(t*.62+i/7)%1;d=(i%2*2-1)*(60+50*(i%4));x=W/2+d*(.4+1.5*u);y=960-440*4*u*(1-u)*(.62+.38*RN[i+4][2]);fiocco(c,x,y,66,g*2.4*(i%2*2-1)+i)
    for i in range(9): fiocco(c,W/2-232+i*58,935-34*math.sin(i/8*math.pi)+5*math.sin(g*5+i),76,i*1.3)
    secchio(c,W/2,955,560,345)
    k=pop((t-t1)/.4) if t>t1 else 0
    if k>0: c.save();c.translate(W/2,1135);c.scale(k,k);c.arc(0,0,132,0,7);rgba(c,(.10,.16,.36));c.fill_preserve();c.set_line_width(10);rgba(c,CR);c.stroke();goccia(c,0,16+5*math.sin(g*5),58);c.restore()
    tit(c,'Perché il popcorn',310,100);tit(c,'scoppia?',440,136,BU)
# chicco in sezione: granuli di amido e goccioline d'acqua
def griglia():
    P=[]
    for r in range(-9,10):
        for q in range(-9,10):
            P.append(((q+(r%2)/2)*.155+(RN[(r*19+q)%400][0]-.5)*.05,r*.134+(RN[(r*19+q)%400][1]-.5)*.05))
    return P
GR=griglia()
def sezione(c,x,y,r,g,mor=0,tre=0,luce=0):
    c.save();c.translate(x+tre*math.sin(g*47),y+tre*.7*math.sin(g*59))
    if luce>0: forma(c,r*1.05);c.set_line_width(34);rgba(c,CR,.45*luce);c.stroke()
    forma(c,r);c.set_source_rgb(*mix((.86,.46,.07),(1,.66,.16),luce));c.fill_preserve();c.set_line_width(5);rgba(c,(.45,.17,.03));c.stroke()
    c.save();forma(c,r*.89);c.set_source_rgb(*mix((.93,.76,.44),(1,.88,.60),mor));c.fill_preserve();c.clip()
    for i,(a,b) in enumerate(GR):
        z=.07+.028*mor;px=a*r+(1+5*mor)*math.sin(g*4+i);py=b*r+(1+5*mor)*math.cos(g*3.4+i*1.3)
        q=C.RadialGradient(px-.02*r,py-.025*r,0,px,py,z*r);q.add_color_stop_rgba(0,1,.99,.92,1);q.add_color_stop_rgba(.7,1,.94,.76,1-.3*mor);q.add_color_stop_rgba(1,*mix((.96,.84,.56),(1,.92,.70),mor),1-.9*mor);c.arc(px,py,z*r,0,7);c.set_source(q);c.fill()
    for i,(a,b) in enumerate(GR):
        if i%4==1:
            am=2+9*tre/8;px=(a+.077)*r+am*math.sin(g*(5+tre)+i*2);py=b*r+am*math.cos(g*(6+tre)+i);goccia(c,px,py,.034*r)
    c.restore();c.restore()
def etich(c,s,x,y,px,py,col,a,sot=False):
    if a<=0: return
    c.set_line_cap(C.LINE_CAP_ROUND)
    for w,co in ((13,(.25,.02,.05)),(5,CR)):
        c.new_path();c.set_line_width(w);rgba(c,co,a);c.move_to(x,y+18 if not sot else y-46);c.line_to(px,py);c.stroke();c.arc(px,py,w*.5+6,0,7);c.fill()
    font(c,46);w=c.text_extents(s)[4];rr(c,x-w/2-22,y-46,w+44,64,24);c.set_source_rgba(.25,.02,.05,.92*a);c.fill();text(c,s,x,y,46,col,a)
def s2(c,t,g,s):
    t1=t_(2,1);fondo(c,(.56,.07,.13),(.27,.02,.08));l=ease((t-t1)/.35)*(.7+.3*math.sin(g*7));z=1+.04*ease(t/3)
    alone(c,W/2,890,600,AR,.35);sezione(c,W/2,880,345*z,g,0,0,l)
    if t>t1:
        # l'acqua spinge ma la buccia la ferma
        for i in range(6):
            a=i*math.pi/3+.5;u=(t*1.6+i*.17)%1;d=150+100*u;c.save();c.translate(W/2+d*math.cos(a),870+d*math.sin(a));c.rotate(a);c.set_line_width(13);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(.06,.34,.80,.95*math.sin(math.pi*u));c.move_to(-26,0);c.line_to(18,0);c.move_to(0,-17);c.line_to(18,0);c.line_to(0,17);c.stroke();c.restore()
    if t<t1: tit(c,'Dentro il chicco',340,108)
    else: tit(c,'Acqua in trappola',340,108,AQ)
    etich(c,'acqua',175,620,W/2-118,790,AQ,ease((t-.35)/.3));etich(c,'amido',905,620,W/2+140,775,CR,ease((t-1.1)/.3)*(1-ease((t-t1)/.2)));etich(c,'buccia',890,1180,W/2+238,1040,BU,ease((t-t1-.3)/.3),True);nota(c,'chicco in sezione, schema semplificato')
def quadrante(c,x,y,r,k):
    c.new_path();c.arc(x,y,r,0,7);rgba(c,CR);c.fill_preserve();c.set_line_width(12);rgba(c,(.25,.08,.08));c.stroke()
    for i in range(9):
        a=2.6+i/8*4.2;c.set_line_width(7);rgba(c,mix((.3,.6,.35),(.9,.1,.1),i/8));c.move_to(x+.72*r*math.cos(a),y+.72*r*math.sin(a));c.line_to(x+.88*r*math.cos(a),y+.88*r*math.sin(a));c.stroke()
    a=2.6+k*4.2;c.set_line_width(10);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,(.75,.1,.1));c.move_to(x,y);c.line_to(x+.66*r*math.cos(a),y+.66*r*math.sin(a));c.stroke();c.arc(x,y,13,0,7);rgba(c,(.25,.08,.08));c.fill()
def termo(c,x,y0,y1,k):
    rr(c,x-26,y0,52,y1-y0,26);rgba(c,CR,.95);c.fill();c.arc(x,y1+16,50,0,7);rgba(c,CR,.95);c.fill();c.arc(x,y1+16,36,0,7);rgba(c,(.92,.16,.14));c.fill();h=(y1-y0-30)*k;rr(c,x-14,y1-h,28,h+20,14);rgba(c,(.92,.16,.14));c.fill()
def s3(c,t,g,s):
    t1=t_(3,1);k=min(1,t/(s['end']-s['start']));p=.08+.82*ease(k*1.05);m=ease((t-t1)/1.2);fondo(c,mix((.62,.09,.12),(.88,.26,.10),k),mix((.30,.02,.08),(.58,.10,.05),k))
    padella(c,1140,g);alone(c,W/2,860,430,AR,.25+.35*k);sezione(c,W/2,870,262,g,m,1+6*k)
    termo(c,130,560,960,.12+.76*k);text(c,'calore',130,1078,40,CR);quadrante(c,925,690,105,p+.015*math.sin(g*31));text(c,'pressione',912,850,40,CR)
    if t<t1: tit(c,'La pressione sale',340,108,BU)
    else: tit(c,'L\'amido è morbido',340,108)
    nota(c,'schema semplificato')
def s4(c,t,g,s):
    k=ease((t-.2)/1.1);cr=ease((t-1.0)/1.0);fondo(c,(.96,.42,.12),(.62,.09,.06));alone(c,W/2,900,680,BU,.35+.35*cr)
    for i in range(14):
        a=i*math.pi/7+g*.25;c.new_path();c.move_to(W/2,900);c.line_to(W/2+1300*math.cos(a-.07),900+1300*math.sin(a-.07));c.line_to(W/2+1300*math.cos(a+.07),900+1300*math.sin(a+.07));c.close_path();rgba(c,BU,.13*cr);c.fill()
    tr=5+13*cr;chicco(c,W/2+tr*math.sin(g*47),900+tr*.7*math.sin(g*61),330*(1+.05*cr),.03*math.sin(g*37),cr)
    for i in range(8):
        a=i*.785+.3;u=(t*1.7+RN[i][0])%1
        if cr>.25: c.arc(W/2+(330+130*u)*math.cos(a),890+(330+110*u)*math.sin(a),10+22*u,0,7);rgba(c,WH,.5*(1-u)*cr);c.fill()
    tit(c,f'{round(140+40*k)} °C',385,190,CR);tit(c,'circa',215,54,BU)
# schiuma: bolle di vapore che crescono nell'amido
def bolle():
    r=np.random.default_rng(7);P=[]
    for z in (92,72,54,40,28,19,13):
        for _ in range(1500):
            x,y=r.uniform(-20,W+20),r.uniform(470,1330)
            if all((x-a)**2+(y-b)**2>(z+q+7)**2 for a,b,q in P): P.append((x,y,z))
    return P
BO=bolle()
def s5(c,t,g,s):
    t1=t_(5,1);fr=ease((t-t1)/.9);fondo(c,mix((.80,.20,.10),(.62,.09,.16),fr),(.36,.04,.09))
    c.save();c.rectangle(0,480,W,800);c.clip();c.set_source_rgb(*mix((1,.86,.52),(1,.95,.82),fr));c.paint()
    for i,(x,y,z) in enumerate(BO):
        k=.10+.90*pop((t-.15-.5*RN[i%400][3])/1.5) if t>.15+.5*RN[i%400][3] else .10
        w=(1-fr)*4;q=max(2,z*k+w*.5*math.sin(g*8+i));px,py=x+w*math.sin(g*5+i),y+w*math.cos(g*6+i)
        G=C.RadialGradient(px+.25*q,py+.3*q,.1*q,px,py,q);a=mix((1,.72,.34),(.98,.88,.68),fr);b=mix((.90,.48,.16),(.86,.68,.42),fr);G.add_color_stop_rgb(0,*a);G.add_color_stop_rgb(1,*b);c.arc(px,py,q,0,7);c.set_source(G);c.fill()
        if q>16: c.arc(px,py,q*.70,3.6,4.5);c.set_line_width(q*.10);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,WH,.75);c.stroke()
    c.restore()
    for y in (480,1280): c.rectangle(0,y-6,W,12);rgba(c,BU);c.fill()
    if t<t1: tit(c,'Il vapore gonfia',310,104,BU);tit(c,'l\'amido',420,104)
    else: tit(c,'Schiuma solida',340,116);tit(c,'si raffredda e resta così',430,54,BU,ease((t-t1-.3)/.3))
    nota(c,'molto ingrandito, schema semplificato')
def onde(c,x,y,t,col,a=1,R=330):
    for j in range(4): v=(t*1.3+j/4)%1;c.arc(x,y,150+R*v,0,7);c.set_line_width(12*(1-v)+2);rgba(c,col,.7*(1-v)*a);c.stroke()
def s6(c,t,g,s):
    t1=t_(6,1);tenda(c,g)
    if t<t1-.05:
        alone(c,W/2,890,520,AR,.3);chicco(c,W/2+5*math.sin(g*43),890,250,.04*math.sin(g*31),ease((t-.2)/.7));tit(c,'E il botto?',320,120,BU);a=pop((t-1.0)/.35) if t>1 else 0
        if a>0:
            tit(c,'non è la buccia',430,72,CR,min(1,a));c.save();c.translate(850,640);c.scale(a,a);c.arc(0,0,84,0,7);rgba(c,CR);c.fill();c.set_line_width(24);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,(.86,.12,.14));c.move_to(-34,-34);c.line_to(34,34);c.move_to(34,-34);c.line_to(-34,34);c.stroke();c.restore()
    else:
        u=t-t1+.05;onde(c,W/2,930,u,BU)
        for i in range(26):
            v=(u*1.25+RN[i][0])%1;a=-1.57+(RN[i][1]-.5)*2.1;d=120+360*v;c.arc(W/2+d*math.cos(a),930+d*math.sin(a),18+46*v,0,7);rgba(c,WH,.42*(1-v)*min(1,u*5));c.fill()
        scoppio(c,W/2,950,120,.25+u/.5,.2*math.sin(g*2),1);tit(c,'È il vapore',310,116,CR);tit(c,'che scappa',430,104,AQ)
def s7(c,t,g,s):
    t1=t_(7,1);tenda(c,g);alone(c,W/2,900,600,BU,.4);padella(c,1160,g,.75);tt=s['end']-s['start']
    if t<t1-.05: sezione(c,W/2,860,215,g,1,5*ease(t/1.5));tit(c,'Quello che era dentro',340,90);etich(c,'amido',880,640,W/2+80,800,CR,ease((t-.2)/.3))
    else:
        u=t-t1+.05;y=850-90*math.exp(-3*u)*math.cos(7*u);scoppio(c,W/2,y+30,160,.2+u/.45,.25+.12*math.sin(g*1.6),1);tit(c,'adesso è fuori',340,116,BU);etich(c,'amido',880,560,W/2+185,720,CR,ease((u-.35)/.25));etich(c,'buccia',200,1150,W/2-30,880,BU,ease((u-.6)/.25),True)
SC=[s0,s1,s2,s3,s4,s5,s6,s7]
FX=[('plop',.12,.18),('plop',f(0,1)+.15,.30),('ding',f(1,0)+.1,.05,880),('plop',f(1,1),.18),('ding',f(2,1)+.1,.05,660)]+[('plop',T[3]['start']+.5*k,.06+.01*k) for k in range(7)]+[('ding',T[4]['start']+1.3,.09,1180),('plop',T[4]['start']+1.7,.12)]+[('plop',T[5]['start']+.2+.16*k,.09) for k in range(8)]+[('plop',T[6]['start']+1.05,.16),('plop',f(6,1),.32),('plop',f(7,1),.28),('ding',f(7,1)+.4,.06,1320)]
