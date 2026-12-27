from base import *
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): return tuple(x*(1-k)+y*k for x,y in zip(a,b))
SA,GI,TE,TS=(1,.97,.93),(1,.86,.42),(.10,.62,.62),(.03,.27,.36)
R1,R2,R3=(.80,.42,.28),(.62,.29,.22),(.42,.19,.19)
RN=np.random.default_rng(21).uniform(0,1,(900,5))
def cielo(c,a=(.98,.56,.38),b=(1,.86,.62)):
    g=C.LinearGradient(0,0,0,1100);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def tit(c,s,y,z,col=WH,a=1):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>940: z*=940/w;font(c,z);w=c.text_extents(s)[4]
    c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.17);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(.30,.08,.12,.9*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def targa(c,s,x,y,z=40,col=WH,a=1):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4];rr(c,x-w/2-22,y-z*.98,w+44,z*1.45,z*.5);c.set_source_rgba(.24,.07,.11,.82*a);c.fill();text(c,s,x,y,z,col,a)
def nota(c,s='schema semplificato, non in scala'): targa(c,s,W/2,1312,28,WH,.85)
def sale(c,x,y,z,r,a=1,col=SA):
    c.save();c.translate(x,y);c.rotate(r);c.rectangle(-z,-z,2*z,2*z);rgba(c,col,a);c.fill_preserve();c.set_line_width(max(1.5,z*.22));rgba(c,(.85,.55,.55),a);c.stroke();c.restore()
def goccia(c,x,y,r,col=(.35,.78,.95),a=1):
    c.new_path();c.move_to(x,y-r*2);c.curve_to(x+r*.3,y-r*1.2,x+r,y-r*.7,x+r,y);c.arc(x,y,r,0,math.pi);c.curve_to(x-r,y-r*.7,x-r*.3,y-r*1.2,x,y-r*2);c.close_path();rgba(c,col,a);c.fill_preserve();c.set_line_width(2.5);rgba(c,WH,.75*a);c.stroke()
def solex(c,x,y,r,g):
    for i in range(14):
        an=i*math.pi/7+g*.25;c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,(1,.93,.62),.8);q=6*math.sin(g*3+i)
        c.move_to(x+(r+18)*math.cos(an),y+(r+18)*math.sin(an));c.line_to(x+(r+42+q)*math.cos(an),y+(r+42+q)*math.sin(an));c.stroke()
    c.arc(x,y,r,0,7);rgba(c,(1,.95,.68));c.fill()
def nube(c,x,y,s,col=(.98,.93,.92),a=1):
    c.push_group();c.new_path()
    for dx,dy,r in ((-110,14,52),(-46,-20,72),(36,-10,66),(104,16,48)): c.new_sub_path();c.arc(x+dx*s,y+dy*s,r*s,0,7)
    c.rectangle(x-112*s,y+4*s,218*s,60*s);rgba(c,col);c.fill();c.pop_group_to_source();c.paint_with_alpha(a)
def monte(c,P,col,neve=False):
    c.new_path();c.move_to(*P[0])
    for p in P[1:]: c.line_to(*p)
    c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,col);c.fill()
# paesaggio in sezione: monte a sinistra, fiume, mare a destra
ML=905                         # livello del mare
FI=[(255,640),(300,720),(290,775),(370,830),(400,880),(470,ML+4)]   # letto del fiume
fx=[p[1] for p in FI];
def fiume(u):
    s=np.linspace(0,1,len(FI));return float(np.interp(u,s,[p[0] for p in FI])),float(np.interp(u,s,[p[1] for p in FI]))
FD=[(470,ML),(520,1000),(600,1110),(720,1190),(880,1225),(1100,1235)]   # fondale
def fondo_y(x): return float(np.interp(x,[p[0] for p in FD],[p[1] for p in FD]))
SM=[]
for q in RN:
    x=500+580*q[0];yb=fondo_y(x)-20;y=ML+34+(yb-ML-34)*q[1]
    if yb>ML+50 and all(math.hypot(x-a,y-b)>27 for a,b in SM): SM.append((x,y))
