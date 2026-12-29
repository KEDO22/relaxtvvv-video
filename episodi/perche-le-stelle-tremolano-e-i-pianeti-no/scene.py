from base import *
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): k=min(1,max(0,k)); return tuple(x*(1-k)+y*k for x,y in zip(a,b))
# notte in montagna: verde petrolio, tenda color brace
N1,N2,N3=(.01,.07,.10),(.02,.22,.25),(.16,.45,.42)
PI,BR,LU,FR=(.01,.10,.11),(1,.45,.20),(1,.95,.80),(.35,.80,1)
R=np.random.default_rng(21).uniform(0,1,(400,6))
def fondo(c,a,b,m=None):
    g=C.LinearGradient(0,0,0,1500);g.add_color_stop_rgb(0,*a)
    if m: g.add_color_stop_rgb(.62,*m)
    g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def tit(c,s,y,z,col=WH,a=1):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>940: z*=940/w;font(c,z);w=c.text_extents(s)[4]
    c.new_path();c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.16);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,(.0,.05,.07),.75*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def nota(c,s): text(c,s,W/2,1316,32,WH,.75,False)
def targa(c,s,x,y,z=42,col=WH,a=1):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4];rr(c,x-w/2-22,y-z*1.08,w+44,z*1.55,z*.6);rgba(c,(.0,.07,.09),.82*a);c.fill();text(c,s,x,y,z,col,a)
def alone(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.35,*col,a*.32);g.add_color_stop_rgba(1,*col,0);c.new_path();c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def rum(k,t,v=1):
    """rumore morbido tra -1 e 1, diverso per ogni k"""
    return (math.sin(t*v*11.3+k*2.1)+math.sin(t*v*17.9+k*5.3+1)+math.sin(t*v*27.1+k*1.7+2)*.8)/2.8
def stella(c,x,y,s,g,trema=1,k=0,col=LU):
    """trema=1: vista attraverso l'aria; trema=0: vista dallo spazio"""
    i=1-trema*(.32-.42*rum(k,g));dx,dy=(trema*s*.17*rum(k+q,g,.9) for q in (3,8))
    x+=dx;y+=dy;co=mix(col,(BR if rum(k+5,g,.7)>0 else FR),trema*.55*abs(rum(k+5,g,.7)))
    alone(c,x,y,s*3.2*(.75+.35*i),co,.55*i)
    c.save();c.translate(x,y);c.new_path()
    for j in range(8):
        a=j*math.pi/4;L=s*(1.65 if j%2==0 else .8)*(i+trema*.30*rum(k+j*1.3+20,g,1.1));b=a+math.pi/8
        c.line_to(L*math.cos(a),L*math.sin(a));c.line_to(s*.30*math.cos(b),s*.30*math.sin(b))
    c.close_path();rgba(c,co,min(1,.55+.45*i));c.fill();c.new_path();c.arc(0,0,s*.36*(.8+.25*i),0,7);rgba(c,WH,min(1,.6+.4*i));c.fill();c.restore()
def stelline(c,g,trema=1,n=90,y1=1100,a=1,dy=0):
    for i in range(n):
        x,y=R[i][0]*W,(R[i][1]*y1+dy)%max(y1,1);b=1-trema*(.35-.45*rum(i,g,.8));c.new_path();c.arc(x,y,1.6+2.6*R[i][2]**2,0,7);rgba(c,LU,a*max(.1,b)*(.35+.6*R[i][3]));c.fill()
def abeti(c,y,h,n,col,sem=0,sp=1):
    for i in range(n):
        x=(i+.5)*W/n+(R[i+sem][4]-.5)*70;hh=h*(.65+.6*R[i+sem][5]);c.new_path();c.move_to(x,y-hh)
        for q in range(1,5): u=q/4;c.line_to(x+hh*.24*u*sp,y-hh+hh*u);c.line_to(x+hh*.14*u*sp,y-hh+hh*u-4)
        for q in range(4,0,-1): u=q/4;c.line_to(x-hh*.14*u*sp,y-hh+hh*u-4);c.line_to(x-hh*.24*u*sp,y-hh+hh*u)
        c.close_path();rgba(c,col);c.fill()
def monti(c,P,col):
    c.new_path();c.move_to(-10,2000)
    for p in P: c.line_to(*p)
    c.line_to(W+10,2000);c.close_path();rgba(c,col);c.fill()
