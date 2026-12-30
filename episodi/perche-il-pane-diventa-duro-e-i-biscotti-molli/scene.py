from base import *
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): k=min(1,max(0,k)); return tuple(x*(1-k)+y*k for x,y in zip(a,b))
# cucina di maioliche blu, crosta color terracotta, corallo
BL,BS,BC,PO=(.10,.24,.58),(.04,.10,.30),(.62,.80,.97),(.95,.97,1)
CR,CS,MO,CO,GH=(.80,.45,.20),(.52,.25,.09),(.98,.91,.76),(1,.45,.36),(.72,.93,1)
R=np.random.default_rng(77).uniform(0,1,(600,6))
def fondo(c,a,b):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def tit(c,s,y,z,col=WH,a=1,bo=BS):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>940: z*=940/w;font(c,z);w=c.text_extents(s)[4]
    c.new_path();c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.18);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,bo,.92*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def targa(c,s,x,y,z=42,col=WH,a=1,fo=BS):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4];rr(c,x-w/2-24,y-z*1.08,w+48,z*1.55,z*.6);rgba(c,fo,.93*a);c.fill();text(c,s,x,y,z,col,a)
def nota(c,s): targa(c,s,W/2,1316,30,WH,.85)
def alone(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(1,*col,0);c.new_path();c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def piastrelle(c,y1=2000,s=180):
    fondo(c,(.80,.89,.98),(.66,.80,.95))
    for r in range(int(y1/s)+1):
        for q in range(7):
            x,y=q*s-90,r*s;rr(c,x+5,y+5,s-10,s-10,10);rgba(c,PO if (r+q)%2 else (.88,.94,1));c.fill()
            if (r+q)%2==0:
                c.save();c.translate(x+s/2,y+s/2)
                for k in range(4):
                    c.rotate(math.pi/2);c.new_path();c.move_to(0,-8);c.curve_to(28,-34,18,-62,0,-74);c.curve_to(-18,-62,-28,-34,0,-8);rgba(c,BL,.42);c.fill()
                    c.new_path();c.arc(50,50,10,0,7);rgba(c,BL,.3);c.fill()
                c.restore()
def fetta(c,x,y,w,sem=0,mol=MO):
    """fetta di pane in cassetta vista di fronte"""
    def sag(k):
        c.new_path();c.move_to(-.42*k,.5*k);c.line_to(-.42*k,-.12*k);c.curve_to(-.62*k,-.30*k,-.45*k,-.54*k,-.22*k,-.52*k);c.curve_to(-.08*k,-.56*k,.08*k,-.56*k,.22*k,-.52*k);c.curve_to(.45*k,-.54*k,.62*k,-.30*k,.42*k,-.12*k);c.line_to(.42*k,.5*k);c.curve_to(.40*k,.55*k,-.40*k,.55*k,-.42*k,.5*k);c.close_path()
    c.save();c.translate(x,y);sag(w);q=C.LinearGradient(0,-w/2,0,w/2);q.add_color_stop_rgb(0,*CR);q.add_color_stop_rgb(1,*CS);c.set_source(q);c.fill();sag(w*.91);rgba(c,mol);c.fill_preserve();c.clip()
    for i in range(75):
        a,b,r=(R[(i+sem)%600][0]-.5)*w*.9,(R[(i+sem)%600][1]-.5)*w,w*(.006+.022*R[(i+sem)%600][2]**2);c.save();c.translate(a,b);c.scale(1.3,.8);c.new_path();c.arc(0,0,r,0,7);c.restore();rgba(c,(.82,.68,.46),.75);c.fill()
    c.restore()
def cristallo(c,x,y,L,an,k=1,a=1):
    """prisma allungato e sfaccettato che cresce dalla base"""
    if k<=0: return
    c.save();c.translate(x,y);c.rotate(an);L*=k;w=L*.17
    P=[(-w,0),(-w,-L*.80),(0,-L),(w,-L*.80),(w,0)]
    c.new_path();[c.line_to(*p) for p in P];c.close_path();q=C.LinearGradient(-w,0,w,0);q.add_color_stop_rgba(0,.93,1,1,a);q.add_color_stop_rgba(.45,.66,.90,1,a);q.add_color_stop_rgba(.46,.36,.66,.96,a);q.add_color_stop_rgba(1,.24,.50,.90,a);c.set_source(q);c.fill_preserve();c.set_line_width(max(2,L*.014));c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,WH,.95*a);c.stroke()
    c.move_to(-w*.05,0);c.line_to(-w*.05,-L*.82);c.line_to(0,-L);c.move_to(-w,-L*.80);c.line_to(-w*.05,-L*.82);c.line_to(w,-L*.80);c.set_line_width(max(1.5,L*.008));rgba(c,WH,.7*a);c.stroke();c.restore()