SM=SM[:150]
def scena(c,g,n,sole=1,npiog=0,fsale=True):
    cielo(c);
    if sole: solex(c,880,620,58,g)
    monte(c,[(-60,1000),(80,690),(180,760),(330,560),(470,800),(620,ML+30),(620,1100),(-60,1100)],mix(R1,(1,.8,.6),.45))
    # mare
    c.rectangle(440,ML,W,460);q=C.LinearGradient(0,ML,0,1260);q.add_color_stop_rgb(0,*TE);q.add_color_stop_rgb(1,*TS);c.set_source(q);c.fill()
    c.new_path();c.move_to(440,ML+20)
    for i in range(33): x=440+i*20;c.line_to(x,ML-4+wave(x,g,7))
    c.line_to(W,ML+40);c.line_to(440,ML+40);c.close_path();rgba(c,TE);c.fill()
    c.set_line_width(7);rgba(c,(.80,1,.97),.9)
    for i in range(33): x=440+i*20;(c.line_to if i else c.move_to)(x,ML-4+wave(x,g,7))
    c.stroke()
    # roccia in primo piano: monte + fondale
    c.new_path();c.move_to(-10,560);c.line_to(60,600);c.line_to(120,540);c.line_to(200,650);c.line_to(255,635)
    for p in FI[1:]: c.line_to(*p)
    for p in FD: c.line_to(*p)
    c.line_to(1100,H);c.line_to(-10,H);c.close_path();q=C.LinearGradient(0,540,0,1400);q.add_color_stop_rgb(0,*R1);q.add_color_stop_rgb(.55,*R2);q.add_color_stop_rgb(1,*R3);c.set_source(q);c.fill_preserve();c.save();c.clip()
    for k in range(7):
        c.set_line_width(16);c.set_source_rgba(1,.72,.50,.13);y=700+k*110;c.move_to(-10,y);c.curve_to(300,y+60,600,y+140,1090,y+110);c.stroke()
    for q in RN[:70]: x=q[0]*W;y=580+q[1]*800;sale(c,x,y,5+4*q[2],q[3]*3,.55)
    c.restore()
    # fiume
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    for w,col in ((30,(.45,.86,.95)),(9,(.88,1,1))):
        c.set_line_width(w);rgba(c,col)
        if w<10: c.set_dash([40,46],-g*150)
        for i,p in enumerate(FI): (c.line_to if i else c.move_to)(p[0],p[1]-12)
        c.stroke();c.set_dash([])
    if fsale:
        for i in range(5): u=(g*.30+i/5)%1;x,y=fiume(u);sale(c,x,y-13,7,g*2+i)
    for i,(x,y) in enumerate(SM[:int(n)]): sale(c,x+7*math.sin(g*1.1+i),y+5*math.cos(g*1.4+i*2),8,g*.5+i)
def piove(c,g,x0,x1,y0,n,a=1,yf=None):
    for i in range(n):
        q=RN[i+200];x=x0+(x1-x0)*q[0];yb=yf(x) if yf else 700;u=(g*(.9+.3*q[1])+q[2])%1;y=y0+(yb-y0)*u;goccia(c,x,y,8,a=a)
def cresta(x): return float(np.interp(x,[-10,60,120,200,255,300,370,400,470],[560,600,540,650,635,720,825,875,900]))
def s0(c,t,g,s):
    scena(c,g,150,1);nube(c,150,512,.72)
    tit(c,'Perché il mare',300,112);tit(c,'è salato?',430,142,GI);t1=t_(0,1);a=ease((t-t1)/.3)
    targa(c,'fiume: dolce',250,1000,42,(.60,.93,1),a);targa(c,'mare: salato',810,800,42,GI,a);nota(c)
def lente(c,x,y,r,n,g,col1,col2,seed):
    c.save();c.arc(x,y,r,0,7);c.clip();q=C.LinearGradient(0,y-r,0,y+r);q.add_color_stop_rgb(0,*col1);q.add_color_stop_rgb(1,*col2);c.set_source(q);c.paint();k=0
    P=[]
    for q in RN[seed:]:
        if k>=n: break
        rr_=r*.88*math.sqrt(q[0]);a=q[1]*6.28;p=(x+rr_*math.cos(a),y+rr_*math.sin(a))
        if all(math.hypot(p[0]-b[0],p[1]-b[1])>33 for b in P): P.append(p);k+=1;sale(c,p[0]+6*math.sin(g*1.5+k),p[1]+6*math.cos(g*1.2+k*2),11,g*.8+k)
    c.set_line_width(12);rgba(c,WH,.35);c.arc(x,y,r-26,3.5,4.4);c.stroke();c.restore()
    c.arc(x,y,r,0,7);c.set_line_width(18);c.set_source_rgb(.36,.12,.16);c.stroke();c.arc(x,y,r-10,0,7);c.set_line_width(5);rgba(c,GI);c.stroke()