def tenda(c,x,y,s,g):
    c.save();c.translate(x,y);c.scale(s,s);alone(c,0,-60,330,BR,.42+.04*math.sin(g*7))
    c.new_path();c.move_to(-150,0);c.curve_to(-120,-90,-50,-150,0,-165);c.curve_to(50,-150,120,-90,150,0);c.close_path();q=C.RadialGradient(0,-40,10,0,-50,170);q.add_color_stop_rgb(0,1,.86,.5);q.add_color_stop_rgb(1,*BR);c.set_source(q);c.fill()
    c.set_line_width(5);rgba(c,(.55,.17,.08));c.move_to(0,-165);c.curve_to(-20,-100,-50,-40,-58,0);c.move_to(0,-165);c.curve_to(20,-100,50,-40,58,0);c.stroke()
    c.restore()
def persona(c,x,y,s,su=.9):
    """seduta, di profilo, guarda in alto"""
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);co=(.93,.78,.55)
    c.set_line_width(26);rgba(c,(.75,.22,.16));c.move_to(0,-22);c.line_to(-22,-88);c.stroke();c.set_line_width(20);rgba(c,(.12,.30,.40));c.move_to(0,-16);c.line_to(52,-52);c.line_to(82,-8);c.stroke()
    c.set_line_width(14);rgba(c,(.75,.22,.16));c.move_to(-20,-80);c.line_to(-52,-40);c.line_to(-58,-6);c.stroke()
    c.translate(-26,-124);c.rotate(-su);c.new_path();c.arc(0,0,27,0,7);rgba(c,co);c.fill();c.new_path();c.move_to(24,-7);c.line_to(36,3);c.line_to(24,8);c.close_path();c.fill();c.new_path();c.arc(0,0,29,math.pi*.75,math.pi*1.78);c.close_path();rgba(c,(.98,.80,.28));c.fill();c.new_path();c.arc(12,-3,3.6,0,7);rgba(c,(.05,.05,.08));c.fill();c.restore()
def campo(c,g,dy=0,lago=False):
    c.save();c.translate(0,dy)
    monti(c,[(-10,1090),(120,1000),(240,1060),(420,900),(560,1010),(700,940),(860,1050),(960,985),(1090,1070)],(.05,.27,.30))
    abeti(c,1190,190,15,(.03,.18,.20));abeti(c,1270,250,9,PI,40)
    c.new_path();c.move_to(-10,1240);c.curve_to(300,1200,700,1260,1090,1225);c.line_to(1090,2000);c.line_to(-10,2000);c.close_path();rgba(c,PI);c.fill()
    tenda(c,300,1285,.95,g);persona(c,640,1290,.95);c.restore()
def notte(c,k=0): fondo(c,mix(N1,(.0,.01,.03),k),mix(N3,(.0,.02,.05),k),mix(N2,(.0,.015,.04),k))
def s0(c,t,g,s):
    t1=t_(0,1);k=ease((t-t1+.05)/1.3);notte(c,k);stelline(c,g,1-k,a=.8+.2*k,dy=160*k)
    if 0<k<1: q=C.LinearGradient(0,-300+1500*k,0,700+1500*k);q.add_color_stop_rgba(0,*FR,0);q.add_color_stop_rgba(.5,.45,.95,.9,.35*math.sin(math.pi*k));q.add_color_stop_rgba(1,*FR,0);c.set_source(q);c.paint()
    z=1+.10*math.sin(g*2);stella(c,W/2,690,132*z*(1-.12*k),g,1-k);campo(c,g,1250*k)
    if t<t1: tit(c,'Questa stella',300,100);tit(c,'trema',430,140+6*rum(1,g),BR)
    else: tit(c,'Lassù, invece,',300,92,WH,ease((t-t1-.3)/.3));tit(c,'non trema',430,124,FR,ease((t-t1-.8)/.3))
    if k>.9: targa(c,'vista dallo spazio',W/2,1200,44,WH,(k-.9)*10)
