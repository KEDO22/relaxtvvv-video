from base import *
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): k=min(1,max(0,k)); return tuple(x*(1-k)+y*k for x,y in zip(a,b))
# giallo formaggio, rosso stalla, menta
GI,GC,GS,MA=(1,.83,.40),(1,.92,.62),(.88,.62,.20),(.30,.15,.06)
FI,FS,CA,ME,RO=(.80,.68,.26),(.50,.40,.12),(1,.98,.91),(.60,.88,.78),(.78,.22,.15)
VI,AZ=(.48,.24,.66),(.12,.50,.80)
R=np.random.default_rng(33).uniform(0,1,(500,6))
def fondo(c,a,b):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def tit(c,s,y,z,col=MA,a=1,bo=CA):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>940: z*=940/w;font(c,z);w=c.text_extents(s)[4]
    c.new_path();c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.18);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,bo,.95*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def targa(c,s,x,y,z=42,col=CA,a=1,fo=MA):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4];rr(c,x-w/2-22,y-z*1.08,w+44,z*1.55,z*.6);rgba(c,fo,.92*a);c.fill();text(c,s,x,y,z,col,a)
def nota(c,s): targa(c,s,W/2,1314,30,CA,.85)
def pasta(c,seme=0):
    """grana della pasta del formaggio"""
    fondo(c,(1,.88,.50),(.97,.74,.30))
    for i in range(150): x,y=R[(i+seme)%500][0]*W,R[(i+seme)%500][1]*H;c.new_path();c.arc(x,y,2+5*R[i][2],0,7);rgba(c,CA if i%2 else GS,.28);c.fill()
def buco(c,x,y,r,rid=1):
    if r<1: return
    q=C.LinearGradient(x-.5*r,y-r,x+.4*r,y+r);q.add_color_stop_rgb(0,.62,.38,.08);q.add_color_stop_rgb(.45,.82,.56,.17);q.add_color_stop_rgb(1,.98,.80,.38)
    c.new_path();c.arc(x,y,r,0,7);c.set_source(q);c.fill()
    c.save();c.new_path();c.arc(x,y,r,0,7);c.clip();c.new_path();c.arc(x+.10*r,y+.13*r,r*.97,0,7);c.arc_negative(x,y,r*1.2,7,0);c.set_fill_rule(C.FILL_RULE_EVEN_ODD);rgba(c,(.42,.22,.03),.45);c.fill();c.set_fill_rule(C.FILL_RULE_WINDING);c.restore()
    c.set_line_width(max(2,r*.045)*rid);c.new_path();c.arc(x,y,r,.15,1.75);rgba(c,(1,.95,.72),.95);c.stroke()
def briciola(c,x,y,s,an=0,a=1):
    """frammento di stelo di fieno, lungo circa 2*s"""
    c.save();c.translate(x,y);c.rotate(an);c.new_path();c.move_to(-s,-.26*s);c.line_to(.8*s,-.34*s);c.line_to(s,-.08*s);c.line_to(.86*s,.10*s);c.line_to(1.02*s,.30*s);c.line_to(-.88*s,.30*s);c.line_to(-1.05*s,.06*s);c.close_path()
    q=C.LinearGradient(0,-.34*s,0,.3*s);q.add_color_stop_rgba(0,.90,.80,.38,a);q.add_color_stop_rgba(1,.62,.52,.16,a);c.set_source(q);c.fill_preserve();c.set_line_width(s*.05);rgba(c,FS,a);c.stroke()
    c.set_line_width(s*.045)
    for q in (-.14,.02,.17): c.move_to(-.9*s,q*s);c.line_to(.84*s,q*s*.9)
    rgba(c,FS,.75*a);c.stroke();c.restore()
def filo(c,x,y,L,an,sp=7,col=FI):
    c.save();c.translate(x,y);c.rotate(an);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(sp);rgba(c,col);c.move_to(0,0);c.curve_to(L*.3,-L*.08,L*.7,L*.06,L,0);c.stroke();c.restore()
