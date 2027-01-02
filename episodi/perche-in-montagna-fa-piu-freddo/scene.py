from base import *
# stampa giapponese in gradazioni: il colore dell'aria e la sua temperatura (pesca = tiepida, indaco = gelida); cielo verticale
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): k=min(1,max(0,k)); return tuple(x*(1-k)+y*k for x,y in zip(a,b))
IND,BLU,LIL,PES,ROS,VIN,PAN,SOL,VER,GEL=(.10,.13,.36),(.24,.36,.70),(.66,.62,.86),(1,.74,.55),(.95,.42,.34),(.28,.12,.28),(1,.96,.88),(1,.80,.30),(.24,.46,.40),(.70,.90,1)
R=np.random.default_rng(77).uniform(0,1,(600,6))
def tondo(c): c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
def sfuma(c,S,x=0,y=0,w=W,h=H):
    g=C.LinearGradient(0,y,0,y+h)
    for k,col in S: g.add_color_stop_rgb(k,*col)
    c.rectangle(x,y,w,h);c.set_source(g);c.fill()
def tit(c,s,y,z,col=PAN,a=1,bo=VIN):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>930: z*=930/w;font(c,z);w=c.text_extents(s)[4]
    c.new_path();c.move_to(W/2-w/2,y);c.text_path(s);tondo(c);c.set_line_width(z*.2);rgba(c,bo,.95*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def targa(c,s,x,y,z=42,col=PAN,a=1,fo=VIN):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4];rr(c,x-w/2-26,y-z*1.08,w+52,z*1.55,z*.78);rgba(c,fo,.95*a);c.fill();text(c,s,x,y,z,col,a)
def nota(c,s): targa(c,s,W/2,1316,30,PAN,.85)
def cer(c,x,y,r,col,a=1): c.new_path();c.arc(x,y,max(.1,r),0,7);rgba(c,col,a);c.fill()
def ell(c,x,y,rx,ry): c.save();c.translate(x,y);c.scale(max(.01,rx),max(.01,ry));c.new_path();c.arc(0,0,1,0,7);c.restore()
def poli(c,P,col,a=1): c.new_path();[c.line_to(*p) for p in P];c.close_path();rgba(c,col,a);c.fill()
def sole(c,x,y,r,g,col=SOL):
    q=C.RadialGradient(x,y,r*.8,x,y,r*3.2);q.add_color_stop_rgba(0,*col,.55);q.add_color_stop_rgba(1,*col,0);c.new_path();c.arc(x,y,r*3.2,0,7);c.set_source(q);c.fill()
    for i in range(16): a=i*math.pi/8+g*.25;b=r*(1.45+.10*math.sin(g*4+i));poli(c,[(x+r*1.14*math.cos(a-.09),y+r*1.14*math.sin(a-.09)),(x+b*math.cos(a),y+b*math.sin(a)),(x+r*1.14*math.cos(a+.09),y+r*1.14*math.sin(a+.09))],col)
    cer(c,x,y,r,col);cer(c,x-r*.12,y-r*.12,r*.78,WH,.28)
def nube(c,x,y,z,col,a=1):
    c.new_path()
    for dx,dy,r in ((-120,0,54),(-50,-36,74),(44,-26,66),(118,4,50)): c.new_sub_path();c.arc(x+dx*z,y+dy*z,r*z,0,7)
    rgba(c,col,a);c.fill();rr(c,x-172*z,y,344*z,56*z,28*z);rgba(c,col,a);c.fill()
def gelo(c,x,y,L,a,n,cr):
    """ramo di brina"""
    if L<9 or n<0 or cr<=0: return
    k=min(1,cr);X,Y=x+L*k*math.cos(a),y+L*k*math.sin(a);c.move_to(x,y);c.line_to(X,Y)
    if cr>.5:
        for u in (.35,.62,.85):
            for d in (-1,1): gelo(c,x+L*u*math.cos(a),y+L*u*math.sin(a),L*.42*(1.1-u*.6),a+d*1.05,n-1,(cr-.5)*1.6)
