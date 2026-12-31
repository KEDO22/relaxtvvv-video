from base import *
# orto sotto la pioggia: grigio ardesia, terra bagnata, muschio, viola geosmina
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): k=min(1,max(0,k)); return tuple(x*(1-k)+y*k for x,y in zip(a,b))
AR1,AR2,TE,TS,TC,MU,LI,VI,SC_=(.30,.38,.43),(.58,.67,.68),(.36,.23,.16),(.20,.12,.09),(.55,.38,.25),(.33,.50,.24),(.80,.92,.36),(.76,.50,1),(.10,.13,.15)
R=np.random.default_rng(77).uniform(0,1,(900,6))
def fondo(c,a,b):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def tit(c,s,y,z,col=WH,a=1):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>940: z*=940/w;font(c,z);w=c.text_extents(s)[4]
    c.new_path();c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.2);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,SC_,.92*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def targa(c,s,x,y,z=42,col=WH,a=1,fo=SC_):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4];rr(c,x-w/2-24,y-z*1.08,w+48,z*1.55,z*.6);rgba(c,fo,.93*a);c.fill();text(c,s,x,y,z,col,a)
def nota(c,s): targa(c,s,W/2,1316,30,WH,.85)
def cer(c,x,y,r,col,a=1): c.new_path();c.arc(x,y,max(.1,r),0,7);rgba(c,col,a);c.fill()
def bolla(c,x,y,r,a=1):
    cer(c,x,y,r,(1,1,1),.28*a);c.new_path();c.arc(x,y,r,0,7);c.set_line_width(max(2,r*.13));rgba(c,WH,.95*a);c.stroke();cer(c,x-r*.35,y-r*.38,r*.2,WH,a)
def pioggia(c,g,n,v,L,a,x0=0,x1=W,y0=0,y1=H,seed=0):
    c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(n):
        q=R[(i+seed)%900];y=y0+((q[1]+g*v*(.8+.4*q[2]))%1)*(y1-y0);x=x0+q[0]*(x1-x0);c.set_line_width(2.5+3*q[3]);rgba(c,(.86,.95,1),a*(.5+.5*q[4]));c.move_to(x,y);c.line_to(x,min(y1,y+L*(.7+.6*q[3])));c.stroke()
def terra(c,y,asc=0,prof=1300):
    """suolo poroso: grani irregolari con piccoli vuoti d'aria"""
    c.rectangle(0,y,W,prof);rgba(c,mix(TS,(.34,.21,.13),asc));c.fill()
    for j in range(16):
        for i in range(15):
            q=R[(j*15+i)%900];r=40+13*q[2];x=i*80-20+(j%2)*40+12*q[0];Y=y+34+j*70+10*q[1]
            if Y>H+60: continue
            c.save();c.translate(x,Y);c.rotate(q[3]*3);c.scale(1,.78);c.new_path();c.arc(0,0,r,0,7);c.restore();rgba(c,mix(mix(TE,TC,q[4]),(.80,.60,.40),.35*asc));c.fill();cer(c,x-r*.25,Y-r*.3,r*.22,(1,.85,.65),.16)
def cupola(c,x,y,rx,ry,a=1):
    """goccia appoggiata sul terreno"""
    c.new_path();c.move_to(x-rx,y);c.curve_to(x-rx*1.02,y-ry*.75,x-rx*.62,y-ry,x,y-ry);c.curve_to(x+rx*.62,y-ry,x+rx*1.02,y-ry*.75,x+rx,y);c.close_path()
    g=C.LinearGradient(0,y-ry,0,y);g.add_color_stop_rgba(0,.72,.93,1,.80*a);g.add_color_stop_rgba(1,.20,.55,.80,.80*a);c.set_source(g);c.fill_preserve();c.set_line_width(8);rgba(c,WH,.85*a);c.stroke()
    c.set_line_width(14);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,WH,.75*a);c.move_to(x-rx*.72,y-ry*.50);c.curve_to(x-rx*.62,y-ry*.72,x-rx*.48,y-ry*.80,x-rx*.36,y-ry*.85);c.stroke()