def mucca(c,x,y,s,g):
    c.save();c.translate(x,y);c.scale(s,s);m=math.sin(g*9);BI,MR=(1,.97,.93),(.55,.29,.14)
    c.new_path();c.move_to(-120,30);c.curve_to(-150,200,-170,400,-190,600);c.line_to(190,600);c.curve_to(170,400,150,200,120,30);c.close_path();rgba(c,MR);c.fill()
    for d in (-1,1):
        c.save();c.scale(d,1);c.new_path();c.move_to(78,-150);c.curve_to(120,-170,140,-205,128,-250);c.curve_to(100,-215,75,-200,48,-180);c.close_path();rgba(c,(.96,.90,.75));c.fill()
        c.save();c.translate(110,-105);c.rotate(.16+.08*math.sin(g*5+d));c.new_path();c.move_to(0,-26);c.curve_to(60,-60,120,-40,142,0);c.curve_to(110,34,50,38,0,26);c.close_path();rgba(c,MR);c.fill();c.new_path();c.move_to(22,-12);c.curve_to(60,-32,95,-22,112,0);c.curve_to(90,16,50,20,22,12);c.close_path();rgba(c,(.96,.68,.62));c.fill();c.restore();c.restore()
    c.new_path();c.move_to(-118,-120);c.curve_to(-100,-200,100,-200,118,-120);c.curve_to(126,-20,92,60,88,120);c.line_to(-88,120);c.curve_to(-92,60,-126,-20,-118,-120);c.close_path();rgba(c,MR);c.fill_preserve();c.save();c.clip();c.new_path();c.move_to(-26,-220);c.curve_to(-30,-80,-60,20,-90,140);c.line_to(90,140);c.curve_to(60,20,30,-80,26,-220);c.close_path();rgba(c,BI);c.fill();c.restore()
    for d in (-1,1):
        c.new_path();c.arc(d*66,-62,19,0,7);rgba(c,(.10,.05,.03));c.fill();c.new_path();c.arc(d*66+6,-69,6,0,7);rgba(c,WH);c.fill()
        if g%2.3<.12: c.new_path();c.arc(d*66,-62,22,0,7);rgba(c,MR);c.fill()
    # fieno in bocca, si muove masticando
    for q in range(5): filo(c,20+q*7,128+4*m,150+20*R[q][0],-.35+q*.17+.06*m,8,mix(FI,CA,.15*q))
    c.save();c.translate(5*m,3*m);c.new_path();c.move_to(-104,95);c.curve_to(-110,30,110,30,104,95);c.curve_to(104,165,60,178,0,178);c.curve_to(-60,178,-104,165,-104,95);c.close_path();rgba(c,(.97,.72,.66));c.fill()
    for d in (-1,1): c.save();c.translate(d*44,88);c.rotate(d*.4);c.scale(1,.68);c.new_path();c.arc(0,0,15,0,7);c.restore();rgba(c,(.66,.34,.32));c.fill()
    c.set_line_width(7);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,(.66,.34,.32));c.move_to(-52,136);c.curve_to(-20,150+5*m,20,150+5*m,52,136);c.stroke();c.restore();c.restore()
PIC=[(130,560,58),(960,600,72),(150,1240,80),(985,1190,60),(70,900,40)]
def s0(c,t,g,s):
    t1=t_(0,1);pasta(c);k=ease((t+.12)/1.7);r=26+314*k
    for i,(x,y,q) in enumerate(PIC): buco(c,x,y,q*ease((t-.5-.22*i)/.9))
    x,y=W/2,880;an=-.45;r*=1+.012*math.sin(g*7);buco(c,x,y,r)
    if t>t1-.1:
        k2=ease((t-t1+.1)/.55);c.save();c.new_path();c.arc(x,y,r-4,0,7);c.clip();mucca(c,x-10,y+40+640*(1-k2)+5*math.sin(g*4),1.05,g);c.restore();c.set_line_width(14);c.new_path();c.arc(x,y,r,.15,1.75);rgba(c,(1,.95,.72));c.stroke()
    # la briciola resta sul bordo della bolla che cresce
    b=2.45;briciola(c,x+(r-6)*math.cos(b)*k,y+(r-6)*math.sin(b)*k,64-8*k,an)
    if t<t1: tit(c,'Un buco',310,130);tit(c,'nato dal fieno',430,104,RO)
    else: tit(c,'Sì, proprio',310,112);tit(c,'quel fieno',430,124,RO)