def s1(c,t,g,s):
    t1=t_(1,1);cielo(c,(.86,.40,.34),(.99,.72,.50))
    tit(c,'Sale nei fiumi?' if t<t1 else 'Troppo poco',310,108);tit(c,'Sì, un po\'' if t<t1 else 'per sentirlo',430,84,GI,ease((t-.9)/.3) if t<t1 else 1)
    z=pop(t/.45+.25);lente(c,290,850,225*z,2,g,(.62,.92,.97),(.30,.70,.85),40);z=pop((t-.15)/.45+.1);lente(c,790,850,225*z,70,g,TE,TS,140)
    targa(c,'fiume',290,1175,54,(.60,.93,1));targa(c,'mare',790,1175,54,GI);nota(c,'granelli di sale: schema semplificato')
# roccia vista da vicino
def prof(x,k): return 800+.16*x+26*math.sin(x*.012+1)+14*math.sin(x*.031)+k*(22+16*math.sin(x*.02))
def s2(c,t,g,s):
    t1=t_(2,1)
    if t<t1-.05:
        cielo(c,(.50,.36,.44),(.86,.62,.55));k=ease(t/3.2);nube(c,300,540,1.0,(.80,.74,.78));nube(c,760,520,1.15,(.86,.80,.83))
        c.new_path();c.move_to(-10,H)
        for i in range(56): x=-10+i*20;c.line_to(x,prof(x,k))
        c.line_to(1100,H);c.close_path();q=C.LinearGradient(0,800,0,1500);q.add_color_stop_rgb(0,*R1);q.add_color_stop_rgb(1,*R3);c.set_source(q);c.fill_preserve();c.save();c.clip()
        for j in range(5): c.set_line_width(26);c.set_source_rgba(1,.72,.50,.14);y=880+j*120;c.move_to(-10,y);c.curve_to(300,y+90,700,y+90,1090,y+230);c.stroke()
        for q in RN[:90]:
            x=q[0]*W;y=prof(x,1)+50+q[1]*620;y<1275 and sale(c,x,y,8+5*q[2],q[3]*3,.8)
        c.restore();c.set_line_width(20);rgba(c,(.50,.86,.95),.85)
        for i in range(56): x=-10+i*20;(c.line_to if i else c.move_to)(x,prof(x,k)-6)
        c.stroke()
        for i in range(34):
            q=RN[i+300];x=q[0]*W;yb=prof(x,k)-8;u=(g*1.25*(.8+.4*q[1])+q[2])%1;y=580+(yb-580)*u;goccia(c,x,y,12)
            if u>.9: c.arc(x,yb,60*(u-.9)*8,math.pi,0);c.set_line_width(4);rgba(c,WH,(1-u)*8);c.stroke()
        for i in range(13):
            q=RN[i+400];u=t*.42-q[0]*.7
            if u>0: x=q[1]*700+520*u;b=ease(u/.15);sale(c,x,prof(min(x,1100),k)+16-34*b,11,3*u+i,min(1,u*12))
        tit(c,'La pioggia',310,112);tit(c,'consuma le rocce',425,84,GI);nota(c,'schema semplificato')
    else:
        scena(c,g,40+30*ease((t-t1)/2),0);nube(c,140,512,.85,(.80,.74,.78));piove(c,g,10,250,545,16,yf=cresta)
        for i in range(9):
            u=(g*.45+i/9)%1;x,y=fiume(u);sale(c,x,y-14,10,g*3+i)
        tit(c,'Il fiume li porta',320,100);tit(c,'al mare',430,96,GI);nota(c)