def s0(c,t,g,s):
    """finestrino d'aereo: sole pieno e brina che cresce"""
    t1=t_(0,1);sfuma(c,((0,(.93,.90,.88)),(1,(.72,.66,.74))))
    for x in (40,1040): c.set_line_width(5);rgba(c,(.60,.54,.64),.5);c.move_to(x,0);c.line_to(x,H);c.stroke()
    X,Y,w,h=170,512,740,735
    rr(c,X-62,Y-36,w+124,h+72,330);rgba(c,(.80,.75,.80));c.fill();rr(c,X-34,Y-20,w+68,h+40,330);rgba(c,(.98,.96,.95));c.fill();c.save();rr(c,X,Y,w,h,310);c.clip()
    sfuma(c,((0,(.05,.10,.36)),(.55,(.20,.46,.84)),(1,(.72,.88,.98))),0,Y,W,h);sole(c,400,735,80,g)
    for L,(y,v,z,col) in enumerate(((1090,40,.8,(.84,.90,.98)),(1180,90,1.15,(.94,.96,1)),(1275,170,1.6,WH))):
        for i in range(7): nube(c,((i*300-v*g*1.6+L*90)%2100)-300,y+10*math.sin(i*2+L),z,col)
    b=4*math.sin(g*2.1);poli(c,[(120,1120+b),(120,1000+b),(640,872+b*2),(668,800+b*2),(700,796+b*2),(690,892+b*2)],(.90,.92,.96));poli(c,[(120,1120+b),(120,1078+b),(690,884+b*2),(690,894+b*2)],(.60,.66,.80));poli(c,[(640,872+b*2),(668,800+b*2),(700,796+b*2),(690,892+b*2)],ROS)
    cr=.22+1.5*ease((t+.3)/4.6);c.new_path();tondo(c)
    for i in range(22):
        a=i*2*math.pi/22+.1;ex=X+w/2+(w/2+6)*math.copysign(abs(math.cos(a))**.72,math.cos(a));ey=Y+h/2+(h/2+6)*math.copysign(abs(math.sin(a))**.72,math.sin(a));gelo(c,ex,ey,90+70*R[i][0],a+math.pi+.5*(R[i][1]-.5),2,cr-.25*R[i][2])
    c.set_line_width(6);rgba(c,WH,.95);c.stroke();rr(c,X,Y,w,h,310);c.set_line_width(46);rgba(c,GEL,.35);c.stroke();c.restore()
    k=pop((t-t1+.1)/.35)
    if t>t1-.1: c.save();c.translate(540,1120);c.scale(k,k);rr(c,-225,-88,450,150,60);rgba(c,IND);c.fill_preserve();c.set_line_width(8);rgba(c,GEL);c.stroke();text(c,'−50 °C',0,24,104,GEL);c.restore()
    if t<t1-.05: tit(c,'Sole pieno,',300,122,SOL);tit(c,'eppure…',440,122)
    else: tit(c,'Fuori si gela',300,118,GEL);tit(c,'a 10.000 metri',440,100)
    nota(c,'valore medio, in quota') if t>t1-.05 else None
def monte(c,P,col,ne=None):
    poli(c,P,col)