def tovaglia(c):
    fondo(c,(.72,.93,.86),(.42,.76,.68));c.rectangle(0,1130,W,900);rgba(c,(.93,.98,.95));c.fill()
    for i in range(12): c.rectangle(i*90,1130,45,900);rgba(c,RO,.13);c.fill()
    for i in range(10): c.rectangle(0,1130+i*90,W,45);rgba(c,RO,.13);c.fill()
FB=[(250,985,56),(385,870,62),(505,1010,46),(560,850,70),(690,940,58),(780,800,64),(835,1000,52),(420,1030,30),(660,1045,34),(880,890,34),(690,790,30)]
def spicchio(c,t0,g,dt=.13):
    c.new_path();c.move_to(130,900);c.line_to(880,640);c.line_to(960,740);c.line_to(960,770);c.close_path();rgba(c,(1,.93,.66));c.fill()
    c.new_path();c.move_to(130,900);c.line_to(960,740);c.line_to(960,1090);c.line_to(130,1090);c.close_path();q=C.LinearGradient(0,740,0,1090);q.add_color_stop_rgb(0,1,.86,.46);q.add_color_stop_rgb(1,.97,.74,.30);c.set_source(q);c.fill_preserve();c.save();c.clip()
    for i,(x,y,r) in enumerate(FB): buco(c,x,y,r*pop((t0-i*dt)/.35) if t0>i*dt else 0)
    c.restore();c.new_path();c.move_to(880,640);c.line_to(960,740);c.line_to(960,1090);c.line_to(990,1070);c.line_to(990,725);c.line_to(905,628);c.close_path();rgba(c,(.72,.46,.16));c.fill()
def s1(c,t,g,s):
    t1=t_(1,1);tovaglia(c);c.save();c.translate(560,1165);c.scale(1,.12);c.new_path();c.arc(0,0,500,0,7);c.restore();rgba(c,(.1,.25,.2),.22);c.fill()
    rr(c,70,1088,940,60,24);rgba(c,(.64,.40,.20));c.fill();rr(c,70,1088,940,18,9);rgba(c,(.80,.55,.30));c.fill();spicchio(c,t-.15,g)
    tit(c,'Come si formano',300,96);tit(c,'i buchi?',435,140,RO);
    if t>t1: targa(c,'formaggio svizzero, tipo Emmental',W/2,1262,42,CA,ease((t-t1)/.25))
def stalla(c,g):
    fondo(c,(.62,.17,.11),(.40,.09,.06))
    for i in range(10): c.rectangle(i*120,0,7,1240);rgba(c,(.25,.05,.03),.6);c.fill()
    rr(c,90,480,250,250,16);rgba(c,(1,.93,.66));c.fill();c.set_line_width(20);rgba(c,CA);rr(c,90,480,250,250,16);c.stroke();c.set_line_width(12);c.move_to(215,480);c.line_to(215,730);c.move_to(90,605);c.line_to(340,605);c.stroke()
    c.new_path();c.move_to(100,490);c.line_to(330,490);c.line_to(1150,1240);c.line_to(480,1240);c.close_path();rgba(c,(1,.92,.62),.17);c.fill()
    c.rectangle(0,1235,W,900);rgba(c,(.34,.20,.10));c.fill()
    for i in range(70): filo(c,R[i][0]*W-40,1245+R[i][1]*80,50+60*R[i][2],R[i][3]*3,5,mix(FI,FS,R[i][4]))
def balla(c,x,y,w,h):
    rr(c,x,y,w,h,26);rgba(c,(.78,.63,.22));c.fill_preserve();c.save();c.clip()
    for i in range(190): filo(c,x-30+R[i][0]*w,y+R[i][1]*h,60+70*R[i][2],-.35+.7*R[i][3],5,mix((.95,.84,.42),FS,R[i][4]))
    c.restore()
    for q in (.27,.73): c.rectangle(x+w*q,y-3,12,h+6);rgba(c,RO);c.fill()
