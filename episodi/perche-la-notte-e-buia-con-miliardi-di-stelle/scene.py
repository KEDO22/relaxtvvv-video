from base import *
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): k=min(1,max(0,k)); return tuple(x*(1-k)+y*k for x,y in zip(a,b))
# notte color melanzana, luce oro e bianco, accenti magenta
ME,MS,PR,OR_,LU,MG=(.23,.09,.30),(.09,.03,.14),(.48,.22,.52),(1,.78,.28),(1,.96,.80),(1,.36,.62)
R=np.random.default_rng(101).uniform(0,1,(900,6))
def fondo(c,a,b,m=None):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a)
    if m: g.add_color_stop_rgb(.55,*m)
    g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def tit(c,s,y,z,col=WH,a=1,bo=MS):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>940: z*=940/w;font(c,z);w=c.text_extents(s)[4]
    c.new_path();c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.20);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,bo,.95*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def targa(c,s,x,y,z=42,col=WH,a=1,fo=MS):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4];rr(c,x-w/2-24,y-z*1.08,w+48,z*1.55,z*.6);rgba(c,fo,.93*a);c.fill();text(c,s,x,y,z,col,a)
def nota(c,s): targa(c,s,W/2,1316,30,WH,.85)
def alone(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.4,*col,a*.35);g.add_color_stop_rgba(1,*col,0);c.new_path();c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def sole(c,x,y,r,k=1):
    q=C.RadialGradient(x,y,0,x,y,r);q.add_color_stop_rgb(0,1,1,.96);q.add_color_stop_rgb(.7,1,.95,.70);q.add_color_stop_rgb(1,1,.84,.42);c.new_path();c.arc(x,y,r,0,7);c.set_source(q);c.fill()
def tetti(c,g,l,occh=1):
    """terrazza sui tetti; l=1: cielo accecante, l=0: notte normale"""
    A,B=mix((.10,.04,.16),(.55,.26,.34),l),mix((.15,.06,.22),(.78,.44,.40),l)
    for i in range(7):
        x=i*170-40;h=150+130*R[i][0];c.rectangle(x,1090-h,150,1000);rgba(c,mix(A,(1,.90,.70),.25*l));c.fill()
        for j in range(3):
            for q in range(2):
                on=R[i*7+j*2+q+20][1]>.45;c.rectangle(x+28+q*62,1090-h+30+j*70,34,42);rgba(c,(1,.80,.40) if on and l<.5 else mix(MS,(.40,.16,.24),l));c.fill()
    # campanile con orologio: mezzanotte
    c.rectangle(770,640,190,1000);rgba(c,B);c.fill();c.new_path();c.move_to(745,645);c.line_to(865,520);c.line_to(985,645);c.close_path();rgba(c,mix((.30,.08,.22),(.85,.30,.30),l));c.fill()
    c.new_path();c.arc(865,745,72,0,7);rgba(c,(1,.97,.90));c.fill_preserve();c.set_line_width(10);rgba(c,MS);c.stroke()
    c.set_line_cap(C.LINE_CAP_ROUND)
    for a in range(12): b=a*math.pi/6;c.new_path();c.arc(865+56*math.cos(b),745+56*math.sin(b),4,0,7);rgba(c,MS);c.fill()
    for L,w,a in ((34,10,-.02),(50,6,-.06+.004*g)): c.set_line_width(w);rgba(c,MS);c.move_to(865,745);c.line_to(865+L*math.sin(a),745-L*math.cos(a));c.stroke()
    # terrazza e sdraio
    c.rectangle(0,1160,W,900);rgba(c,mix((.17,.07,.23),(.93,.62,.46),l));c.fill();c.rectangle(0,1160,W,18);rgba(c,mix((.32,.16,.38),(1,.80,.60),l));c.fill()
    c.save();c.translate(330,1150);c.set_line_join(C.LINE_JOIN_ROUND)
    c.set_line_width(16);rgba(c,mix((.40,.22,.30),(.62,.30,.20),l));c.move_to(-190,-170);c.line_to(-70,-40);c.line_to(200,-40);c.move_to(-90,-40);c.line_to(-110,60);c.move_to(170,-40);c.line_to(190,60);c.stroke()
    sk=mix((.60,.40,.42),(.96,.74,.56),l);c.set_line_width(56);rgba(c,mix((.45,.12,.30),MG,l));c.move_to(-130,-150);c.line_to(-55,-80);c.stroke();c.set_line_width(38);rgba(c,mix((.20,.20,.42),(.20,.45,.75),l));c.move_to(-50,-76);c.line_to(60,-84);c.stroke();c.set_line_width(28);rgba(c,sk);c.move_to(60,-84);c.line_to(185,-68);c.line_to(196,-98);c.stroke()
    c.move_to(-120,-140);c.set_line_width(24);c.line_to(-60,-150-6*math.sin(g*2));c.line_to(-10,-110);c.stroke()
    c.translate(-172,-222);c.rotate(-.55);c.new_path();c.arc(0,0,48,0,7);rgba(c,sk);c.fill();c.new_path();c.arc(0,0,51,math.pi*.98,math.pi*1.88);c.line_to(20,-20);c.close_path();rgba(c,(.25,.10,.12));c.fill()
    if occh>0: rr(c,2,-14-60*(1-occh),50,26,9);rgba(c,(.05,.02,.06));c.fill();c.set_line_width(6);c.move_to(4,-6-60*(1-occh));c.line_to(-36,-8-60*(1-occh));rgba(c,(.05,.02,.06));c.stroke();c.set_line_width(4);rgba(c,WH,.8);c.move_to(12,-6-60*(1-occh));c.line_to(24,-9-60*(1-occh));c.stroke()
    else: c.new_path();c.arc(26,-2,6,0,7);rgba(c,(.08,.03,.08));c.fill()
    c.set_line_width(6);rgba(c,(.55,.18,.22));c.new_path();c.arc(28,16,13,.2,1.9);c.stroke();c.restore()