def pianeta(c,x,y,r,g,a=1):
    alone(c,x,y,r*3,(1,.75,.45),.45*a);c.new_path();c.arc(x,y,r,0,7);q=C.LinearGradient(x,y-r,x,y+r)
    for u,co in ((0,(.93,.74,.52)),(.3,(1,.88,.70)),(.42,(.80,.50,.34)),(.55,(1,.86,.66)),(.7,(.86,.60,.42)),(1,(.95,.78,.58))): q.add_color_stop_rgba(u,*co,a)
    c.set_source(q);c.fill()
def s1(c,t,g,s):
    t1=t_(1,1);notte(c);stelline(c,g,y1=960,a=.7)
    k=ease((t-t1+.05)/.4);stella(c,300,700,78,g,1,2);pianeta(c,790,700,30,g)
    # lago con riflessi
    monti(c,[(-10,1010),(160,890),(330,985),(520,860),(690,970),(880,880),(1090,1000)],(.04,.25,.28));abeti(c,1050,130,17,PI,60)
    q=C.LinearGradient(0,1045,0,1500);q.add_color_stop_rgb(0,.10,.40,.40);q.add_color_stop_rgb(1,.01,.10,.12);c.rectangle(0,1045,W,900);c.set_source(q);c.fill()
    for i in range(16):
        y=1065+i*17;w=(26+i*3)*(1+.3*math.sin(g*3+i));
        for x,co,b in ((300,LU,.65*(1-.35+.45*rum(2,g))),(790,(1,.80,.55),.6)):
            rr(c,x-w/2+9*math.sin(g*2.4+i*1.4),y,w,6,3);rgba(c,co,max(.05,b)*(1-i/18));c.fill()
    targa(c,'stella',300,870,46);targa(c,'pianeta',790,870,46,(1,.85,.62))
    tit(c,'Perché le stelle tremolano',300,84);tit(c,'e i pianeti quasi no?',420,88,(1,.80,.50),k)
def s2(c,t,g,s):
    t1=t_(2,1);fondo(c,(.01,.02,.05),(.02,.10,.14));T2=s['end']-s['start'];u=min(1,t/(T2-.1));d=.02+.98*ease(u)
    # la telecamera segue la luce: tacche ogni anno
    P=1050;X=lambda a:W/2+(a-4.25*d)*P*.62;yy=870;v=1.0
    for i in range(130):
        z=.25+1.3*R[i][2];x=(R[i][0]*1500-d*2300*z)%1500-200;y=470+R[i][1]*800;L=6+90*z*4*d*(1-d)
        c.set_line_width(1.5+2*z);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,LU,.25+.35*R[i][3]);c.move_to(x,y);c.line_to(x+L,y);c.stroke()
    xs=X(0)
    if xs>-400: alone(c,xs-40,yy,300,(1,.55,.35),.8);c.new_path();c.arc(xs-40,yy,95,0,7);rgba(c,(1,.68,.45));c.fill();c.new_path();c.arc(xs-58,yy-18,60,0,7);rgba(c,(1,.84,.62),.7);c.fill();targa(c,'la stella più vicina',xs-40,yy+190,42)
    c.set_line_width(12);c.set_line_cap(C.LINE_CAP_BUTT);q=C.LinearGradient(max(-50,xs),0,W/2,0);q.add_color_stop_rgba(0,*LU,.12);q.add_color_stop_rgba(1,*LU,1);c.set_source(q);c.move_to(max(-50,xs+50),yy);c.line_to(W/2,yy);c.stroke()
    c.set_dash([14,20]);c.set_line_width(4);rgba(c,FR,.45);c.move_to(W/2+30,yy);c.line_to(W+20,yy);c.stroke();c.set_dash([])
    for a in range(1,5):
        x=X(a)
        if -80<x<W+80: c.set_line_width(5);rgba(c,FR,.9);c.move_to(x,yy+46);c.line_to(x,yy+100);c.stroke();text(c,f"{a} ann{'o' if a==1 else 'i'}",x,yy+160,46,FR)
    xe=X(4.25)
    if xe<W+300: alone(c,xe+70,yy,190,FR,.45);c.new_path();c.arc(xe+70,yy,58,0,7);rgba(c,(.20,.55,.85));c.fill();c.save();c.new_path();c.arc(xe+70,yy,58,0,7);c.clip();[ (c.new_path(),c.arc(xe+70+p,yy+q,r,0,7),rgba(c,(.35,.70,.40)),c.fill()) for p,q,r in ((-20,-18,24),(24,16,20),(8,-40,16))];c.restore();c.new_path();c.arc(xe+70,yy,63,0,7);c.set_line_width(5);rgba(c,(.6,.95,1),.8);c.stroke()
    alone(c,W/2,yy,130,LU,.9);c.new_path();c.arc(W/2,yy,20,0,7);rgba(c,WH);c.fill()
    n=4.25*d;tit(c,(f'{n:.1f}'.replace('.',',')+' anni'),330,150,LU);tit(c,'di viaggio, nel vuoto' if t<t1-.05 else 'sempre dritta',440,68,FR);nota(c,'distanze e grandezze non in scala')