def secchio(c,x,y,w,h,g,ret=True):
    """secchio aperto: davanti metallo, dentro latte"""
    c.save();c.translate(x,y);c.scale(1,.24);c.new_path();c.arc(0,0,w/2,0,7);c.restore();rgba(c,(.42,.50,.56));c.fill()
    c.save();c.translate(x,y+16);c.scale(1,.21);c.new_path();c.arc(0,0,w/2-16,0,7);c.restore();rgba(c,(1,.99,.95));c.fill()
    c.new_path();c.move_to(x-w/2,y);c.save();c.translate(x,y);c.scale(1,.24);c.arc_negative(0,0,w/2,math.pi,0);c.restore();c.line_to(x+w*.38,y+h);c.curve_to(x+w*.2,y+h+22,x-w*.2,y+h+22,x-w*.38,y+h);c.close_path();q=C.LinearGradient(x-w/2,0,x+w/2,0);q.add_color_stop_rgb(0,.55,.64,.70);q.add_color_stop_rgb(.3,.93,.96,.98);q.add_color_stop_rgb(1,.48,.57,.64);c.set_source(q);c.fill()
def sezfieno(c,x,y,L,g,h=250,gonf=0):
    """briciola tagliata a meta: canalini pieni d'aria"""
    rr(c,x-L,y-h/2,2*L,h,24);q=C.LinearGradient(0,y-h/2,0,y+h/2);q.add_color_stop_rgb(0,.88,.78,.36);q.add_color_stop_rgb(1,.66,.55,.18);c.set_source(q);c.fill_preserve();c.set_line_width(8);rgba(c,FS);c.stroke()
    for i in (-1,0,1):
        yy=y+i*h*.29;rr(c,x-L-6,yy-h*.095,2*L+12,h*.19,h*.095);rgba(c,(.80,.95,1));c.fill_preserve();c.set_line_width(5);rgba(c,FS,.8);c.stroke()
        c.set_line_width(5);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,WH);c.move_to(x-L*.85,yy-h*.035);c.line_to(x+L*.3,yy-h*.035);c.stroke()
def s2(c,t,g,s):
    t1=t_(2,1);z=ease((t-t1+.15)/.55)
    if z<1:
        stalla(c,g);balla(c,40,960,440,290);secchio(c,790,1000,340,240,g)
        for i in range(46):
            u=(g*.16*(.7+.6*R[i][0])+R[i][1])%1;x=250+u*640+40*math.sin(g*1.1+i);y=930-250*math.sin(math.pi*min(1,u*1.35))*(.4+.8*R[i][2])+100*u
            if u>.88: continue
            briciola(c,x,y,5+7*R[i][3],g*.8+i,.95)
        for i in range(8):
            u=(t*.75+i/8)%1;x=690+200*R[i+60][0];briciola(c,x+12*math.sin(g*3+i),760+245*u,13,g+i,1 if u<.93 else (1-u)/.07)
        tit(c,'Polvere di fieno',310,104,CA,1,(.30,.05,.03));tit(c,'nel latte',430,116,GI,ease((t-1.0)/.3),(.30,.05,.03))
    if z>0:
        r=70+1500*z if z<1 else 2000;c.save();c.new_path();c.arc(790,1000,r,0,7);c.clip();fondo(c,(.99,.98,.94),(.90,.92,.95))
        for i in range(60): x=R[i][0]*W+18*math.sin(g*.8+i);y=500+R[i][1]*820+14*math.cos(g*.7+i*2);c.new_path();c.arc(x,y,12+22*R[i][2],0,7);rgba(c,(1,.90,.62),.75);c.fill_preserve();c.set_line_width(3);rgba(c,(.90,.74,.40),.5);c.stroke()
        c.save();c.translate(W/2,860);c.rotate(-.16+.03*math.sin(g*1.4));c.scale(.9+.1*z,.9+.1*z);sezfieno(c,0,0,390,g,330);c.restore()
        c.restore()
        if z>.8:
            a=(z-.8)*5;tit(c,'Dentro la briciola',310,100,MA,a);tit(c,'un filo d\'aria',430,116,AZ,ease((t-t1-.9)/.3))
            b=ease((t-t1-.9)/.3);c.set_line_width(7);rgba(c,AZ,b);c.move_to(300,1130);c.line_to(350,905);c.stroke();targa(c,'aria',300,1175,46,CA,b,AZ);targa(c,'fieno',800,1140,46,CA,a);nota(c,'molto ingrandito, schema semplificato')