def tetto_y(u,ry): return ry*max(0,1-abs(u)**2.6)**.62   # altezza della cupola a distanza relativa u
def frizza(c,x,y,rx,ry,t,n=26,per=1.5,col=None,seme=0,k=1):
    """bolle dal fondo alla superficie, poi scoppio e spruzzi"""
    for i in range(n):
        q=R[(i+seme)%900];u=(q[0]*2-1)*.86;p=(t/per*(.8+.4*q[1])+q[2])
        if p<q[2]*.0+.0: continue
        p%=1;r=(12+20*q[3])*k;top=y-tetto_y(u,ry);X=x+u*rx*(1-.05*p)
        if p<.62:
            e=p/.62;Y=y-r-(y-r-top-r*.4)*e**1.3;bolla(c,X+5*math.sin(t*6+i),Y,r*(.45+.55*e))
        else:
            e=(p-.62)/.38;c.new_path();c.arc(X,top,r*(1+.9*e),math.pi*1.08,math.pi*1.92);c.set_line_width(5*(1-e)+1);rgba(c,WH,1-e);c.stroke()
            for m in range(5):
                a=-math.pi/2+(m-2)*.30+.2*(q[4]-.5);d=(60+230*k*(.5+.5*R[(i*5+m)%900][5]))*(1-(1-e)**2);cc=(.90,.98,1) if col is None or m%2==0 else col[(i+m)%len(col)]
                cer(c,X+d*math.cos(a)*.8,top+d*math.sin(a),(9-4*e)*(.7+.5*R[(i+m)%900][1])*k**.5,cc,(1-e**3))
def flute(c,x,y,g,a=1):
    c.save();c.translate(x,y);c.scale(.88,.88);c.set_line_width(9);c.set_line_join(C.LINE_JOIN_ROUND)
    c.new_path();c.move_to(-83,-560);c.curve_to(-88,-330,-70,-240,0,-215);c.curve_to(70,-240,88,-330,83,-560);c.close_path();gg=C.LinearGradient(0,-560,0,-215);gg.add_color_stop_rgba(0,1,.92,.52,.95*a);gg.add_color_stop_rgba(1,.93,.70,.22,.95*a);c.set_source(gg);c.fill()
    for i in range(24):
        q=R[i+60];p=(g*.55*(.7+.6*q[1])+q[2])%1;w=66*(1-.55*(1-p)**2);cer(c,(q[0]*2-1)*w*.8,-240-310*p,3+5*p*q[3]+2,(1,1,.95),.9)
    for i in range(12): cer(c,-70+i*12.7,-560+4*math.sin(i*2),10,(1,1,.95),.95)
    for i in range(9):
        q=R[i+90];p=(g*1.3+q[2])%1;cer(c,(q[0]*2-1)*66,-565-110*p*(1.6-p),4,(1,.97,.8),1-p)
    c.new_path();c.move_to(-78,-680);c.curve_to(-95,-330,-75,-235,0,-210);c.curve_to(75,-235,95,-330,78,-680);rgba(c,WH,.92);c.stroke();c.move_to(0,-210);c.line_to(0,-20);c.stroke();c.save();c.scale(1,.2);c.new_path();c.arc(0,-60,88,0,7);c.restore();rgba(c,WH,.4);c.fill_preserve();rgba(c,WH,.92);c.stroke();c.restore()
def s0(c,t,g,s):
    t1=t_(0,1);fondo(c,(.22,.30,.35),(.50,.60,.62));k=ease((t-t1+.25)/.45);pioggia(c,g,26,.5,60,.20)
    terra(c,1120);x=540-150*k;q=1-.26*k
    cupola(c,x,1128,455*q,430*q);frizza(c,x,1122,440*q,425*q,t+3,34,1.15,k=1.25*q)
    if k>0: flute(c,930+330*(1-k),1122,g)
    tit(c,'Questa goccia' if t<t1-.1 else 'Come',300,104);tit(c,'frizza!' if t<t1-.1 else 'lo spumante',440,150 if t<t1-.1 else 120,(.62,.92,1) if t<t1-.1 else (1,.86,.40))
    nota(c,'goccia molto ingrandita, al rallentatore')