def stelle(c,g,a=1,n=120,y1=1000):
    for i in range(n): c.new_path();c.arc(R[i][0]*W,R[i][1]*y1,1.6+3*R[i][2]**3,0,7);rgba(c,LU,a*(.35+.6*R[i][3])*(.85+.15*math.sin(g*3+i)));c.fill()
def abbaglio(c,g,k=1):
    """ogni punto del cielo e coperto da una stella"""
    fondo(c,(1,.90,.55),(1,.86,.52));r=58
    for j in range(24):
        for i in range(13): x=i*r*1.52+(j%2)*r*.76-20;y=j*r*1.30-20;sole(c,x+3*math.sin(g*2+i+j),y+3*math.cos(g*2+i*2),r*(1+.06*math.sin(g*5+i*3+j*5)))
def s0(c,t,g,s):
    t1=t_(0,1);k=ease((t+.32)/.45)
    fondo(c,(.12,.04,.20),ME);stelle(c,g,1-k)
    if k>0:
        c.push_group();abbaglio(c,g);c.pop_group_to_source();c.paint_with_alpha(k)
        for i in range(12):
            a=i*math.pi/6+g*.12;c.new_path();c.move_to(540,560);c.line_to(540+1500*math.cos(a-.07),560+1500*math.sin(a-.07));c.line_to(540+1500*math.cos(a+.07),560+1500*math.sin(a+.07));c.close_path();rgba(c,WH,.20*k);c.fill()
    tetti(c,g,k,1)
    if t<t1-.05: tit(c,'È mezzanotte',300,108);tit(c,'e il cielo acceca',425,96,OR_)
    else: tit(c,'Se l\'universo fosse',290,88);tit(c,'infinito ed eterno',415,96,OR_)
    nota(c,'scena immaginaria')
def cordino(c,g,y): 
    c.set_line_width(7);rgba(c,OR_);c.move_to(72,-10);c.line_to(72,y);c.stroke();c.new_path();c.arc(72,y+20,24,0,7);rgba(c,OR_);c.fill_preserve();c.set_line_width(5);rgba(c,WH);c.stroke()