BA=[(130,600),(330,560),(545,548),(820,548),(990,740),(62,740),(960,900),(70,1100),(330,1190),(560,1215),(800,1190),(960,1080)]
def batterio(c,x,y,an,g,s=1):
    c.save();c.translate(x,y);c.rotate(an);c.scale(s,s);rr(c,-58,-25,116,50,25);q=C.LinearGradient(0,-25,0,25);q.add_color_stop_rgb(0,.68,.44,.86);q.add_color_stop_rgb(1,*VI);c.set_source(q);c.fill_preserve();c.set_line_width(5);rgba(c,(.30,.12,.44));c.stroke();c.set_line_width(6);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,WH,.6);c.move_to(-34,-10);c.line_to(16,-10);c.stroke();c.restore()
def s3(c,t,g,s):
    t1=t_(3,1);T2=s['end']-s['start'];pasta(c,200);cx,cy=W/2+10,890;k=ease((t-t1-.3)/(T2-t1-.5));rb=30+138*k
    # bolla che nasce alla bocca del canalino
    c.save();c.translate(270,cy);sezfieno(c,0,0,150,g,200);c.restore()
    bx=420+rb*.92;c.new_path();c.arc(bx,cy,rb,0,7);q=C.RadialGradient(bx-rb*.3,cy-rb*.35,rb*.1,bx,cy,rb);q.add_color_stop_rgb(0,1,1,1);q.add_color_stop_rgb(1,.66,.88,.98);c.set_source(q);c.fill_preserve();c.set_line_width(8);rgba(c,(.30,.62,.82));c.stroke()
    for i,(x,y) in enumerate(BA):
        an=R[i][3]*3+.15*math.sin(g*2+i);batterio(c,x,y,an,g,.95)
        for j in range(4):
            u=(g*.42+j/4+R[i][4])%1;e=ease(u);dx,dy=bx-x,cy-y;d=math.hypot(dx,dy);m=max(.05,(d-rb)/d);px=x+dx*m*e+16*math.sin(u*9+i+j);py=y+dy*m*e+16*math.cos(u*8+i);a=min(1,u*6)*min(1,(1-u)*7)*min(1,t*2)
            c.new_path();c.arc(px,py,11,0,7);rgba(c,AZ,a);c.fill();c.new_path();c.arc(px-3,py-4,3.5,0,7);rgba(c,WH,a);c.fill()
    if t<t1-.05: tit(c,'Certi batteri',310,112,VI);tit(c,'producono gas',430,100,MA,ease((t-1.1)/.3))
    else: tit(c,'Il gas entra',310,112,AZ);tit(c,'e gonfia l\'aria',430,100,MA,ease((t-t1-1.3)/.3))
    targa(c,'batteri',330,665,38,CA,1,VI);targa(c,'gas: anidride carbonica',690,665,38,CA,ease((t-1.1)/.3),AZ);targa(c,'fieno',270,1050,38);nota(c,'molto ingrandito, schema semplificato')