def s1(c,t,g,s):
    t1=t_(1,1);fondo(c,AR1,AR2)
    # casa, siepe, orto
    for x,h in ((60,300),(700,360)):
        c.rectangle(x,1010-h,310,h+80);rgba(c,(.50,.57,.58));c.fill();c.new_path();c.move_to(x-30,1012-h);c.line_to(x+155,890-h);c.line_to(x+340,1012-h);c.close_path();rgba(c,(.42,.40,.42));c.fill()
        for a in (50,190): c.rectangle(x+a,1050-h,70,90);rgba(c,(.98,.86,.52));c.fill()
    for i in range(14): cer(c,i*86-10,1040+12*math.sin(i*3),74,mix(MU,(.24,.40,.22),i%2));
    c.rectangle(0,1080,W,900);rgba(c,TE);c.fill()
    for i in range(7): c.rectangle(0,1130+i*120,W,26);rgba(c,TS,.5);c.fill()
    pioggia(c,g,95,1.5,70,.7,y1=1240)
    for i in range(26):
        q=R[i+200];p=(g*1.6+q[2])%1;c.save();c.translate(q[0]*W,1130+q[1]*190);c.scale(1,.35);c.new_path();c.arc(0,0,8+34*p,0,7);c.restore();c.set_line_width(4);rgba(c,(.85,.95,1),.7*(1-p));c.stroke()
    # persona con ombrello che annusa
    b=6*math.sin(g*2.4);c.save();c.translate(560,1240);c.scale(.83,.83);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    for x in (-34,34): c.set_line_width(42);rgba(c,(.20,.28,.42));c.move_to(x,-170);c.line_to(x,-40);c.stroke();rr(c,x-28,-70,72,70,18);rgba(c,(.92,.36,.26));c.fill()
    rr(c,-82,-400+b*.4,164,250,58);rgba(c,(.95,.74,.22));c.fill()
    c.set_line_width(12);rgba(c,(.32,.24,.22));c.move_to(120,-290);c.line_to(120,-640);c.stroke();c.set_line_width(40);rgba(c,(.88,.64,.16));c.move_to(60,-350);c.line_to(118,-300);c.stroke()
    c.set_line_width(38);c.move_to(-62,-350);c.line_to(-88,-235);c.stroke();cer(c,120,-300,24,(.94,.73,.58));cer(c,-90,-222,22,(.94,.73,.58))
    c.save();c.translate(-4,-462+b*.6);c.rotate(-.12);cer(c,0,0,74,(.94,.73,.58));c.new_path();c.arc(4,-8,80,math.pi*.95,math.pi*2.02);c.close_path();rgba(c,(.30,.18,.13));c.fill()
    c.set_line_width(6);rgba(c,(.25,.14,.12))
    for x in (-46,-6): c.new_path();c.arc(x,4,11,.2,2.9);c.stroke()
    c.new_path();c.move_to(-30,8);c.curve_to(-46,30,-44,34,-26,34);rgba(c,(.80,.52,.40));c.stroke();c.new_path();c.arc(-24,46,15,.3,2.4);rgba(c,(.62,.26,.24));c.stroke();c.restore()
    c.new_path();c.arc(120,-590,250,math.pi,0)
    for i in range(4): c.curve_to(370-i*125,-630,245-i*125,-630,245-i*125,-590)
    c.close_path();rgba(c,(.90,.30,.25));c.fill();c.new_path();c.move_to(120,-840);c.curve_to(30,-800,-5,-700,-5,-590);c.curve_to(20,-622,100,-622,120,-590);c.curve_to(145,-622,220,-622,245,-590);c.curve_to(245,-700,210,-800,120,-840);c.close_path();rgba(c,(1,.93,.84));c.fill();c.restore()
    # fili di profumo verso il naso
    for i in range(3):
        c.new_path()
        for j in range(26): u=j/25;c.line_to(150+330*u,1190-i*45-330*u**1.4+18*math.sin(u*9-g*3+i*2))
        c.set_line_width(12);rgba(c,mix(VI,LI,i/2),.75*ease((t-.6)/.6));c.stroke()
    targa(c,'la domanda di ieri',W/2,215,44,SC_,1,LI);tit(c,'Perché la pioggia',325,100,WH,ease((t-t1+.15)/.25));tit(c,'profuma?',430,112,LI,ease((t-t1-.4)/.25))
def foglia(c,x,y,a,L,col):
    c.save();c.translate(x,y);c.rotate(a);c.new_path();c.move_to(0,0);c.curve_to(L*.3,-L*.34,L*.75,-L*.26,L,0);c.curve_to(L*.75,L*.26,L*.3,L*.34,0,0);rgba(c,col);c.fill();c.set_line_width(5);rgba(c,mix(col,WH,.35));c.move_to(6,0);c.line_to(L*.88,0);c.stroke();c.restore()