def brillo(c,x,y,s,a):
    if a<=0: return
    c.save();c.translate(x,y);c.new_path()
    for j in range(8): r=s if j%2==0 else s*.16;c.line_to(r*math.cos(j*math.pi/4),r*math.sin(j*math.pi/4))
    c.close_path();rgba(c,WH,a);c.fill();c.restore()
GR=[(-140,150,300,-.5,0),(-60,190,390,-.10,.1),(30,180,330,.28,.2),(120,140,250,.75,.35),(-210,60,200,-1.05,.5),(200,40,210,1.2,.7),(-20,220,200,-.9,.9),(90,225,190,.55,1.1),(-120,-120,150,2.6,1.3),(170,-130,160,3.7,1.6),(20,-200,130,3.1,1.9)]
def s0(c,t,g,s):
    t1=t_(0,1);fondo(c,(.16,.34,.72),(.05,.12,.36));z=1+.05*ease(t/3);c.save();c.translate(W/2,880);c.scale(z,z);c.translate(-W/2,-880);fetta(c,W/2,900,900)
    # lente che si muove appena
    x,y,r=W/2+22*math.sin(g*1.3),880+14*math.cos(g*1.1),330
    c.new_path();c.move_to(x+225,y+225);c.line_to(x+400,y+400);c.set_line_width(58);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,CO);c.stroke()
    c.save();c.new_path();c.arc(x,y,r,0,7);c.clip();q=C.RadialGradient(x,y,20,x,y,r);q.add_color_stop_rgb(0,.20,.36,.72);q.add_color_stop_rgb(1,.04,.09,.28);c.set_source(q);c.paint()
    alone(c,x,y+60,300,GH,.45)
    for i in range(26): a,b=x-r+R[i][0]*2*r,y-r+R[i][1]*2*r;c.new_path();c.arc(a+10*math.sin(g+i),b,10+26*R[i][2],0,7);rgba(c,MO,.13);c.fill()
    for a,b,L,an,d in GR: cristallo(c,x+a,y+b,L,an+.02*math.sin(g*2+a),.25*(d<.3)+(.75 if d<.3 else 1)*pop((t-d)/1.1) if t>d or d<.3 else 0)
    for i in range(9):
        u=(g*.8+R[i+40][0])%1;brillo(c,x+(R[i+40][1]-.5)*420,y+(R[i+40][2]-.5)*420,34*math.sin(math.pi*u),.95*math.sin(math.pi*u))
    c.restore();c.new_path();c.arc(x,y,r,0,7);c.set_line_width(30);rgba(c,CO);c.stroke();c.new_path();c.arc(x,y,r-16,3.5,4.4);c.set_line_width(10);rgba(c,WH,.8);c.stroke();c.restore()
    if t<t1-.05: tit(c,'Cristalli',300,130,GH);tit(c,'nel pane',430,120)
    else: tit(c,'E no,',300,110);tit(c,'non è sale',430,130,CO)
    nota(c,'cristalli microscopici, schema semplificato')