OC=[(-300,-20,62,24),(-150,45,74,34),(-20,-38,80,20),(130,38,70,40),(265,-24,76,28),(-218,-82,30,55),(52,100,24,60),(-52,95,26,48),(345,62,38,52),(178,-92,28,66),(-370,64,34,44)]
def s4(c,t,g,s):
    t1=t_(4,1);T2=s['end']-s['start'];fondo(c,(.02,.05,.13),(.04,.14,.27));d=1+129*ease(t/(T2-.5));K=lambda o:ease((d-o)/58);b=ease((d-20)/90)
    for i in range(9): c.set_line_width(2);rgba(c,(.3,.7,1),.12);c.move_to(0,500+i*100);c.line_to(W,500+i*100);c.move_to(60+i*120,480);c.line_to(60+i*120,1290);c.stroke()
    # forma intera, vista in sezione come ai raggi X
    cx,cy=W/2,870;hh=150+14*b;c.new_path();c.move_to(cx-455,cy-110);c.curve_to(cx-455,cy-150,cx-420,cy-150,cx-390,cy-150);c.curve_to(cx-200,cy-hh-22*b,cx+200,cy-hh-22*b,cx+390,cy-150);c.curve_to(cx+420,cy-150,cx+455,cy-150,cx+455,cy-110);c.line_to(cx+455,cy+110);c.curve_to(cx+455,cy+150,cx+420,cy+150,cx+390,cy+150);c.line_to(cx-390,cy+150);c.curve_to(cx-420,cy+150,cx-455,cy+150,cx-455,cy+110);c.close_path()
    q=C.LinearGradient(0,cy-170,0,cy+150);q.add_color_stop_rgb(0,.60,.82,.95);q.add_color_stop_rgb(1,.36,.60,.80);c.set_source(q);c.fill_preserve();c.set_line_width(14);rgba(c,(.90,.98,1));c.stroke()
    for x,y,r,o in OC:
        q=r*K(o)*.98;x+=cx;y+=cy
        if q>1:
            c.new_path();c.arc(x,y,q,0,7);rgba(c,(.03,.10,.22));c.fill_preserve();c.set_line_width(5);rgba(c,(.85,.96,1),.9);c.stroke()
        c.new_path();c.arc(x+q*.8,y+q*.55,5,0,7);rgba(c,(1,.85,.30));c.fill()
    # la bolla centrale spinge
    if .1<K(20): 
        x,y=cx-20,cy-38;q=80*K(20)
        for j in range(8):
            a=j*math.pi/4+.2;p=q*.42+q*.34*((g*1.3)%1);c.save();c.translate(x+p*math.cos(a),y+p*math.sin(a));c.rotate(a);c.new_path();c.move_to(10,0);c.line_to(-6,-9);c.line_to(-6,9);c.close_path();rgba(c,(1,.80,.35));c.fill();c.restore()
    xs=60+(W-120)*(.5-.5*math.cos(g*1.7));q=C.LinearGradient(xs-60,0,xs+60,0);q.add_color_stop_rgba(0,.4,.9,1,0);q.add_color_stop_rgba(.5,.5,.95,1,.38);q.add_color_stop_rgba(1,.4,.9,1,0);c.rectangle(xs-60,560,120,620);c.set_source(q);c.fill()
    sc=(.0,.04,.10);tit(c,f'giorno {round(d)}',330,140,(1,.85,.40),1,sc);tit(c,'la bolla spinge' if t<t1-.05 else 'e si fa spazio',445,80,WH,1,sc)
    rr(c,140,1150,800,20,10);rgba(c,WH,.2);c.fill();rr(c,140,1150,20+780*d/130,20,10);rgba(c,(1,.85,.40));c.fill();text(c,'giallo: briciole di fieno',W/2,1235,40,(1,.85,.40));text(c,'come in una radiografia, schema semplificato',W/2,1312,32,WH,.75,False)
def s5(c,t,g,s):
    t1=t_(5,1);fondo(c,(.98,.72,.56),(.90,.46,.36));k=ease((t-t1+.1)/.45)
    # vasca da circa un metro cubo, con una persona accanto come misura
    c.rectangle(0,1225,W,800);rgba(c,(.55,.24,.20));c.fill()
    x,y,w,h=690,905,560,320
    if k>0:
        c.save();secchio(c,x,y,w,h,g);targa(c,'1000 kg di latte',x,1110,50,CA,k,(.25,.36,.46));c.restore()
    else: secchio(c,x,y,w,h,g)
    # la briciola e la lente
    lx,ly=270,770;c.new_path();c.move_to(lx+100,ly+130);c.line_to(lx+165,ly+215);c.set_line_width(38);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,MA);c.stroke();c.new_path();c.arc(lx,ly,165,0,7);rgba(c,CA);c.fill_preserve();c.set_line_width(20);rgba(c,MA);c.stroke()
    for i,(a,b,r) in enumerate(((-50,-40,46),(48,-62,34),(20,40,52),(-72,58,28),(88,20,24))): briciola(c,lx+a,ly+b+4*math.sin(g*3+i),r,R[i][0]*3+.1*math.sin(g*2+i))
    targa(c,'10 mg di fieno',lx-50,1050,40,CA,1,FS)
    # i granelli veri, minuscoli accanto alla vasca
    if k>0:
        for i in range(5): u=min(1,max(0,(t-t1-.15*i)/.8));briciola(c,470+240*u,760-150*math.sin(math.pi*u)+165*u,5,g*3+i,1 if u<1 else 0)
    tit(c,'10 milligrammi',320,124,MA)
    tit(c,'una parte su 100 milioni' if t>t1+.5 else 'bastano a fare i buchi',430,72,CA,1,(.55,.18,.14));nota(c,'grandezze non in scala')