def s1(c,t,g,s):
    """funivia che sale lungo la montagna"""
    t1=t_(1,1);sfuma(c,((0,(.36,.44,.80)),(.45,(.86,.74,.90)),(.75,PES),(1,PES)));sole(c,200,600,70,g)
    for i in range(3): nube(c,(i*460+g*26)%1400-160,660+i*120,.7,PAN,.75)
    poli(c,[(-40,1340),(200,960),(330,1080),(520,860),(800,1340)],LIL,.8)
    poli(c,[(180,1400),(560,1010),(690,900),(880,590),(1120,830),(1120,1400)],(.42,.30,.56));poli(c,[(880,590),(1120,830),(1120,1400),(900,1400),(940,1000),(870,800)],(.30,.20,.44))
    poli(c,[(880,590),(1000,710),(960,790),(915,745),(880,830),(835,770),(790,840),(762,785)],PAN)
    c.rectangle(0,1235,W,700);rgba(c,VER);c.fill()
    for i in range(12):
        x=i*98+20;z=.8+.5*R[i][0];[poli(c,[(x-44*z,1250-d*z),(x,1170-d*z),(x+44*z,1250-d*z)],(.14,.32,.30)) for d in (0,38,72)]
    c.set_line_width(7);rgba(c,VIN);c.move_to(-20,1150);c.line_to(880,575);c.stroke()
    u=.17+.55*ease((t+.2)/5.0);x=-20+900*u;y=1150-575*u;c.save();c.translate(x,y);c.rotate(.05*math.sin(g*2.6));tondo(c);c.set_line_width(12);rgba(c,VIN);c.move_to(-26,-4);c.line_to(26,-20);c.move_to(0,-8);c.line_to(0,70);c.stroke();rr(c,-98,66,196,156,34);rgba(c,ROS);c.fill();rr(c,-78,86,156,72,16);rgba(c,GEL);c.fill()
    for d,col in ((-38,SOL),(36,VER)): cer(c,d,122,22,PES);rr(c,d-26,140,52,20,8);rgba(c,col);c.fill();c.new_path();c.arc(d,116,24,math.pi,0);c.close_path();rgba(c,VIN);c.fill()
    c.rectangle(-4,86,8,136);rgba(c,ROS);c.fill();c.restore()
    # termometro
    v=20-19.5*(u-.17)/.55;rr(c,905,870,100,330,50);rgba(c,PAN);c.fill();c.rectangle(945,905,20,230);rgba(c,(.84,.80,.84));c.fill();hh=30+190*max(0,v)/20;col=mix(BLU,ROS,v/20);c.rectangle(945,1135-hh,20,hh);rgba(c,col);c.fill();cer(c,955,1150,32,col);targa(c,f'{v:.0f} °C',935,1262,50,PAN,1,mix(BLU,(.80,.28,.24),v/20))
    targa(c,'la domanda di ieri',W/2,190,44,VIN,1,SOL);tit(c,'Perché in montagna',325,100);tit(c,'fa più freddo?',445,116,GEL)
def s2(c,t,g,s):
    """scala cosmica: sole enorme a sinistra, terra puntino, lente sulla montagna"""
    t1=t_(2,1);sfuma(c,((0,(.05,.04,.16)),(1,(.16,.10,.32))))
    for i in range(110): q=R[i+50];cer(c,q[0]*W,q[1]*H,1.5+2.5*q[2],PAN,.25+.5*abs(math.sin(g*1.5+i)))
    sole(c,-60,760,250,g);ex,ey=900,760;k=ease((t-.3)/1.5)
    c.set_dash([6,22]);tondo(c);c.set_line_width(9);rgba(c,SOL);c.move_to(240,760);c.line_to(240+(ex-60-240)*k,760);c.stroke();c.set_dash([])
    cer(c,ex,ey,34,BLU);c.save();c.new_path();c.arc(ex,ey,34,0,7);c.clip();ell(c,ex-12,ey-8,18,13);rgba(c,VER);c.fill();ell(c,ex+16,ey+14,13,16);rgba(c,VER);c.fill();c.restore()
    targa(c,'150 milioni di km',540,690,52,VIN,ease((t-.9)/.3),SOL)
    a=ease((t-t1+.15)/.4)
    if a>0:
        X,Y=540,1060;r=205*pop((t-t1+.15)/.45);c.set_line_width(8);rgba(c,PAN,a);c.move_to(ex-24,ey+30);c.line_to(X+r*.72,Y-r*.72);c.stroke();cer(c,X,Y,r+12,PAN);c.save();c.new_path();c.arc(X,Y,r,0,7);c.clip();sfuma(c,((0,(.45,.60,.92)),(1,PES)),X-220,Y-220,440,440);poli(c,[(X-170,Y+120),(X-20,Y-90),(X+40,Y-20),(X+150,Y+120)],(.42,.30,.56));poli(c,[(X-20,Y-90),(X+40,Y-20),(X+12,Y+4),(X-16,Y-20),(X-52,Y+6),(X-64,Y-28)],PAN);c.rectangle(X-220,Y+116,440,120);rgba(c,VER);c.fill();c.restore()
        targa(c,'3 km più vicino',X,Y+182,46,PAN,ease((t-t1-.25)/.25),ROS)
    if t<t1-.05: tit(c,'Il Sole',300,122,SOL);tit(c,'è lontanissimo',440,118)
    else: tit(c,'Una montagna',300,112);tit(c,'non cambia niente',440,106,SOL)
    nota(c,'distanze e dimensioni non in scala')