def mela(c,x,y,r):
    c.new_path();c.move_to(x,y-r*.7);c.curve_to(x+r*.7,y-r*1.2,x+r*1.35,y-r*.2,x+r*.75,y+r*.7);c.curve_to(x+r*.4,y+r*1.05,x-r*.4,y+r*1.05,x-r*.75,y+r*.7);c.curve_to(x-r*1.35,y-r*.2,x-r*.7,y-r*1.2,x,y-r*.7);q=C.RadialGradient(x-r*.4,y-r*.4,r*.1,x,y,r*1.2);q.add_color_stop_rgb(0,1,.62,.50);q.add_color_stop_rgb(1,.82,.14,.16);c.set_source(q);c.fill();c.set_line_width(r*.14);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,CS);c.move_to(x,y-r*.7);c.line_to(x+r*.12,y-r*1.15);c.stroke()
    c.new_path();c.move_to(x+r*.1,y-r);c.curve_to(x+r*.4,y-r*1.5,x+r*.8,y-r*1.3,x+r*.85,y-r*1.1);c.curve_to(x+r*.6,y-r*.85,x+r*.3,y-r*.85,x+r*.1,y-r);rgba(c,(.32,.68,.34));c.fill()
def striscia(c,P,h,col,bo):
    for co,e in ((bo,h+7),(col,h)):
        c.new_path()
        for q,w,b in P: c.line_to(q+e*math.sin(b),w-e*math.cos(b))
        for q,w,b in P[::-1]: c.line_to(q-e*math.sin(b),w+e*math.cos(b))
        c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(14);rgba(c,co);c.fill_preserve();c.stroke()
def gocce_ciocc(c,P,h):
    for i in range(2,len(P)-1,4):
        q,w,b=P[i];d=h*.35*(1 if i%8<4 else -1);c.new_path();c.arc(q-d*math.sin(b),w+d*math.cos(b),10,0,7);rgba(c,(.30,.14,.07));c.fill()
def s1(c,t,g,s):
    t1=t_(1,1);piastrelle(c)
    # colonna al centro: il pane sporge a sinistra e regge la mela, il biscotto a destra si piega
    c.rectangle(0,1255,W,800);rgba(c,(.16,.33,.68));c.fill();rr(c,430,850,220,420,10);q=C.LinearGradient(430,0,650,0);q.add_color_stop_rgb(0,.98,.99,1);q.add_color_stop_rgb(1,.70,.80,.92);c.set_source(q);c.fill();rr(c,405,835,270,44,12);rgba(c,PO);c.fill_preserve();c.set_line_width(4);rgba(c,BL,.5);c.stroke()
    y=796;rr(c,90,y-34,430,74,30);rgba(c,CS);c.fill();rr(c,102,y-23,406,52,22);rgba(c,MO);c.fill()
    for i in range(26): c.new_path();c.arc(120+R[i][0]*370,y-14+R[i][1]*34,3+4*R[i][2],0,7);rgba(c,(.82,.68,.46));c.fill()
    fy=min(1,(t+.25)/.5)**2;yy=703-260*(1-fy)-(24*abs(math.sin((t-.25)*9))*math.exp(-4*(t-.25)) if t>.25 else 0);mela(c,165,yy,62)
    k=ease((t-t1-1.2)/1.4)*(1+.03*math.sin(g*6));P=[];a=0;px,py=552,y+4;n=30;L=430
    for i in range(n+1):
        P.append((px,py,a));u=i/n;a+=1.5*k/n*1.45 if u>.31 else 0;px+=L/n*math.cos(a);py+=L/n*math.sin(a)
    striscia(c,P,26,(.90,.62,.32),(.60,.34,.14));gocce_ciocc(c,P,26)
    targa(c,'la domanda di ieri',W/2,225,46,BS,1,(1,.80,.42))
    if t>t1-.1: tit(c,'Pane duro,',345,112,WH,ease((t-t1+.1)/.25));tit(c,'biscotti molli?',465,112,CO,ease((t-t1-1.1)/.25))
    targa(c,'duro',205,985,50,WH,ease((t-t1-.4)/.3),CS);targa(c,'molle',805,1195,50,WH,ease((t-t1-1.5)/.3),CO)