def s2(c,t,g,s):
    """sezione del suolo in una giornata asciutta"""
    t1=t_(2,1);tb=t1+1.55;fondo(c,(.55,.70,.72),(.94,.84,.62));Y=880;cer(c,900,590,70,(1,.93,.62));terra(c,Y,1)
    for x,h,n in ((210,330,4),(560,250,3),(850,210,3)):
        c.set_line_width(15);rgba(c,(.30,.45,.22));w=5*math.sin(g*1.4+x);c.new_path();c.move_to(x,Y+6);c.curve_to(x,Y-h*.5,x+w,Y-h*.7,x+w,Y-h);c.stroke()
        for i in range(n):
            y=Y-h+i*h/(n+.6)
            for d in (0,math.pi): foglia(c,x+w*(1-i/n),y,(-.35+.05*math.sin(g*1.7+i)) if d==0 else math.pi+.35,105+12*i,mix(MU,(.50,.66,.28),(i%2)*.8))
    # oli: goccioline che scendono dalle foglie e restano sui grani
    k=ease((t-t1+.15)/.3)
    for i in range(24):
        q=R[i+300];p=(t-t1+.1-q[2]*1.6)/1.0;x0=[210,560,850][i%3]+(q[0]*2-1)*120;ye=Y+10+q[1]*70
        if p>0: y=(Y-230+q[3]*120)*(1-ease(p))+ye*ease(p);cer(c,x0,y,12,LI);cer(c,x0-4,y-4,4,WH,.8)
    # batteri filamentosi (Streptomyces) e geosmina
    kb=ease((t-tb+.4)/.8)
    for m,(x,y) in enumerate(((190,1105),(545,1150),(880,1095))):
        c.set_line_cap(C.LINE_CAP_ROUND)
        for b in range(7):
            a=b*.9+m;c.new_path();c.move_to(x,y);L=(80+34*R[m*7+b][1])*kb
            for j in range(1,9): u=j/8;c.line_to(x+L*u*math.cos(a+.5*u*math.sin(b*2+m)),y+L*u*math.sin(a+.5*u*math.sin(b*2+m))*.75)
            c.set_line_width(13);rgba(c,(1,.95,.86),kb);c.stroke()
        for i in range(9):
            q=R[m*9+i+400];p=(t-tb-.15*i)/1.6
            if p>0: a=q[0]*6.28;d=(40+110*q[1])*ease(p);cer(c,x+d*math.cos(a),y+d*math.sin(a)*.8+3*math.sin(g*4+i),11,VI);cer(c,x+d*math.cos(a)-3,y+d*math.sin(a)*.8-4,3.5,WH,.8)
    if t<t1-.05: tit(c,'Il profumo',300,110);tit(c,'era già a terra',425,104,LI)
    else: tit(c,'Oli delle piante',300,100,LI);tit(c,'+ geosmina',430,112,VI,ease((t-tb+.1)/.3))
    targa(c,'oli delle piante',300,835,38,SC_,k*(1-ease((t-tb+.2)/.3)),LI);targa(c,'batteri del suolo',W/2,1250,40,SC_,ease((t-tb-.6)/.3),VI);nota(c,'ingrandito, schema semplificato')