def fetta(c,x,y,w,h,B,fie,k=1):
    c.save();c.translate(x,y);rr(c,-w/2,-h/2,w,h,46);rgba(c,(.72,.46,.16));c.fill();rr(c,-w/2+14,-h/2+14,w-28,h-28,36);q=C.LinearGradient(0,-h/2,0,h/2);q.add_color_stop_rgb(0,1,.88,.50);q.add_color_stop_rgb(1,.98,.77,.34);c.set_source(q);c.fill()
    for a,b,r in B:
        buco(c,a,b,r*k)
        if fie: briciola(c,a+r*k*.72,b+r*k*.66,15,-.4)
    c.restore()
B1=[(70,-130,20),(-90,170,16)]
B2=[(-95,-165,58),(75,-190,40),(60,-50,66),(-110,0,44),(-60,135,62),(95,110,46),(80,215,34),(-140,225,26)]
def s6(c,t,g,s):
    t1=t_(6,1);fondo(c,(.66,.90,.82),(.36,.70,.63))
    fetta(c,282,820,430,600,B1,False,ease((t+.3)/.8));fetta(c,798,820,430,600,B2,True,ease((t+.1)/1.2))
    targa(c,'latte pulitissimo',282,1190,44);targa(c,'con il fieno',798,1190,44,CA,1,FS)
    tit(c,'Latte troppo pulito?',310,96);tit(c,'pochi buchi',430,112,RO,ease((t-t1)/.25));nota(c,'schema semplificato')
PR,CR,DO=(.25,.12,.34),(.93,.66,.32),(.66,.36,.12)
def pagnotta(c,x,y,g,u):
    c.save();c.translate(x,y+4*u);c.new_path();c.move_to(-205,70);c.curve_to(-235,-70,-120,-140,0,-142);c.curve_to(120,-140,235,-70,205,70);c.curve_to(200,104,-200,104,-205,70);c.close_path()
    q=C.LinearGradient(0,-142,0,100);q.add_color_stop_rgb(0,.90,.58,.24);q.add_color_stop_rgb(1,*DO);c.set_source(q);c.fill()
    for d in (-105,-10,85):
        c.new_path();c.move_to(d-34,8);c.curve_to(d-34,-50,d,-95,d+34,-112);c.curve_to(d+30,-60,d+10,-20,d-34,8);c.close_path();rgba(c,(1,.88,.62));c.fill()
    c.restore()
def cucchiaio(c,x,y,an):
    c.save();c.translate(x,y);c.rotate(an);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(20);rgba(c,(.80,.84,.90));c.move_to(0,0);c.line_to(-175,0);c.stroke();c.save();c.translate(-205,0);c.scale(1.35,1);c.new_path();c.arc(0,0,36,0,7);c.restore();q=C.LinearGradient(0,-36,0,36);q.add_color_stop_rgb(0,.95,.97,1);q.add_color_stop_rgb(1,.62,.68,.76);c.set_source(q);c.fill();c.restore()