def s3(c,t,g,s):
    t1=t_(3,1);scena(c,g,95,1)
    for i in range(22):
        q=RN[i+500];u=(t*.42*(.8+.5*q[1])+q[2])%1;x=530+520*q[0]+10*math.sin(g*2+i);y=ML-10-330*u;goccia(c,x,y,10,a=min(1,u*8)*(1-ease((u-.7)/.3))*ease(t/.5)*.95)
    nube(c,330,540,.62+.22*ease(t/3),a=ease((t-.8)/1))
    if t<t1: tit(c,'L\'acqua evapora',350,108,(.72,.96,1))
    else:
        tit(c,'Il sale resta',350,120,GI)
        c.save();c.translate(790,1050);z=1+.04*math.sin(g*5);c.scale(z,z);c.translate(-790,-1050);targa(c,'sale',790,1066,54,GI,ease((t-t1)/.25));c.restore()
    targa(c,'solo acqua',800,ML-60,38,(.72,.96,1),ease((t-.4)/.3));nota(c)
def s4(c,t,g,s):
    t1=t_(4,1)
    if t<t1-.05:
        k=min(1,t/(t1-.05));scena(c,g*1.6,15+135*k,1);nube(c,140,512,.8,(.88,.82,.84));piove(c,g*1.5,10,250,545,14,yf=cresta)
        # giro dell'acqua
        P=[(760,ML-60),(700,560),(420,500),(250,520)]
        for j in range(9):
            u=(t*.9+j/9)%1;v=1-u;x=v**3*P[0][0]+3*v*v*u*P[1][0]+3*v*u*u*P[2][0]+u**3*P[3][0];y=v**3*P[0][1]+3*v*v*u*P[1][1]+3*v*u*u*P[2][1]+u**3*P[3][1];goccia(c,x,y,11,a=min(1,u*6,v*6))
        tit(c,'Giro dopo giro',310,108);tit(c,'per milioni di anni',420,72,GI);nota(c)
    else:
        u=t-t1;cielo(c,(.86,.40,.34),(.99,.72,.50));c.rectangle(0,1190,W,H);c.set_source_rgb(*R2);c.fill();c.rectangle(0,1178,W,18);c.set_source_rgb(*R1);c.fill()
        # brocca con un chilo di mare
        x,y,w,h=130,720,330,458;c.rectangle(x+10,y+70,w-20,h-80);q=C.LinearGradient(0,y,0,y+h);q.add_color_stop_rgb(0,*TE);q.add_color_stop_rgb(1,*TS);c.set_source(q);c.fill()
        for i in range(48):
            q=RN[i+600];sale(c,x+34+(w-68)*q[0]+5*math.sin(g+i),y+100+(h-140)*q[1]+5*math.cos(g*1.3+i),7,g*.6+i)
        c.set_line_width(12);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,WH,.92);c.move_to(x-22,y-12);c.line_to(x,y+20);c.line_to(x,y+h-8);c.line_to(x+w,y+h-8);c.line_to(x+w,y);c.stroke();c.new_sub_path();c.arc(x+w,y+210,82,-math.pi/2,math.pi/2);c.stroke()
        targa(c,'1 kg di mare',x+w/2,670,42,(.72,.96,1))
        # bilancia con il sale
        k=ease((u-.7)/1.7);bx=780;rr(c,bx-190,1080,380,104,26);c.set_source_rgb(.36,.12,.16);c.fill();rr(c,bx-205,1050,410,26,13);c.set_source_rgb(.96,.88,.80);c.fill()
        rr(c,bx-92,1096,184,70,14);c.set_source_rgb(.10,.22,.22);c.fill();text(c,f'{round(35*k)} g',bx,1150,54,(.70,1,.75))
        hh=100*k**.5;ww=165*k**.5
        if k>0:
            c.new_path();c.move_to(bx-ww,1050);c.curve_to(bx-ww*.5,1050-hh*.3,bx-ww*.25,1050-hh,bx,1050-hh);c.curve_to(bx+ww*.25,1050-hh,bx+ww*.5,1050-hh*.3,bx+ww,1050);c.close_path();rgba(c,SA);c.fill_preserve();c.save();c.clip()
            for i in range(90): q=RN[i+650];sale(c,bx-170+340*q[0],1050-105*q[1],4,q[2]*3,.7)
            c.restore()
        if 0<k<1:
            for i in range(26): q=RN[i+700];v=(u*1.6+q[0])%1;sale(c,bx+(q[1]-.5)*46,700+(350-hh)*v,6,q[2]*9+u*4)
        if k<1: targa(c,'il suo sale',bx,670,42,GI)
        else: targa(c,'il suo sale',bx,670,42,GI)
        tit(c,'Circa 35 grammi',320,108,GI);tit(c,'di sale per chilo',430,72)