# aria: sacche che scorrono col vento; i raggi si piegano davvero verso l'aria fredda (piu densa)
Y0,Y1=690,1190
SAC=[(R[i+100][0]*1500,Y0+45+(i%5)*98+30*R[i+100][1],80+60*R[i+100][2],1 if i%2 else -1,70+60*R[i+100][3]) for i in range(15)]
def sacche(g): return [((x+v*g)%1500-210,y,r,q) for x,y,r,q,v in SAC]
def raggio(x,S,K,y1=Y1+45,n=46):
    P=[(x,Y0-0.)];th=0;h=(y1-Y0)/n;y=Y0
    for i in range(n):
        y+=h
        for a,b,r,q in S: 
            e=((x-a)**2+(y-b)**2)/(r*r)
            if e<6: th-=q*K*h*(x-a)/(r*r)*math.exp(-e)
        x+=th*h;P.append((x,y))
    return P
def aria(c,S,g,a=1):
    q=C.LinearGradient(0,Y0-90,0,Y1);q.add_color_stop_rgba(0,.20,.62,.62,0);q.add_color_stop_rgba(.2,.20,.62,.62,.42*a);q.add_color_stop_rgba(1,.30,.72,.66,.55*a);c.rectangle(0,Y0-90,W,Y1-Y0+300);c.set_source(q);c.fill()
    for x,y,r,z in S:
        c.save();c.translate(x,y);c.scale(1.25,.85);alone2(c,r*1.15,BR if z<0 else (.25,.62,1),.75*a);c.restore()
def alone2(c,r,col,a):
    g=C.RadialGradient(0,0,0,0,0,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.55,*col,a*.6);g.add_color_stop_rgba(1,*col,0);c.new_path();c.set_source(g);c.arc(0,0,r,0,7);c.fill()
def terreno(c,y=1235):
    c.new_path();c.move_to(-10,y);c.curve_to(300,y-14,700,y+18,1090,y);c.line_to(1090,2000);c.line_to(-10,2000);c.close_path();rgba(c,PI);c.fill()
def via(c,P,sp,col,a): 
    c.set_line_width(sp);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,col,a);c.new_path()
    for p in P: c.line_to(*p)
    c.stroke()
def s3(c,t,g,s):
    t1=t_(3,1);fondo(c,(.0,.02,.05),(.06,.33,.34));stelline(c,g,0,60,680,.6);S=sacche(g);k=ease((t-t1+.1)/.6);aria(c,S,g,.45+.55*k)
    terreno(c);persona(c,W/2+26,1250,.9,1.35)
    # la luce scende
    q=(t-.1)/1.2;yt=520+(Y0-520)*min(1,max(0,q));via(c,[(W/2,470),(W/2,yt)],12,LU,1)
    if q>1:
        P=raggio(W/2,S,.55+.25*k,1125);n=int(len(P)*min(1,(q-1)/.55));P=P[:max(2,n)];via(c,P,30,LU,.2);via(c,P,12,LU,1);alone(c,*P[-1],80,LU,.9)
    else: alone(c,W/2,yt,100,LU,.9)
    if k>0: targa(c,'aria calda',215,650,42,(1,.66,.42),k);targa(c,'aria fredda',850,650,42,(.55,.85,1),k)
    else: targa(c,'atmosfera',210,790,44,(.75,1,.95),ease((t-1)/.3))
    if t<t1-.05: tit(c,'Ultimo istante:',300,96);tit(c,'arriva nell\'aria',420,100,FR,ease((t-t_(3,0)-1.0)/.3))
    else: tit(c,'L\'aria la piega',310,112);tit(c,'di continuo',430,92,BR,ease((t-t1-1.5)/.3))
    nota(c,'curve molto esagerate, schema semplificato')