def paes(c,Y,cal):
    q=C.LinearGradient(0,Y,0,Y+170);q.add_color_stop_rgb(0,*mix(VER,(1,.50,.24),cal));q.add_color_stop_rgb(1,*mix((.16,.30,.28),(.50,.20,.26),cal*.7));c.new_path();c.move_to(0,Y)
    for i in range(41): c.line_to(i*27,Y+10*math.sin(i*.45))
    c.line_to(W,H);c.line_to(0,H);c.close_path();c.set_source(q);c.fill()
    for i,x in enumerate((180,262,344)): z=(62,78,58)[i];c.rectangle(x-34,Y-z+8,68,z);rgba(c,PAN);c.fill();poli(c,[(x-46,Y-z+12),(x,Y-z-34),(x+46,Y-z+12)],ROS);c.rectangle(x-10,Y-28,20,34);rgba(c,VIN);c.fill()
def s3(c,t,g,s):
    t1=t_(3,1);k=ease((t-t1+.1)/1.7);Y=1150;sfuma(c,((0,IND),(.35,BLU),(.62,(.46,.60,.88)),(1,(.56,.70,.92))))
    q=C.LinearGradient(0,Y,0,Y-620*k-2);q.add_color_stop_rgba(0,1,.55,.34,.95*k);q.add_color_stop_rgba(.5,1,.74,.60,.55*k);q.add_color_stop_rgba(1,1,.74,.60,0);c.rectangle(0,480,W,Y-460);c.set_source(q);c.fill()
    sole(c,880,590,74,g);tondo(c)
    for i in range(6):
        x1=150+i*150;x0=830-i*16;y0=640+i*8 if i<5 else 690
        c.set_line_width(7);rgba(c,SOL,.35);c.move_to(x0,y0);c.line_to(x1,Y-6);c.stroke()
        for j in range(3):
            p=(g*.75+j/3+i*.13)%1;p2=min(1,p+.10);c.set_line_width(15);rgba(c,(1,.90,.50),min(1,p*8));c.move_to(x0+(x1-x0)*p,y0+(Y-6-y0)*p);c.line_to(x0+(x1-x0)*p2,y0+(Y-6-y0)*p2);c.stroke()
    paes(c,Y,ease((t-.5)/1.6)*.5+.5*k)
    if k>0:
        for i in range(7):
            x=90+i*150;p=(g*.45+R[i+200][0])%1;yy=Y-20-430*p*k;a=math.sin(p*math.pi)*k;c.new_path()
            for m in range(16): c.line_to(x+17*math.sin(m*.62+g*4),yy-m*8)
            c.set_line_width(15);rgba(c,ROS,a);c.stroke();poli(c,[(x-30+17*math.sin(9.3+g*4),yy-118),(x+17*math.sin(9.3+g*4),yy-166),(x+30+17*math.sin(9.3+g*4),yy-118)],ROS,a)
    targa(c,'aria: si scalda poco',390,620,42,IND,ease((t-.5)/.3)*(1-ease((t-t1)/.25)),GEL);targa(c,'terreno caldo',720,Y+92,48,VIN,ease((t-t1-.2)/.3),SOL)
    if t<t1-.05: tit(c,'I raggi passano',300,112,SOL);tit(c,'quasi dritti',440,118)
    else: tit(c,'Il suolo scalda',300,112);tit(c,"l'aria, dal basso",440,112,PES)
    nota(c,'schema semplificato')