def s1(c,t,g,s):
    t1=t_(1,1);l=1-ease((t-.35)/.12)
    if l>0: abbaglio(c,g)
    if l<1:
        c.push_group();fondo(c,(.10,.03,.17),(.32,.12,.38));stelle(c,g);c.pop_group_to_source();c.paint_with_alpha(1-l)
    cordino(c,g,690+(90*math.sin(math.pi*min(1,t/.7)) if t<.7 else 14*math.sin((t-.7)*9)*math.exp(-2*(t-.7))));tetti(c,g,l,1-ease((t-1.2)/.4))
    targa(c,'la domanda di ieri',W/2,225,46,MS,1,OR_);tit(c,'Perché la notte',345,104,WH,ease((t-.35)/.2));tit(c,'è buia?',475,136,MG,ease((t-t1+.1)/.25))
# bosco in prospettiva: file di tronchi sempre piu lontane, finche non resta un varco
def bosco(c,n,g,dx=0):
    fondo(c,(1,.80,.42),(1,.62,.34),(1,.88,.62));hz=930
    for L in range(int(math.ceil(n)),0,-1):
        z=1+(L-1)*.62;a=ease(n-L+1);col=mix((.16,.05,.18),(.66,.34,.44),min(1,(L-1)/11));w=112/z;q=np.random.default_rng(300+L);m=int(3+2.6*z);yb=hz+330/z
        c.new_path();c.rectangle(-20,yb-6,W+40,H);rgba(c,mix((.22,.08,.20),(.80,.44,.44),min(1,(L-1)/11)),a);c.fill()
        for i in range(m):
            x=((i+.15+.7*q.uniform())/m*1400+dx/z)%1400-160;c.new_path();c.move_to(x-w*.42,470);c.curve_to(x-w*.40,700,x-w*.5,yb-60/z,x-w*.8,yb+8);c.line_to(x+w*.8,yb+8);c.curve_to(x+w*.5,yb-60/z,x+w*.40,700,x+w*.42,470);c.close_path();rgba(c,col,a);c.fill()
            if L<4:
                c.set_line_width(5/z);rgba(c,mix(col,(1,.6,.5),.25),a)
                for k in range(4): c.move_to(x-w*.25+k*w*.16,500+60*k);c.line_to(x-w*.28+k*w*.17,620+70*k);c.stroke()
    # chioma e titoli su fascia scura
    c.new_path();c.move_to(0,0);c.line_to(W,0);c.line_to(W,500)
    for i in range(13): x=W-i*90;c.curve_to(x,560,x-90,560,x-90,500)
    c.close_path();rgba(c,(.20,.06,.22));c.fill()
def s2(c,t,g,s):
    t1=t_(2,1);n=2+3*ease(t/1.3)+13*ease((t-t1+.3)/1.7);bosco(c,n,g,-60*t)
    if t>t1+.1:
        u=t-t1-.1;x=540+190*math.sin(u*2.2);y=800;c.new_path();c.arc(x,y,92,0,7);c.set_line_width(14);rgba(c,OR_);c.stroke();c.set_line_width(10)
        for a in range(4): b=a*math.pi/2;c.move_to(x+92*math.cos(b),y+92*math.sin(b));c.line_to(x+124*math.cos(b),y+124*math.sin(b));c.stroke()
    if t<t1-.05: tit(c,'Un bosco',300,120);tit(c,'senza fine',430,120,OR_)
    else: tit(c,'Ovunque guardi,',300,104);tit(c,'un tronco',430,130,OR_,ease((t-t1-.8)/.3))
# gusci di stelle: raggio ~1/d e numero ~d^2, ogni guscio copre la stessa area di cielo
SH=[]
for L in range(1,15):
    q=np.random.default_rng(700+L);n=int(3.2*L*L);SH.append((92/L,q.uniform(0,1,(n,2))))