def s3(c,t,g,s):
    """impatto, bolle intrappolate, scoppio"""
    t1=t_(3,1);fondo(c,(.26,.35,.40),(.55,.65,.66));pioggia(c,g*.3,18,.5,60,.22);Y=1080;ti=.62;terra(c,Y)
    for i in range(16): q=R[i+520];cer(c,130+i*55,Y-2-6*q[1],11,LI if i%2 else VI)
    if t<ti:
        y=420+(Y-130-420)*(t/ti)**1.6;c.save();c.translate(540,y);c.scale(1,1+.06*math.sin(t*22));c.new_path();c.arc(0,0,130,0,7);c.restore();q=C.RadialGradient(495,y-50,10,540,y,135);q.add_color_stop_rgba(0,.92,1,1,.95);q.add_color_stop_rgba(1,.26,.62,.86,.9);c.set_source(q);c.fill_preserve();c.set_line_width(7);rgba(c,WH,.85);c.stroke()
    else:
        u=t-ti;o=math.exp(-3*u)*math.cos(13*u);rx=360+50*(1-math.exp(-5*u))-70*o;ry=250+110*o*1.0;cupola(c,540,Y+6,rx,ry)
        for i in range(12):
            a=-math.pi*(.06+.88*i/11);d=260+420*u
            if u<.55: cer(c,540+rx*.9*math.cos(a)+d*.4*math.cos(a),Y-40+d*.55*math.sin(a)+500*u*u,13*(1-u/.55),(.80,.94,1))
        T1=t1+.05
        for i in range(30):
            q=R[i+560];x=540+(q[0]*2-1)*rx*.84;un=(x-540)/rx;top=Y-tetto_y(un,ry);r=13+17*q[3];n0=.15+.9*q[2]
            if u<n0: continue
            rs=T1+.15+q[1]*2.4   # inizio salita
            gr=ease((u-n0)/.6)
            if t<rs: bolla(c,x,Y-r*.7,r*gr);continue
            p=(t-rs)/.55
            if p<1: bolla(c,x+4*math.sin(t*9+i),Y-r*.7-(Y-r*1.1-top)*ease(p),r)
            else:
                e=min(1,(p-1)/1.5)
                if e<1:
                    c.new_path();c.arc(x,top,r*(1+e*2),math.pi*1.05,math.pi*1.95);c.set_line_width(6*(1-e)+.5);rgba(c,WH,1-e);c.stroke()
                    for m in range(8):
                        a=-math.pi/2+(m-3.5)*.17;d=(110+300*R[(i*8+m)%900][5])*(1-(1-e)**2.2);cer(c,x+d*math.cos(a)+30*e*e,top+d*math.sin(a),(12-5*e),(LI,VI,(.92,.99,1))[(m+i)%3],1-e**4)
    if t<t1-.05: tit(c,'Bolle d\'aria',300,116);tit(c,'intrappolate',425,108,(.62,.92,1),ease((t-1.3)/.3))
    else: tit(c,'Scoppiano e',300,104);tit(c,'spruzzano profumo',425,100,LI,ease((t-t1-.9)/.3))
    targa(c,'oli',300,1236,38,SC_,1,LI);targa(c,'geosmina',480,1236,38,SC_,1,VI);targa(c,'bolle d\'aria',745,1236,38,SC_,1,(.80,.95,1));nota(c,'molto ingrandito, schema semplificato')
def s4(c,t,g,s):
    """un granello viola tra tantissimi grigi, verso un naso"""
    t1=t_(4,1);fondo(c,(.16,.12,.24),(.32,.26,.42))
    # profilo rivolto a sinistra
    c.save();c.translate(0,20);c.new_path();c.move_to(W+20,470);c.line_to(800,470);c.curve_to(745,540,735,600,742,655);c.curve_to(720,735,650,805,598,868);c.curve_to(572,908,610,940,668,938);c.curve_to(700,940,706,960,690,990);c.curve_to(650,1010,640,1040,672,1062);c.curve_to(640,1085,650,1120,690,1128);c.curve_to(700,1200,740,1270,850,1262);c.line_to(W+20,1240);c.close_path()
    gg=C.LinearGradient(590,0,W,0);gg.add_color_stop_rgb(0,.98,.78,.62);gg.add_color_stop_rgb(1,.86,.60,.46);c.set_source(gg);c.fill();c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,(.60,.34,.28));c.new_path();c.move_to(700,925);c.curve_to(735,905,735,860,700,850);c.stroke();c.move_to(672,1062);c.curve_to(710,1066,740,1056,765,1040);c.stroke()
    c.save();c.translate(650,925);c.rotate(.12);c.scale(1,.42);cer(c,0,0,30,(.42,.20,.18));c.restore();c.new_path();c.arc(840,690,44,.35,2.6);c.set_line_width(11);rgba(c,(.30,.16,.18));c.stroke();c.set_line_width(20);c.move_to(775,600);c.curve_to(820,565,880,570,920,595);c.stroke();c.restore()
    # aria: puntini che corrono verso la narice
    for i in range(330):
        q=R[i+80];p=(g*.24*(.8+.4*q[2])+q[3])%1;x0=-60+q[0]*520;y0=500+q[1]*790;e=p**1.6;x=x0*(1-e)+640*e;y=y0*(1-e)+955*e
        if x<590 or y>945: cer(c,x,y,5+3*q[4],(.86,.88,.96),.55*min(1,p*6)*(1-p**6))
    p=(t%2.15)/2.15;e=ease(p)**1.2;x=70*(1-e)+642*e;y=690*(1-e)+958*e-60*math.sin(p*6.28)*(1-p);z=1-ease((p-.88)/.12)
    qg=C.RadialGradient(x,y,0,x,y,110);qg.add_color_stop_rgba(0,*VI,.7*z);qg.add_color_stop_rgba(1,*VI,0);c.set_source(qg);c.new_path();c.arc(x,y,110,0,7);c.fill();cer(c,x,y,25*(.5+.5*z),VI,z);cer(c,x-8,y-9,7,WH,z)
    targa(c,'geosmina',max(150,x),y-54,36,SC_,z*(1-ease((x-420)/90)),VI)
    if t<t1-.05: tit(c,'Al naso',300,112);tit(c,'basta pochissimo',425,100,VI)
    else: tit(c,'Meno di 1',305,136,VI);tit(c,'su 1.000.000.000',430,104,WH,ease((t-t1-.6)/.25))
    nota(c,'puntini simbolici, non in scala')