MO=[(R[i+230][0]*2*math.pi,math.sqrt(R[i+230][1])*.80) for i in range(22)]
def bolla(c,x,y,r,v,g,a=1):
    """parcella d'aria: stesse molecole, piu spazio; v 1 tiepida, 0 fredda"""
    col=mix(BLU,ROS,v);c.new_path()
    for i in range(61): k=i/60*2*math.pi;q=r*(1+.025*math.sin(5*k+g*3));c.line_to(x+q*math.cos(k),y+q*math.sin(k))
    c.close_path();rgba(c,mix((.60,.80,1),(1,.72,.52),v),.88*a);c.fill_preserve();c.set_line_width(11);rgba(c,col,a);c.stroke()
    for i,(k,d) in enumerate(MO): s_=(.03+.05*v)*r;w=3+8*v;cer(c,x+d*r*math.cos(k)+s_*math.sin(w*g+i*2),y+d*r*math.sin(k)+s_*math.cos(w*1.1*g+i*3),12,col,a)
def s4(c,t,g,s):
    t1=t_(4,1);sfuma(c,((0,IND),(.30,BLU),(.50,LIL),(.68,PES),(1,ROS)))
    for i in range(70): # aria attorno: fitta in basso, rada in alto
        q=R[i+300];y=1290-800*q[1]**1.7;cer(c,q[0]*W+8*math.sin(g*2+i),y+8*math.cos(g*2.3+i),7,PAN,.55)
    u=.08+.37*ease((t+.1)/2.2)+.55*ease((t-t1+.1)/1.7);x=560+18*math.sin(g*1.3);y=1105-310*u;r=112+100*u;v=1-ease((u-.15)/.85)
    c.set_dash([4,24]);tondo(c);c.set_line_width(8);rgba(c,PAN,.6);c.move_to(560,1290);c.line_to(560,540);c.stroke();c.set_dash([])
    pr=1-u;n=12
    for i in range(n):
        k=i*2*math.pi/n;L=24+56*pr;d=r+22+6*math.sin(g*5);X,Y=x+d*math.cos(k),y+d*math.sin(k);X2,Y2=X+L*math.cos(k),Y+L*math.sin(k);w=7+9*pr;c.set_line_width(w);rgba(c,VIN,.9);c.move_to(X2,Y2);c.line_to(X+10*math.cos(k),Y+10*math.sin(k));c.stroke();poli(c,[(X-4*math.cos(k),Y-4*math.sin(k)),(X+(w+16)*math.cos(k+.0)-w*1.5*math.sin(k),Y+(w+16)*math.sin(k)+w*1.5*math.cos(k)),(X+(w+16)*math.cos(k)+w*1.5*math.sin(k),Y+(w+16)*math.sin(k)-w*1.5*math.cos(k))],VIN,.9)
    bolla(c,x,y,r,v,g);targa(c,'meno pressione',210,560,38,IND,1,GEL);targa(c,'più pressione',200,1250,38,PAN,1,VIN)
    if t<t1-.05: tit(c,"L'aria sale",300,122);tit(c,'e trova meno pressione',440,90,GEL)
    else: tit(c,'Si espande',300,122);tit(c,'e si raffredda',440,118,GEL)
    nota(c,'espansione esagerata, schema semplificato')