def s3(c,t,g,s):
    fondo(c,(.08,.02,.14),(.20,.07,.27));T2=s['end']-s['start'];n=1+13*min(1,(t+.1)/(T2-.9))**1.25
    a0=ease((n-9)/5)
    c.save();c.rectangle(0,0,W,H);c.clip();c.rectangle(0,0,W,H);rgba(c,(1,.88,.55), .97*a0);c.fill()
    for L in range(min(14,int(math.ceil(n))),0,-1):
        r,P=SH[L-1];p=pop(min(1,(n-L+1)*1.6));br=1
        for x,y in P:
            X,Y=x*W,y*H
            if r>18: sole(c,X,Y,r*p)
            else: c.new_path();c.arc(X,Y,r*p*1.05,0,7);rgba(c,(1,.95,.72));c.fill()
    c.restore();
    c.rectangle(0,1345,W,600);rgba(c,MS,.62*a0+.2);c.fill()
    tit(c,'Con infinite stelle',300,98);tit(c,'nessun punto buio',430,102,OR_,ease((t-1.7)/.3))
    targa(c,'sempre più lontane, sempre di più',W/2,1220,42,LU);nota(c,'stelle ingrandite, schema semplificato')
# mappa: la luce ha avuto solo 13,8 miliardi di anni per viaggiare
CX,CY_=540,900;RO=315
ST=[(a*6.283,.16+.8*b) for a,b in R[300:326,:2]]
LN=[(i*2*math.pi/16+.12*R[i+340][0],1.30+.30*R[i+340][1]) for i in range(16)]
def s4(c,t,g,s):
    t1=t_(4,1);fondo(c,(.07,.02,.13),(.17,.06,.25));k=ease((t-.25)/2.7);r=RO*k
    c.save();c.rectangle(0,480,W,850);c.clip()
    alone(c,CX,CY_,RO*1.25,(1,.55,.75),.30*k);c.new_path();c.arc(CX,CY_,max(1,r),0,7);rgba(c,(.60,.24,.58),.42);c.fill_preserve();c.set_line_width(9);rgba(c,OR_);c.stroke()
    for i in range(3): u=(g*.35+i/3)%1;c.new_path();c.arc(CX,CY_,max(1,r*(1-u)),0,7);c.set_line_width(3);rgba(c,LU,.35*u*k);c.stroke()
    for i,(a,d) in enumerate(ST):
        x,y=CX+RO*d*math.cos(a),CY_+RO*d*math.sin(a)
        if d<k: alone(c,x,y,34,LU,.8);c.new_path();c.arc(x,y,8,0,7);rgba(c,LU);c.fill()
    q=ease((t-t1+.1)/.5)
    for i,(a,d) in enumerate(LN):
        x,y=CX+RO*d*math.cos(a),CY_+RO*d*math.sin(a);on=max(q,.0)
        c.new_path();c.arc(x,y,12,0,7);rgba(c,mix((.50,.34,.56),MG,q),.55+.45*q);c.fill()
        if q>0:
            # luce partita, ancora in viaggio: si ferma ben prima della Terra
            e=min(1,(t-t1+.1)/2.4);d2=d-1.0*e;x2,y2=CX+RO*d2*math.cos(a),CY_+RO*d2*math.sin(a);c.set_line_width(7);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,MG,.85*q);c.move_to(x,y);c.line_to(x2,y2);c.stroke();alone(c,x2,y2,40,(1,.7,.85),.9*q);c.new_path();c.arc(x2,y2,9,0,7);rgba(c,WH,q);c.fill()
    c.restore();c.new_path();c.arc(CX,CY_,40,0,7);rgba(c,(.20,.50,.90));c.fill();c.save();c.new_path();c.arc(CX,CY_,40,0,7);c.clip()
    for a,b,p in ((-14,-12,18),(16,12,15),(8,-30,11)): c.new_path();c.arc(CX+a,CY_+b,p,0,7);rgba(c,(.40,.76,.44));c.fill()
    c.restore();c.new_path();c.arc(CX,CY_,43,0,7);c.set_line_width(5);rgba(c,WH);c.stroke();targa(c,'noi',CX,CY_+98,40)
    if t<t1-.05: n=13.8*k;tit(c,f'{n:.1f}'.replace('.',','),320,170,OR_);tit(c,'miliardi di anni, circa',440,72)
    else: tit(c,'La luce più lontana',300,92);tit(c,'è ancora in viaggio',425,92,MG)
    targa(c,'luce già arrivata',W/2,1262,38,MS,ease((t-1.2)/.3)*(1-q),OR_);targa(c,'luce non ancora arrivata',W/2,1262,38,MS,q,(1,.62,.78));nota(c,'distanze non in scala, schema semplificato')