def s5(c,t,g,s):
    t1=t_(5,1);cielo(c,(.93,.50,.38),(1,.84,.62));solex(c,150,590,46,g);B=1240;S=620/155  # px per metro
    k=ease((t-.5)/(t1-.5+1.6));hs=155*S*k
    for x,w,m,col in ((70,150,28,(.52,.26,.30)),(240,120,60,(.60,.30,.32)),(700,140,45,(.56,.28,.31)),(860,150,75,(.50,.24,.29))):
        c.rectangle(x,B-m*S,w,m*S);rgba(c,col);c.fill()
        for i in range(int(w//34)):
            for j in range(int(m*S//30)): c.rectangle(x+10+i*34,B-m*S+10+j*30,16,14);c.set_source_rgba(1,.85,.55,.6);c.fill()
    # grattacielo di circa 40 piani
    x,w,m=430,190,150;c.rectangle(x,B-m*S,w,m*S);c.set_source_rgb(.36,.15,.22);c.fill()
    for j in range(40):
        for i in range(6): c.rectangle(x+14+i*28,B-m*S+4+j*15,18,9);c.set_source_rgba(1,.88,.60,.85 if RN[j*6+i][0]>.3 else .25);c.fill()
    # strato di sale
    if hs>2:
        c.new_path();c.move_to(0,B)
        for i in range(55): xx=i*20;c.line_to(xx,B-hs+5*math.sin(xx/60+1)+3*math.sin(xx/23))
        c.line_to(W,B);c.close_path();q=C.LinearGradient(0,B-hs,0,B);q.add_color_stop_rgba(0,1,.98,.95,.90);q.add_color_stop_rgba(1,.97,.86,.84,.90);c.set_source(q);c.fill_preserve();c.save();c.clip()
        for q in RN[:260]: sale(c,q[0]*W,B-q[1]*640,6,q[2]*3,.8)
        c.restore()
    for i in range(40):
        if k<1: q=RN[i+720];v=(g*1.1+q[0])%1;yy=480+(B-hs-480)*v;sale(c,q[1]*W,yy,7,g*3+i,.95)
    c.rectangle(0,B,W,H);c.set_source_rgb(*R3);c.fill()
    # righello
    c.set_line_width(8);rgba(c,(.36,.10,.16));c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(1030,B);c.line_to(1030,B-150*S);c.stroke()
    for mm in (0,50,100,150): c.move_to(1008,B-mm*S);c.line_to(1050,B-mm*S);c.stroke()
    for mm in (50,100,150): targa(c,f'{mm} m',935,B-mm*S+13,36)
    if t<t1: tit(c,'Tutto il sale',310,108);tit(c,'sparso sulla terra',420,76,GI)
    else: tit(c,'Oltre 150 metri',320,112,GI);tit(c,'come 40 piani',430,72)
def s6(c,t,g,s):
    k=ease(t/.7);scena(c,g,150,1);nube(c,150,512,.72+.13*k,mix((.98,.93,.92),(.80,.74,.78),k));piove(c,g,10,250,545,16,k,cresta)
    tit(c,'E ricomincia',350,120,GI);nota(c)
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('plop',.1,.18),('plop',T[1]['start']+.05,.12),('plop',T[1]['start']+.2,.14)]+[('plop',T[2]['start']+.35*k,.07) for k in range(7)]+[('ding',f(3,1)+.1,.06,880)]+[('ding',f(4,1)+.8+.22*k,.03,700+80*k) for k in range(8)]+[('plop',f(5,1)+1.5,.2),('ding',f(5,1)+1.5,.07,590)]+[('plop',T[6]['start']+.3*k,.08) for k in range(6)]