def s5(c,t,g,s):
    """righello verticale: 20, 13,5, 7, 0,5"""
    sfuma(c,((0,IND),(.30,BLU),(.48,LIL),(.66,PES),(1,PES)));Y0,DY=1215,190
    c.save();c.translate(0,Y0);c.scale(1,190/210);c.translate(0,-Y0)
    poli(c,[(330,1400),(470,1120),(560,1010),(640,800),(760,575),(850,700),(930,880),(1120,1120),(1120,1400)],(.42,.30,.56));poli(c,[(760,575),(850,700),(930,880),(1120,1120),(1120,1400),(900,1400),(860,1060),(790,800)],(.30,.20,.44));poli(c,[(760,575),(850,700),(880,765),(820,735),(790,800),(745,730),(690,790),(670,742)],PAN);c.restore()
    c.rectangle(0,Y0+14,W,900);rgba(c,VER);c.fill()
    for i in range(10): x=i*120+10;poli(c,[(x-40,Y0+40),(x,Y0-52),(x+40,Y0+40)],(.14,.32,.30)) if i>3 else None
    u=3*ease((t-.15)/2.5);tondo(c);c.set_line_width(12);rgba(c,PAN);c.move_to(90,Y0);c.line_to(90,Y0-3*DY-20);c.stroke()
    for i in range(31): y=Y0-i*DY/10;c.set_line_width(5);c.move_to(90,y);c.line_to(90+(44 if i%10==0 else 20),y);rgba(c,PAN);c.stroke()
    V=('20 °C','13,5 °C','7 °C','0,5 °C');XX=(0,560,640,738)
    for i in range(4):
        y=Y0-i*DY;a=ease((u-i+.25)/.25) if i else 1
        text(c,'valle' if i==0 else f'{i}.000 m',232,y+(-4 if i==0 else 14),42,PAN,a)
        if a>0: c.set_dash([4,18]);c.set_line_width(6);rgba(c,PAN,.6*a);c.move_to(330,y);c.line_to(800 if i<3 else 730,y);c.stroke();c.set_dash([]);targa(c,V[i],905,y+18,54,PAN,a,mix((.80,.28,.24),BLU,i/3))
    y=Y0-u*DY;xp=np.interp(u,[0,1,2,3],[440,565,640,735]);b=abs(math.sin(g*9))*8 if .02<u<2.98 else 0;c.save();c.translate(xp,y-b);tondo(c);c.set_line_width(14);rgba(c,VIN)
    sw=14*math.sin(g*9) if b else 8;c.move_to(0,-44);c.line_to(-sw,0);c.move_to(0,-44);c.line_to(sw,0);c.stroke();rr(c,-22,-104,44,66,18);rgba(c,ROS);c.fill();rr(c,-44,-100,26,50,10);rgba(c,SOL);c.fill();cer(c,2,-122,20,PES);c.new_path();c.arc(2,-127,21,math.pi,0);c.close_path();rgba(c,BLU);c.fill();c.restore()
    tit(c,'−6,5 °C',310,156,GEL);tit(c,'ogni 1.000 metri',440,92);nota(c,'valori medi')