def s5(c,t,g,s):
    """confronto: pioggia leggera e acquazzone"""
    Y=1060
    for k in (0,1):
        c.save();c.rectangle(k*544,0,536,H);c.clip();fondo(c,(.52,.63,.64) if k==0 else (.18,.23,.29),(.74,.80,.74) if k==0 else (.32,.38,.44))
        for i in range(7): cer(c,k*544+20+i*85,560+16*math.sin(i*2.2+g*.4),70+12*(i%3),(.86,.90,.90) if k==0 else (.36,.41,.47))
        terra(c,Y)
        if k==0: pioggia(c,g,13,.75,34,.95,0,536,600,Y,40)
        else: pioggia(c,g,75,2.6,130,.9,544,W,600,Y,150)
        for i in range(9 if k==0 else 13):
            q=R[i+620+40*k];per=.95 if k==0 else .42;p=(g/per+q[2])%1;x=k*544+40+q[0]*456;c.save();c.translate(x,Y);c.scale(1,.3);c.new_path();c.arc(0,0,16+30*p,0,7);c.restore();c.set_line_width(5);rgba(c,WH,.7*(1-p));c.stroke()
            for m in range(10 if k==0 else 1):
                a=-math.pi/2+(m-4.5)*.16 if k==0 else -1.3-.5*q[4];d=(90+210*R[(i*10+m+int(g/per+q[2])*7)%900][5])*(1-(1-p)**2);cer(c,x+d*math.cos(a),Y+d*math.sin(a),11-4*p,(LI,VI,(.95,1,1))[(m+i)%3],1-p**3)
        c.restore()
    c.rectangle(536,480,8,850);rgba(c,WH,.95);c.fill()
    tit(c,'Più spruzzi in aria',300,96);tit(c,'con pioggia leggera',420,94,LI,ease((t-.35)/.25))
    q=ease((t-.1)/.25);targa(c,'leggera',268,1170,52,SC_,q,LI);targa(c,'acquazzone',812,1170,52,WH,q,(.24,.32,.42));nota(c,'schema semplificato')
def fenicottero(c,x,y,z,col,g,piccolo=0,fl=1):
    c.save();c.translate(x,y);c.scale(z*fl,z);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);sc=mix(col,(.35,.10,.20),.25);lg=(.45,.42,.44) if piccolo else (.96,.42,.50);b=4*math.sin(g*1.7+x)
    LL=95 if piccolo else 300
    c.set_line_width(20 if piccolo else 13);rgba(c,lg);c.move_to(-12,-LL);c.line_to(-16,0);c.move_to(24,-LL);c.line_to(26,0);c.stroke()
    if not piccolo: cer(c,-14,-LL*.52,12,lg);cer(c,25,-LL*.52,12,lg)
    c.save();c.translate(0,-LL-62+b*.4);c.scale(1.35,.86);cer(c,0,0,95,col);c.restore()
    c.new_path();c.move_to(40,-LL-110+b*.4);c.curve_to(-40,-LL-125,-150,-LL-60,-175,-LL-8);c.curve_to(-90,-LL+5,30,-LL-10,40,-LL-110+b*.4);rgba(c,mix(col,WH,.25) if not piccolo else mix(col,WH,.3));c.fill()
    w=30 if piccolo else 32;c.set_line_width(w);rgba(c,col)
    if piccolo: c.move_to(95,-LL-80);c.curve_to(150,-LL-110,110,-LL-170,130,-LL-200+b);hx,hy,hr=135,-LL-215+b,48
    else: c.move_to(100,-LL-70);c.curve_to(260,-LL-90,60,-LL-260,150,-LL-390+b);hx,hy,hr=168,-LL-402+b,42
    c.stroke();cer(c,hx,hy,hr,col)
    bk=(.38,.36,.38) if piccolo else (1,.90,.86)
    if piccolo: c.new_path();c.move_to(hx+34,hy-20);c.line_to(hx+92,hy+12);c.line_to(hx+34,hy+22);c.close_path();rgba(c,bk);c.fill()
    else:
        c.new_path();c.move_to(hx+28,hy-28);c.curve_to(hx+80,hy-14,hx+94,hy+20,hx+72,hy+70);c.curve_to(hx+52,hy+50,hx+40,hy+28,hx+26,hy+26);c.close_path();rgba(c,bk);c.fill();c.new_path();c.move_to(hx+86,hy+22);c.curve_to(hx+88,hy+40,hx+82,hy+56,hx+72,hy+70);c.curve_to(hx+60,hy+58,hx+54,hy+46,hx+48,hy+36);c.close_path();rgba(c,(.12,.10,.14));c.fill()
    cer(c,hx+10,hy-10,8,(1,.92,.55) if not piccolo else (.1,.1,.1));cer(c,hx+10,hy-10,4.5,(.1,.05,.08));c.restore()