def s5(c,t,g,s):
    """il nastro del tempo torna indietro: le stelle si spengono una a una"""
    t1=t_(5,1);T2=s['end']-s['start'];k=ease((t-.9)/(T2-1.9));fondo(c,(.10,.03,.17),(.30,.11,.36))
    n=int(190*(1-k)**1.1)
    for i in range(190):
        x,y=40+R[i+400][0]*1000,500+R[i+400][1]*600;v=min(1,max(0,190*(1-k)-i))
        if v>0: q=5+11*R[i+400][2]**3;alone(c,x,y,q*4,(1,.86,.62) if i%3 else (1,.62,.80),.7*v);c.new_path();c.arc(x,y,q*v,0,7);rgba(c,LU);c.fill()
        elif 190*(1-k)-i>-9: c.new_path();c.arc(x,y,10-(190*(1-k)-i)*4,0,7);c.set_line_width(3);rgba(c,OR_,1+(190*(1-k)-i)/9);c.stroke()
    # barra del tempo
    rr(c,110,1165,860,22,11);rgba(c,PR);c.fill();x=950-820*k;rr(c,110,1165,x-110,22,11);rgba(c,OR_);c.fill();c.new_path();c.arc(x,1176,30,0,7);rgba(c,WH);c.fill()
    c.new_path();c.move_to(x-13,1176);c.line_to(x+9,1163);c.line_to(x+9,1189);c.close_path();rgba(c,MG);c.fill()
    text(c,'inizio',165,1255,42,LU);text(c,'oggi',930,1255,42,LU)
    if t<t1-.05: tit(c,'Quel buio',300,120);tit(c,'è un indizio',430,112,MG,ease((t-.5)/.3))
    else: tit(c,'Prima, le stelle',300,100);tit(c,'non c\'erano',430,120,OR_)
    nota(c,'schema semplificato')