def goccia(c,x,y,r,a=1): c.new_path();c.move_to(x,y-r*1.7);c.curve_to(x+r*.5,y-r*.8,x+r,y-r*.4,x+r,y+.1*r);c.arc(x,y+.1*r,r,0,math.pi);c.curve_to(x-r,y-r*.4,x-r*.5,y-r*.8,x,y-r*1.7);c.close_path();rgba(c,(.98,.64,.10),a);c.fill()
def s6(c,t,g,s):
    """miele in dispensa: gli anni scorrono, lui resta uguale"""
    t1=t_(6,1);sfuma(c,((0,(.16,.30,.34)),(1,(.08,.18,.22))));c.rectangle(0,1165,W,40);rgba(c,(.62,.38,.24));c.fill();c.rectangle(0,1205,W,900);rgba(c,(.30,.17,.15));c.fill()
    # vasetto
    X,Y=370,1165;rr(c,X-190,Y-440,380,440,70);rgba(c,(1,1,1),.20);c.fill();c.save();rr(c,X-172,Y-424,344,408,58);c.clip();q=C.LinearGradient(0,Y-370,0,Y);q.add_color_stop_rgb(0,1,.76,.22);q.add_color_stop_rgb(1,.90,.48,.06);c.new_path();c.move_to(X-180,Y-360)
    for i in range(21): c.line_to(X-180+18*i,Y-360+5*math.sin(i*.6+g*2))
    c.line_to(X+180,Y);c.line_to(X-180,Y);c.close_path();c.set_source(q);c.fill()
    for i in range(9): r_=R[i+400];cer(c,X-140+280*r_[0],Y-30-((r_[1]*300+g*12)%300),5+7*r_[2],(1,.92,.56),.7)
    c.restore();tondo(c);c.set_line_width(14);rgba(c,WH,.6);c.move_to(X-142,Y-330);c.line_to(X-142,Y-120);c.stroke();rr(c,X-190,Y-440,380,440,70);c.set_line_width(9);rgba(c,PAN,.9);c.stroke();rr(c,X-176,Y-510,352,84,24);rgba(c,ROS);c.fill()
    rr(c,X-110,Y-250,220,120,20);rgba(c,PAN);c.fill();text(c,'miele',X,Y-170,66,VIN)
    # calendario
    n=int(t/.42);p=(t%.42)/.42;x,y=800,770;rr(c,x-150,y-90,300,330,26);rgba(c,PAN);c.fill();an=min(n,7)
    text(c,'anno',x,y+70,48,VIN);text(c,str(an+1),x,y+205,140,ROS)
    if n<7: c.save();c.translate(x,y+10);c.rotate(-.9*p);c.translate(-60*p*3,260*p*p);rr(c,-150,0,300,230,20);rgba(c,(.93,.88,.80),1-p);c.fill();c.restore()
    rr(c,x-150,y-90,300,84,26);rgba(c,BLU);c.fill();[cer(c,x+d,y-90,13,VIN) for d in (-80,80)]
    targa(c,'ancora buono',800,1090,44,VIN,ease((t-1.9)/.3),SOL)
    tit(c,'Perché il miele',300,114);tit(c,'dura anni?',440,128,SOL,ease((t-.9)/.25))
    q=ease((t-t1)/.3)
    if q>0: rr(c,60,1180,960,150,60);rgba(c,IND,.97*q);c.fill();text(c,'Dimmi la tua',W/2,1240,52,SOL,q);text(c,'Iscriviti: domani la risposta',W/2,1304,46,PAN,ease((t-t1-.8)/.3))
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('ding',.1,.05,1400),('ding',.8,.04,1660),('ding',1.5,.04,1870),('plop',f(0,1)+.02,.2),('ding',f(0,1)+.2,.06,520),('plop',T[1]['start']+.05,.2)]+[('plop',T[1]['start']+.8+.6*k,.07) for k in range(6)]+[('ding',T[2]['start']+.4,.05,660),('plop',T[2]['start']+.95,.16),('plop',f(2,1),.2),('ding',f(2,1)+.3,.06,990)]+[('ding',T[3]['start']+.3+.3*k,.03,1100-60*k) for k in range(4)]+[('plop',f(3,1)+.25*k,.10) for k in range(7)]+[('plop',T[4]['start']+.3,.16),('ding',f(4,1)+.2,.05,880),('ding',f(4,1)+.8,.05,660),('ding',f(4,1)+1.4,.05,520)]+[('ding',T[5]['start']+(.95,1.45,2.2)[k],.07,(988,784,587)[k]) for k in range(3)]+[('plop',T[6]['start']+.1+.42*k,.10) for k in range(7)]+[('ding',f(6,1),.07,880),('ding',f(6,1)+.8,.08,1320)]