NR=61
def densita(g):
    S=sacche(g);L=[raggio(W/2+(i-NR//2)*13,S,.62,1235) for i in range(NR)];x=np.array([p[-1][0] for p in L]);return S,L,float(np.exp(-((x-W/2)/38)**2).sum()/5.2)
def s4(c,t,g,s):
    t1=t_(4,1);fondo(c,(.0,.02,.05),(.06,.33,.34));h=g*1.5+(-1.6);S,L,D=densita(h);aria(c,S,g,.8);b=min(1,max(.12,(D-.35)/1.3))
    for P in L: via(c,[(P[0][0],600)]+P,4,LU,.62)
    terreno(c,1262)
    c.new_path();c.save();c.translate(W/2,1236);c.scale(1,.22);alone2(c,150,LU,b);c.restore();persona(c,W/2+26,1285,.8,1.35)
    if t<t1-.05:
        piu=b>.45;tit(c,'più luce' if piu else 'meno luce',330,130,LU if piu else (.55,.78,.82));tit(c,'attimo per attimo',440,64,FR)
    else: tit(c,'ed ecco il tremolio',330,100,BR)
    # come appare la stella in questo istante
    x=885;y=960;c.new_path();c.arc(x,y,128,0,7);rgba(c,(.0,.04,.07),.94);c.fill_preserve();c.set_line_width(8);rgba(c,WH,.9);c.stroke();c.save();c.new_path();c.arc(x,y,124,0,7);c.clip();q=34+44*b;alone(c,x,y,q*2.6,LU,.25+.6*b);dx,dy=8*rum(1,g),8*rum(2,g);c.new_path()
    for j in range(8): a=j*math.pi/4;r=q*(1.2 if j%2==0 else .62);c.line_to(x+dx+r*math.cos(a),y+dy+r*math.sin(a));c.line_to(x+dx+q*.26*math.cos(a+.39),y+dy+q*.26*math.sin(a+.39))
    c.close_path();rgba(c,LU,.35+.65*b);c.fill();c.restore();targa(c,'ciò che vedi',x-15,1150,38)
    nota(c,'raggi calcolati al computer, curve esagerate')
def lum(k,t): return max(.05,min(1.25,.66+.62*rum(k,t,.62)))
DI=[(i,j) for i in range(-3,4) for j in range(-3,4) if i*i+j*j<=11]
def lump(t): return sum(lum(50+7.7*q,t) for q in range(len(DI)))/len(DI)
def grafico(c,x,y,w,h,g,fn,col):
    rr(c,x-w/2,y,w,h,26);rgba(c,(.0,.07,.10),.88);c.fill();c.new_path()
    for i in range(121): c.line_to(x-w/2+22+(w-60)*i/120,y+h-22-(h-44)*fn(g-(120-i)/120*2.6)/1.3)
    c.set_line_width(8);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,col);c.stroke();v=fn(g);c.new_path();c.arc(x+w/2-38,y+h-22-(h-44)*v/1.3,14,0,7);rgba(c,WH);c.fill()
def s5(c,t,g,s):
    t1=t_(5,1);fondo(c,(.03,.16,.20),(.10,.40,.38));xs,xp=285,795;y=690;tp=t_(5,0)+.2
    for x in (xs,xp):
        c.new_path();c.arc(x,y,185,0,7);rgba(c,(.0,.03,.06));c.fill_preserve();c.set_line_width(12);rgba(c,(.70,.88,.86));c.stroke()
    b=lum(3,g);alone(c,xs,y,60+70*b,LU,.3+.6*b);c.new_path();c.arc(xs,y,9+8*b,0,7);rgba(c,WH,.4+.6*min(1,b));c.fill()
    k=ease((t-.1)/.8);r=46*k;c.save();c.new_path();c.arc(xp,y,3.45*r+.1,0,7);c.clip()
    pianeta(c,xp,y,max(1,3.45*r),g)
    for q,(i,j) in enumerate(DI):
        v=lum(50+7.7*q,g);c.new_path();c.arc(xp+i*r,y+j*r,r*.44,0,7);rgba(c,(1,1,.9) if v>.66 else (.25,.10,.05),abs(v-.66)*1.25);c.fill()
    c.restore();alone(c,xp,y,175,(1,.8,.5),.18)
    targa(c,'stella',xs,950,46,LU);targa(c,'pianeta',xp,950,46,(1,.82,.55))
    grafico(c,xs,1010,450,220,g,lambda q:lum(3,q),LU);grafico(c,xp,1010,450,220,g,lump,(1,.70,.38))
    if t<t1-.05: tit(c,'Non un punto,',300,104);tit(c,'un dischetto',425,116,(1,.78,.48),ease((t-1.9)/.3))
    else: tit(c,'Tanti tremolii',300,104);tit(c,'si compensano',425,112,(1,.78,.48),ease((t-t1-.7)/.3))
    nota(c,'sotto: quanta luce arriva, istante per istante')
def telescopio(c,x,y,s,an):
    c.save();c.translate(x,y);c.rotate(an);c.scale(s,s)
    for d in (-1,1):
        c.rectangle(-14,d*70 if d>0 else -190,58,120);rgba(c,(.16,.42,.62));c.fill();c.set_line_width(4);rgba(c,(.6,.85,.95))
        for q in range(5): yy=(70 if d>0 else -190)+q*30;c.move_to(-14,yy);c.line_to(44,yy)
        c.move_to(15,d*40);c.line_to(15,d*190);c.stroke()
    q=C.LinearGradient(0,-48,0,48);q.add_color_stop_rgb(0,.96,.98,.98);q.add_color_stop_rgb(1,.48,.58,.62);rr(c,-120,-48,215,96,12);c.set_source(q);c.fill();rr(c,85,-42,70,84,6);rgba(c,(.82,.88,.88));c.fill();c.new_path();c.save();c.translate(155,0);c.scale(.3,1);c.arc(0,0,42,0,7);c.restore();rgba(c,(.03,.08,.12));c.fill();c.rectangle(-60,-48,10,96);rgba(c,BR);c.fill();c.restore()
def s6(c,t,g,s):
    t1=t_(6,1);k=ease((t-t1+.1)/1.1);notte(c,1-k);stelline(c,g,k,y1=1000,a=1-.2*k,dy=160*(1-k))
    stella(c,W/2,690,116+16*k,g,k)
    if k<1:
        # bordo della Terra con il velo sottile dell'aria
        o=900*k;cx,cy,r=W/2,3010+o,1850;q=C.RadialGradient(cx,cy,r-10,cx,cy,r+46);q.add_color_stop_rgba(0,.45,.95,1,.95);q.add_color_stop_rgba(1,.3,.8,1,0);c.new_path();c.arc(cx,cy,r+46,0,7);c.set_source(q);c.fill();c.new_path();c.arc(cx,cy,r,0,7);q=C.LinearGradient(0,1160+o,0,1700+o);q.add_color_stop_rgb(0,.12,.48,.66);q.add_color_stop_rgb(1,.02,.14,.24);c.set_source(q);c.fill()
        telescopio(c,235+12*t,985+o*.8-6*t,.82,-.75);targa(c,'aria',870,1130+o,40,(.7,1,1))
    if k>0: campo(c,g,1250*(1-k))
    if t<t1-.05: tit(c,'Dallo spazio',300,108);tit(c,'niente tremolio',425,100,FR,ease((t-.9)/.3))
    else: tit(c,'È l\'aria',300,116,WH,k);tit(c,'che le fa ballare',425,96+4*rum(1,g),BR,ease((t-t1-.8)/.3))
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('ding',.10+.23*k,.05,1320+180*(k%3)) for k in range(6)]+[('plop',f(0,1)+.5,.20),('ding',f(1,0)+.1,.06,990),('plop',f(1,1)+.05,.16)]+[('ding',T[2]['start']+.9+1.25*k,.05,660+90*k) for k in range(4)]+[('plop',T[3]['start']+1.3,.20),('plop',f(3,1)+.6,.16),('ding',f(3,1)+1.6,.05,740),('ding',f(4,1)+.3,.07,1180),('plop',T[5]['start']+.3,.18),('ding',f(5,1)+.8,.07,880),('ding',T[6]['start']+.9,.06,1320),('plop',f(6,1)+.1,.20)]+[('ding',f(6,1)+1.0+.23*k,.05,1320+180*(k%3)) for k in range(5)]