# amido: catene di zuccheri. Disordine: curve che si muovono. Ordine: doppie eliche parallele
NC,NP=14,40
SE=np.random.default_rng(5);CEN=np.array([[150+260*(i%4)+SE.uniform(-60,60),630+160*(i//4)+SE.uniform(-40,40)] for i in range(NC)]);FA=SE.uniform(0,6.28,(NC,8))
def catene(g,k):
    s=np.linspace(0,1,NP);O=[]
    for i in range(NC):
        F=FA[i];w=g*.9
        x=CEN[i,0]+190*np.sin(s*7+F[0]+.35*np.sin(w+F[1]))+95*np.sin(s*13+F[2]+.3*np.sin(w*1.3))+16*np.sin(w*2+F[3]+s*9)
        y=CEN[i,1]+150*np.cos(s*6+F[4]+.35*np.cos(w*.9+F[5]))+80*np.sin(s*15+F[6])+16*np.cos(w*1.7+F[7]+s*8)
        e=i//2;fz=math.pi*(i%2);X=150+e*130+34*np.sin(s*17+fz);Y=560+s*690
        q=np.clip(k*1.6-.6*(e/6),0,1);q=q*q*(3-2*q);O.append(((540+470*np.tanh((x-540)/470))*(1-q)+X*q,(880+350*np.tanh((y-880)/350))*(1-q)+Y*q))
    return O
def goccia(c,x,y,r,a=1):
    c.new_path();c.move_to(x,y-r*1.5);c.curve_to(x+r*.5,y-r*.7,x+r,y-r*.2,x+r,y+r*.2);c.arc(x,y+r*.2,r,0,math.pi);c.curve_to(x-r,y-r*.2,x-r*.5,y-r*.7,x,y-r*1.5);rgba(c,(.22,.62,1),a);c.fill_preserve();c.set_line_width(2.5);rgba(c,WH,.8*a);c.stroke();c.new_path();c.arc(x-r*.35,y+r*.2,r*.2,0,7);rgba(c,WH,.9*a);c.fill()
def micro(c,g,k):
    fondo(c,mix((.62,.22,.20),(.10,.24,.58),k),mix((.36,.09,.16),(.03,.08,.26),k))
    if k>0:
        for e in range(6): alone(c,215+e*130,905,260,GH,.10*k)
    for i,(X,Y) in enumerate(catene(g,k)):
        col=(1,.86,.58) if i%2 else (1,.70,.40);col=mix(col,(.86,.97,1) if i%2 else (.55,.84,1),k)
        for w,co,a in ((24,(.12,.04,.10),.45),(13,col,1)):
            c.new_path();[c.line_to(x,y) for x,y in zip(X,Y)];c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,co,a);c.stroke()
        for x,y in zip(X[::3],Y[::3]): c.new_path();c.arc(x,y,11,0,7);rgba(c,mix(col,WH,.45));c.fill()
    # le gocce sono sempre le stesse 44: prima tra i grovigli, poi negli spazi tra i cristalli
    for i in range(44):
        a=60+R[i][0]*960+34*math.sin(g*(.8+R[i][3])+i);b=560+R[i][1]*690+34*math.cos(g*(.7+R[i][4])+i*2);e=i%8;X=85+e*130+7*math.sin(g*1.5+i);Y=585+(i//8)*118+30*R[i][2]+10*math.sin(g+i)
        goccia(c,a*(1-k)+X*k,b*(1-k)+Y*k,15)
def s2(c,t,g,s):
    micro(c,g,0)
    # vapore: pane caldo
    tit(c,'Pane caldo',310,112,(1,.86,.58));tit(c,'amido aggrovigliato',425,76,WH,ease((t-.9)/.3))
    targa(c,'amido',250,1240,40,CS,1,(1,.84,.55));targa(c,'acqua',820,1240,40,WH,ease((t-1.9)/.3),(.10,.42,.82));nota(c,'molto ingrandito, schema semplificato')
def s3(c,t,g,s):
    t1=t_(3,1);k=ease((t-.5)/2.3);micro(c,g*(1-.0*k),k)
    if t<t1-.05:
        tit(c,'Giorno dopo giorno',300,88);tit(c,'si riordina',430,124,GH,ease((t-1.4)/.3))
        for i in range(4): u=ease((t-.3-.55*i)/.2);rr(c,330+i*110,470,90,16,8);rgba(c,mix((.3,.4,.7),CO,u));c.fill()
    else: tit(c,'La mollica è rigida',310,100,GH);tit(c,'ma l\'acqua è ancora lì',430,76,(.60,.84,1),ease((t-t1-1.2)/.3))
    targa(c,'cristalli di amido',300,1240,40,BS,ease((t-2.4)/.3),GH);targa(c,'acqua',820,1240,40,WH,1,(.10,.42,.82));nota(c,'molto ingrandito, schema semplificato')
def s4(c,t,g,s):
    k=t/(s['end']-s['start']);piastrelle(c)
    c.rectangle(0,1130,540,900);rgba(c,CS);c.fill();c.rectangle(0,1130,540,22);rgba(c,CR);c.fill()
    # frigo aperto a destra
    rr(c,520,490,620,1500,40);rgba(c,(.93,.96,1));c.fill();rr(c,556,524,600,1400,26);q=C.LinearGradient(556,0,1080,0);q.add_color_stop_rgb(0,.70,.88,1);q.add_color_stop_rgb(1,.90,.97,1);c.set_source(q);c.fill();alone(c,800,560,420,WH,.9)
    for y in (1130,): c.rectangle(556,y,600,16);rgba(c,(.45,.68,.90));c.fill()
    for i in range(16): u=(g*.12+R[i][0])%1;c.new_path();c.arc(590+R[i][1]*460+20*math.sin(g+i),540+u*580,16+22*R[i][2],0,7);rgba(c,WH,.35*math.sin(math.pi*u));c.fill()
    for x,lab,v,col,sem in ((285,'sul tavolo',.38,CR,0),(810,'in frigo',1,(.12,.42,.85),90)):
        c.save();c.translate(x,1150);c.scale(1,.1);c.new_path();c.arc(0,0,180,0,7);c.restore();rgba(c,BS,.25);c.fill();fetta(c,x,940,370,sem,mix(MO,(.86,.90,.92),k*v*.6))
        n=int(26*min(1,k*1.15)*v+2)
        for i in range(n):
            a,b=(R[i+sem+200][0]-.5)*215,(R[i+sem+200][1]-.42)*235;cristallo(c,x+a,935+b,62,R[i+sem+200][2]*6.3,1);
        rr(c,x-170,1200,340,34,17);rgba(c,WH);c.fill_preserve();c.set_line_width(5);rgba(c,BS);c.stroke();rr(c,x-164,1206,34+294*min(1,k*1.1)*v,22,11);rgba(c,CO);c.fill()
        targa(c,lab,x,680,46,WH,1,col)
    text(c,'durezza',285,1190,34,WH);text(c,'durezza',810,1190,34,BS)
    # termometro
    tit(c,'In frigo: 4 °C',310,124,(.62,.88,1));tit(c,'indurisce prima',430,96,CO,ease((t-1.5)/.3));nota(c,'confronto senza scala, schema semplificato')
def zucch(c,x,y,s,an,a=1,b=0):
    c.save();c.translate(x,y);c.rotate(an);rr(c,-s/2,-s/2,s,s,s*.14);rgba(c,mix(WH,(.50,.80,1),b),.95*a);c.fill_preserve();c.set_line_width(s*.07);rgba(c,(.62,.66,.80),a);c.stroke();c.set_line_width(s*.08);rgba(c,WH,a);c.move_to(-s*.28,s*.05);c.line_to(s*.05,-s*.28);c.stroke();c.restore()
def s5(c,t,g,s):
    t1=t_(5,1);T2=s['end']-s['start']
    if t<t1-.05:
        fondo(c,(1,.66,.52),(.90,.36,.32));c.save();c.translate(W/2,900);c.rotate(.12*math.sin(g*.9));r=350*pop((t+.3)/.5)
        c.new_path()
        for i in range(90): a=i*2*math.pi/90;q=r*(1+.012*math.sin(a*9)+.01*math.sin(a*17+1));c.line_to(q*math.cos(a),q*math.sin(a))
        c.close_path();q=C.RadialGradient(-80,-100,30,0,0,r);q.add_color_stop_rgb(0,.98,.76,.44);q.add_color_stop_rgb(1,.76,.45,.18);c.set_source(q);c.fill_preserve();c.set_line_width(12);rgba(c,(.60,.32,.12));c.stroke()
        for i in range(12): a,b=R[i+70][0]*6.3,r*.82*math.sqrt(R[i+70][1]);c.new_path();c.arc(b*math.cos(a),b*math.sin(a),20+16*R[i+70][2],0,7);rgba(c,(.32,.15,.08));c.fill()
        for i in range(34):
            u=pop((t-.9-.03*i)/.3) if t>.9+.03*i else 0;a,b=i*2.4,r*.88*math.sqrt((i+.5)/34)
            if u>0: zucch(c,b*math.cos(a),b*math.sin(a),40*u,R[i][0]*3)
        c.restore()
        for i in range(7): u=(g*.7+R[i+90][0])%1;brillo(c,240+R[i+90][1]*600,600+R[i+90][2]*600,40*math.sin(math.pi*u),ease((t-1.2)/.4)*math.sin(math.pi*u))
        tit(c,'Nei biscotti vince',310,96);tit(c,'lo zucchero',430,124,(1,.93,.62),ease((t-1.3)/.3));nota(c,'granelli ingranditi, schema semplificato')
    else:
        u=t-t1+.05;fondo(c,(.40,.66,.94),(.14,.32,.72));k=ease((u-.7)/2.0)
        for x in (110,970): rr(c,x-90,985,180,330,14);rgba(c,PO);c.fill();rr(c,x-105,970,210,34,12);rgba(c,(.72,.83,.96));c.fill()
        # biscotto appoggiato alle due estremita: assorbe acqua e si incurva
        n=40;P=[]
        def yb(x): return 890+130*k*math.sin(math.pi*min(1,max(0,(x-130)/820)))
        for i in range(n+1): x=70+940*i/n;P.append((x,yb(x),math.atan((yb(x+3)-yb(x-3))/6)))
        striscia(c,P,58,mix((.93,.68,.38),(.72,.46,.24),k),(.55,.30,.12));Z=[(95+i*68,(-22 if i%2 else 22)) for i in range(14)]
        pr=[0]*14;D=[]
        for i in range(60):
            a=R[i+120][3]*2.1-.3;v=.9+.4*R[i+120][4];j=i%14;x0=60+R[i+120][0]*960;y0=520+R[i+120][1]*220;q=(u-a)/v;zx,zy=Z[j][0],yb(Z[j][0])+Z[j][1]
            if q<0: D.append((x0+18*math.sin(g*2+i),y0+12*math.cos(g*2+i),1))
            elif q<1: e=q*q*(3-2*q);D.append((x0*(1-e)+zx*e+18*math.sin(g*2+i)*(1-e),y0*(1-e)+zy*e,1))
            else: pr[j]+=1
        for j,(x,d) in enumerate(Z): zucch(c,x,yb(x)+d,44,R[j][0]*2,1,min(1,pr[j]/4))
        for x,y,a in D: goccia(c,x,y,15,a)
        for i in range(10): x=90+i*98;goccia(c,x+14*math.sin(g*1.7+i),560+R[i+30][1]*200+14*math.cos(g+i),15)
        tit(c,'Cattura l\'umidità',310,104,(.86,.96,1));tit(c,'e si ammorbidisce',430,92,(1,.86,.62),ease((t-t_(5,1)-1.5)/.3))
        targa(c,'acqua nell\'aria',W/2,525,38,WH,1,(.10,.36,.76));targa(c,'zucchero',W/2,1200,40,BS,1,WH);nota(c,'granelli ingranditi, schema semplificato')
def s6(c,t,g,s):
    """la domanda di domani: il profumo della pioggia"""
    t1=t_(6,1);fondo(c,(.10,.13,.34),(.52,.30,.56))
    for i in range(110):
        z=.5+R[i][2];x=(R[i][0]*1300-g*60*z)%1200-60;y=(R[i][1]*1500+g*1050*z)%1500;c.set_line_width(2+3*R[i][2]);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,(.66,.86,1),.25+.35*R[i][2]);c.move_to(x,y);c.line_to(x-5*z,y+46*z);c.stroke()
    # nuvola
    for x,y,r in ((300,605,80),(420,575,105),(570,560,120),(720,580,100),(820,612,72)): c.new_path();c.arc(x,y+6*math.sin(g*1.5),r,0,7);rgba(c,(.74,.80,.95));c.fill()
    rr(c,220,590+6*math.sin(g*1.5),672,96,48);rgba(c,(.74,.80,.95));c.fill()
    # boccetta di profumo che si riempie di pioggia
    x,y=W/2,925;k=ease(t/3.0);c.save();c.translate(x,y);b=1+.03*math.sin(g*4);c.scale(b,1/b)
    rr(c,-60,-150,120,70,12);rgba(c,(1,.80,.42));c.fill();rr(c,-34,-205,68,60,14);rgba(c,(.93,.62,.28));c.fill()
    rr(c,-165,-85,330,300,54);rgba(c,WH,.25);c.fill_preserve();c.save();c.clip();lv=205-240*k;c.new_path();c.move_to(-170,lv+wave(-170,g,6))
    for i in range(31): xx=-170+340*i/30;c.line_to(xx,lv+wave(xx,g,6))
    c.line_to(170,230);c.line_to(-170,230);c.close_path();rgba(c,(.35,.72,1),.85);c.fill();c.restore();rr(c,-165,-85,330,300,54);c.set_line_width(12);rgba(c,WH,.95);c.stroke()
    rr(c,-120,-10,240,150,18);rgba(c,(1,.97,.90));c.fill();text(c,'pioggia',0,45,50,BS);text(c,'?',0,122,74,CO);c.restore()
    # onde di profumo
    a=ease((t-.8)/.5)
    for d in (-1,1):
        for j in range(3):
            c.new_path();u=(g*.45+j/3)%1
            for i in range(25): v=i/24;c.line_to(x+d*(200+70*j+24*math.sin(v*7+g*2.4+j)),1080-260*v-50*u)
            c.set_line_width(11);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,(1,.72,.80),a*(.85-.22*j)*math.sin(math.pi*u)**.6);c.stroke()
    tit(c,'La pioggia profuma,',290,92);tit(c,'l\'acqua no. Perché?',410,92,(1,.82,.50),ease((t-1.6)/.3))
    q=ease((t-t1)/.3);targa(c,'Dicci la tua',W/2,1212,56,BS,q,(1,.82,.50));targa(c,'Iscriviti: domani la risposta',W/2,1312,48,WH,ease((t-t1-.8)/.3),CO)
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('ding',.08+.21*k,.055,1180+170*(k%4)) for k in range(9)]+[('plop',f(0,1),.18),('plop',T[1]['start']+.25,.22),('ding',f(1,1)+.1,.05,740),('plop',f(1,1)+1.6,.18),('plop',f(2,0)+.9,.14),('plop',f(2,0)+1.9,.12)]+[('ding',T[3]['start']+.35+.55*k,.05,660+110*k) for k in range(4)]+[('ding',f(3,1)+.1,.07,1320),('ding',f(4,0)+.1,.07,990)]+[('ding',f(4,0)+.6+.28*k,.03,1500+90*k) for k in range(6)]+[('plop',f(5,0)+.9+.12*k,.09) for k in range(6)]+[('plop',f(5,1)+.3+.3*k,.11) for k in range(7)]+[('plop',f(6,0)+.1+.4*k,.10) for k in range(4)]+[('ding',f(6,1),.07,880),('ding',f(6,1)+.8,.08,1320)]