def s6(c,t,g,s):
    """la domanda di domani: laguna, adulti rosa e pulcino grigio"""
    t1=t_(6,1);fondo(c,(.36,.66,.70),(.70,.88,.80));RS=(1,.52,.62)
    for i in range(9): cer(c,i*140-20,930,92+20*(i%3),(.30,.56,.50))
    c.rectangle(0,920,W,1100);rgba(c,(.42,.76,.76));c.fill()
    for i in range(34):
        q=R[i+700];c.set_line_width(6);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,WH,.4);x=(q[0]*W+g*14)%W;y=945+q[1]*900;c.move_to(x,y);c.line_to(x+50+50*q[2],y);c.stroke()
    fenicottero(c,120,1010,.55,mix(RS,WH,.15),g);fenicottero(c,985,1005,.52,mix(RS,WH,.15),g+2,0,-1);
    e=pop(t/.5);fenicottero(c,330,1165+60*(1-e),.93,RS,g+1)
    k=ease((t-t_(6,0)-1.75)/.35)
    if k>0: fenicottero(c,775,1165+70*(1-pop((t-t_(6,0)-1.75)/.45)),1.0,(.72,.72,.74),g*1.6,1,-1);targa(c,'appena nato: grigio',760,1235-10,38,WH,k,(.34,.36,.40))
    for x,r in ((330,150),(765,120)):
        for j in range(2): p=(g*.4+j*.5)%1;c.save();c.translate(x,1168);c.scale(1,.18);c.new_path();c.arc(0,0,r*(.4+.8*p),0,7);c.restore();c.set_line_width(5);rgba(c,WH,.6*(1-p));c.stroke()
    tit(c,'Perché i fenicotteri',300,96);tit(c,'sono rosa?',425,132,(1,.66,.74),ease((t-.9)/.25))
    q=ease((t-t1)/.3)
    if q>0: rr(c,60,1180,960,150,40);rgba(c,SC_,.96*q);c.fill();text(c,'Tu che dici?',W/2,1240,52,(1,.72,.78),q);text(c,'Iscriviti: domani la risposta',W/2,1304,46,WH,ease((t-t1-.7)/.3))
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('plop',.05+.17*k,.10) for k in range(12)]+[('ding',f(0,1),.07,1240),('ding',f(0,1)+.12,.05,1660),('plop',T[1]['start']+.1,.2),('ding',f(1,1)+.4,.06,830)]+[('plop',f(2,1)+.2*k,.09) for k in range(6)]+[('ding',f(2,1)+1.5+.22*k,.03,620+60*k) for k in range(6)]+[('plop',T[3]['start']+.62,.34)]+[('plop',f(3,1)+.7+.17*k,.10) for k in range(14)]+[('ding',f(4,1),.07,990),('ding',f(4,1)+.6,.06,1320),('plop',T[5]['start']+.1,.22),('plop',T[6]['start']+.05,.2),('plop',f(6,0)+1.75,.24),('ding',f(6,1),.07,880),('ding',f(6,1)+.7,.08,1320)]