def biscotto(c,x,y,k):
    """appoggiato sul bordo della tazza: la parte che sporge si piega"""
    n=30;L=330;P=[];a=0;px,py=x,y
    for i in range(n+1):
        P.append((px,py,a));u=i/n;a+=(1.55*k/ n*2.1) if u>.36 else 0;px+=L/n*math.cos(a);py+=L/n*math.sin(a)
    h=30
    for col,e in ((DO,h+6),(CR,h)):
        c.new_path()
        for q,w,b in P: c.line_to(q+e*math.sin(b),w-e*math.cos(b))
        for q,w,b in P[::-1]: c.line_to(q-e*math.sin(b),w+e*math.cos(b))
        c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(14);rgba(c,col);c.fill_preserve();c.stroke()
    for i in range(3,n,5):
        q,w,b=P[i];d=12 if i%2 else -11;c.new_path();c.arc(q-d*math.sin(b),w+d*math.cos(b),9,0,7);rgba(c,(.34,.16,.07));c.fill()
def tazza(c,x,y):
    c.set_line_width(26);rgba(c,(.20,.62,.62));c.new_path();c.arc(x-120,y+95,58,0,7);c.stroke();c.new_path();c.move_to(x-125,y);c.line_to(x+90,y);c.line_to(x+72,y+190);c.curve_to(x+60,y+214,x-95,y+214,x-107,y+190);c.close_path();q=C.LinearGradient(x-125,0,x+90,0);q.add_color_stop_rgb(0,.45,.86,.82);q.add_color_stop_rgb(1,.20,.62,.62);c.set_source(q);c.fill()
def s7(c,t,g,s):
    """la domanda di domani: pane duro, biscotti molli"""
    t1=t_(7,1);fondo(c,(.42,.22,.52),PR);c.rectangle(0,1000,W,1000);rgba(c,(.17,.07,.24));c.fill();c.rectangle(0,1000,W,12);rgba(c,(.60,.38,.70));c.fill()
    ph=(t+.15)%.85;hit=max(0,1-ph/.18);pagnotta(c,290,898,g,hit)
    # il cucchiaio batte sulla crosta all'inizio di ogni ciclo
    cucchiaio(c,520,640,-.50+.42*min(1,1-hit)*(1-ease((ph-.55)/.30)))
    for d in range(4):
        a=-2.35+d*.42;r=60+190*(ph/.5)
        if ph<.4: c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,GI,1-ph/.4);c.move_to(325+(r)*math.cos(a),748+(r)*math.sin(a)*.7);c.line_to(325+(r+34)*math.cos(a),748+(r+34)*math.sin(a)*.7);c.stroke()
    tazza(c,735,790);biscotto(c,640,756,ease((t-.7)/2.0)*(1+.04*math.sin(g*5)))
    sc=(.14,.05,.20);tit(c,'Pane duro,',290,104,GI,1,sc);tit(c,'biscotti molli: perché?',410,84,CA,ease((t-1.4)/.3),sc)
    targa(c,'duro',290,1075,48,CA,1,DO);targa(c,'molle',800,1075,48,CA,ease((t-1.4)/.3),(.13,.48,.50))
    a=ease((t-t1)/.3);targa(c,'Tu che dici?',W/2,1185,58,MA,a,GI);targa(c,'Iscriviti: domani la risposta',W/2,1290,48,CA,ease((t-t1-.75)/.3),RO)
SC=[s0,s1,s2,s3,s4,s5,s6,s7]
FX=[('plop',.10,.26)]+[('plop',.6+.22*k,.09) for k in range(5)]+[('plop',f(0,1)-.02,.20)]+[('plop',T[1]['start']+.2+.13*k,.10) for k in range(11)]+[('ding',f(2,0)+1.0,.05,780),('plop',f(2,1)-.05,.20),('ding',f(2,1)+1.0,.07,1180)]+[('plop',T[3]['start']+.3+.33*k,.07) for k in range(6)]+[('plop',f(3,1)+.4,.20),('ding',f(3,1)+1.3,.06,880)]+[('ding',T[4]['start']+.25+.5*k,.045,620+60*k) for k in range(7)]+[('ding',T[5]['start']+.1,.07,990),('plop',f(5,1),.22),('ding',f(5,1)+.5,.07,1320),('plop',T[6]['start']+.2,.14),('plop',f(6,1),.18)]+[('plop',T[7]['start']+.70+.85*k,.22) for k in range(3)]+[('ding',f(7,1),.07,880),('ding',f(7,1)+.75,.08,1320)]