def s6(c,t,g,s):
    """la domanda di domani: poltrona ferma, Terra in corsa. Vista dal polo nord, la Terra gira in senso antiorario:
    seguendo la poltrona, il cielo scorre verso destra"""
    t1=t_(6,1);fondo(c,(.20,.07,.40),(.98,.46,.44),(.62,.20,.52))
    cx,cy,rt=540,1800,840
    for i in range(70):
        a=R[i+600][0]*6.283+g*.55;d=rt+150+R[i+600][1]*900;L=.05+.06*R[i+600][2];c.new_path();c.arc(cx,cy,d,a-L,a);c.set_line_width(3+4*R[i+600][3]);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,LU,.25+.5*R[i+600][4]);c.stroke()
    alone(c,cx,cy,rt+130,(.55,.80,1),.8);c.new_path();c.arc(cx,cy,rt,0,7);rgba(c,(.16,.42,.80));c.fill();c.save();c.new_path();c.arc(cx,cy,rt,0,7);c.clip()
    for a,d,p in ((-1.57,800,250),(-2.15,760,150),(-.95,740,170),(-1.3,560,150)): c.new_path();c.arc(cx+d*math.cos(a),cy+d*math.sin(a),p,0,7);rgba(c,(.30,.66,.42));c.fill()
    c.restore()
    # poltrona, persona, tazza immobile
    c.save();c.translate(540,962)
    rr(c,-150,-250,250,200,44);rgba(c,(.80,.16,.42));c.fill();rr(c,-170,-120,300,105,34);rgba(c,MG);c.fill();rr(c,-190,-160,66,150,30);rgba(c,(.88,.24,.50));c.fill()
    for x in (-150,95): c.rectangle(x,-18,18,24);rgba(c,MS);c.fill()
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(70);rgba(c,(.98,.80,.30));c.move_to(-60,-205);c.line_to(-55,-130);c.stroke();c.set_line_width(40);rgba(c,(.18,.22,.50));c.move_to(-45,-118);c.line_to(90,-122);c.line_to(120,-14);c.stroke();rr(c,100,-22,70,28,12);rgba(c,WH);c.fill()
    c.new_path();c.arc(-55,-292,50,0,7);rgba(c,(.93,.70,.54));c.fill();c.new_path();c.arc(-55,-296,54,math.pi*.85,math.pi*1.95);c.close_path();rgba(c,(.22,.08,.12));c.fill()
    b=.1 if g%2.4<.12 else 1;c.save();c.translate(-28,-288);c.scale(1,b);c.new_path();c.arc(0,0,6,0,7);c.restore();rgba(c,MS);c.fill();c.set_line_width(5);rgba(c,(.55,.20,.20));c.new_path();c.arc(-30,-272,13,.3,1.8);c.stroke()
    c.set_line_width(24);rgba(c,(.98,.80,.30));c.move_to(-50,-190);c.line_to(10,-160);c.line_to(66,-190);c.stroke()
    rr(c,62,-226,56,50,10);rgba(c,WH);c.fill();c.new_path();c.arc(122,-202,14,-1.5,1.5);c.set_line_width(8);rgba(c,WH);c.stroke()
    for j in range(2):
        c.new_path()
        for i in range(12): c.line_to(78+j*22+7*math.sin(i*.6+g*3+j),-238-i*5)
        c.set_line_width(5);rgba(c,WH,.65);c.stroke()
    c.restore()
    # contachilometri
    v=min(1,max(0,(t-.5)/1.6));x,y=850,640;c.new_path();c.arc(x,y,112,0,7);rgba(c,MS,.95);c.fill_preserve();c.set_line_width(9);rgba(c,OR_);c.stroke()
    for i in range(9): a=2.5+i*.53;c.set_line_width(6);rgba(c,WH);c.move_to(x+82*math.cos(a),y+82*math.sin(a));c.line_to(x+98*math.cos(a),y+98*math.sin(a));c.stroke()
    a=2.5+3.6*ease(v)+.03*math.sin(g*30);c.set_line_width(9);rgba(c,MG);c.move_to(x,y);c.line_to(x+74*math.cos(a),y+74*math.sin(a));c.stroke();text(c,'km/h',x,y+82,32,LU)
    tit(c,'Oltre 1000 km/h:' if v>=1 else f'{int(1000*ease(v))} km/h',290,100,OR_);tit(c,'perché non lo sentiamo?',410,84,WH,ease((t-t_(6,0)-2.4)/.3))
    q=ease((t-t1)/.3);targa(c,'Tu che ne pensi?',W/2,1195,56,MS,q,OR_);targa(c,'Iscriviti: domani la risposta',W/2,1300,48,WH,ease((t-t1-.8)/.3),(.80,.16,.42))
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('ding',.10,.08,1180),('ding',.22,.06,1570),('ding',f(0,1),.06,880),('plop',T[1]['start']+.35,.26),('ding',f(1,1),.06,740)]+[('plop',T[2]['start']+.15+.28*k,.12) for k in range(4)]+[('plop',f(2,1)-.1+.16*k,.08) for k in range(9)]+[('ding',T[3]['start']+.15+.24*k,.035,620+75*k) for k in range(12)]+[('ding',T[4]['start']+.3+.5*k,.045,520+80*k) for k in range(5)]+[('plop',f(4,1),.20),('ding',f(5,0),.06,660)]+[('ding',T[5]['start']+1.1+.22*k,.03,1500-90*k) for k in range(10)]+[('plop',T[6]['start']+.5,.18),('ding',f(6,0)+2.4,.05,990),('ding',f(6,1),.07,880),('ding',f(6,1)+.8,.08,1320)]
