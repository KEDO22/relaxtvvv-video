from base import *
# manifesto di viaggio anni Sessanta: crema, rosso treno, turchese, blu inchiostro
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): k=min(1,max(0,k)); return tuple(x*(1-k)+y*k for x,y in zip(a,b))
CR,CR2,RO,TU,TU2,IN,GI,PE=(.99,.94,.82),(.97,.85,.66),(.89,.25,.20),(.16,.66,.66),(.08,.45,.50),(.07,.14,.30),(1,.76,.24),(.95,.74,.58)
NO=(.03,.07,.18)
R=np.random.default_rng(55).uniform(0,1,(600,6))
def fondo(c,a=CR,b=CR2):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def tit(c,s,y,z,col=IN,a=1,bo=(1,.98,.92)):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>940: z*=940/w;font(c,z);w=c.text_extents(s)[4]
    c.new_path();c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.16);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,bo,.95*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def targa(c,s,x,y,z=42,col=WH,a=1,fo=IN):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4];rr(c,x-w/2-24,y-z*1.08,w+48,z*1.55,z*.6);rgba(c,fo,a);c.fill();text(c,s,x,y,z,col,a)
def nota(c,s): targa(c,s,W/2,1316,30,WH,.88)
def cer(c,x,y,r,col,a=1): c.new_path();c.arc(x,y,max(.1,r),0,7);rgba(c,col,a);c.fill()
def tondo(c): c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
def freccia(c,x0,y0,x1,y1,w,col,a=1):
    tondo(c);b=math.atan2(y1-y0,x1-x0);c.set_line_width(w);rgba(c,col,a);c.move_to(x0,y0);c.line_to(x1-w*1.2*math.cos(b),y1-w*1.2*math.sin(b));c.stroke()
    c.new_path();c.move_to(x1,y1)
    for d in (2.55,-2.55): c.line_to(x1+w*2.9*math.cos(b+d),y1+w*2.9*math.sin(b+d))
    c.close_path();c.fill()
def vasca(c,x,y,z,g,papera=1):
    c.save();c.translate(x,y);c.scale(z,z);tondo(c)
    # persona dietro il bordo
    b=3*math.sin(g*1.6);c.new_path();c.move_to(-255,-190);c.curve_to(-250,-330,-90,-330,-80,-190);c.close_path();rgba(c,PE);c.fill()
    c.save();c.translate(-170,-378+b);cer(c,0,0,72,PE);cer(c,-66,6,16,PE);c.new_path();c.arc(0,-14,76,math.pi*.98,math.pi*2.02);c.close_path();rgba(c,TU);c.fill()
    for i in range(7): cer(c,-68+i*23,-18,15,mix(TU,WH,.25))
    c.set_line_width(6);rgba(c,(.35,.18,.14));c.new_path();c.arc(22,0,11,.2,2.9);c.stroke();c.new_path();c.arc(28,26,17,.2,2.3);c.stroke();cer(c,4,24,13,(1,.5,.42),.55);c.restore()
    # acqua immobile e papera
    c.save();c.new_path();c.move_to(-330,-215);c.line_to(330,-215);c.line_to(300,-150);c.line_to(-300,-150);c.close_path();rgba(c,(.45,.80,.92));c.fill();c.restore()
    for i in range(9): cer(c,-90+i*28,-218+8*math.sin(i*2.1),24+7*math.sin(i*1.7),(1,1,1),.95)
    if papera:
        c.save();c.translate(215,-228+1.5*math.sin(g*2));c.save();c.scale(1.3,.8);cer(c,0,0,42,GI);c.restore();cer(c,34,-48,30,GI);c.new_path();c.move_to(58,-54);c.line_to(90,-43);c.line_to(58,-34);c.close_path();rgba(c,(.96,.48,.14));c.fill();cer(c,42,-55,5,IN);c.restore()
    # corpo vasca
    c.new_path();c.move_to(-345,-205);c.curve_to(-335,-40,-270,0,-190,0);c.line_to(190,0);c.curve_to(280,0,335,-50,345,-205);c.close_path();q=C.LinearGradient(0,-205,0,0);q.add_color_stop_rgb(0,1,1,1);q.add_color_stop_rgb(1,.80,.86,.90);c.set_source(q);c.fill()
    rr(c,-372,-228,744,38,19);rgba(c,WH);c.fill_preserve();c.set_line_width(5);rgba(c,(.62,.72,.80));c.stroke()
    for q in (-200,200): c.set_line_width(24);rgba(c,GI);c.move_to(q,2);c.curve_to(q+(-1 if q<0 else 1)*36,14,q+(-1 if q<0 else 1)*10,40,q+(-1 if q<0 else 1)*38,48);c.stroke()
    # rubinetto
    c.set_line_width(22);rgba(c,(.60,.68,.76));c.move_to(330,-225);c.line_to(330,-330);c.curve_to(330,-368,272,-368,270,-330);c.stroke();cer(c,330,-262,18,RO);c.restore()
def raggi(c,x,y,k1,k2,g,n=18):
    for i in range(n): a=i*2*math.pi/n+g;c.new_path();c.move_to(x,y);c.line_to(x+2200*math.cos(a),y+2200*math.sin(a));c.line_to(x+2200*math.cos(a+math.pi/n),y+2200*math.sin(a+math.pi/n));c.close_path();rgba(c,k1,k2);c.fill()
def tachi(c,x,y,r,v,s,g):
    cer(c,x,y,r,IN);c.new_path();c.arc(x,y,r-8,0,7);c.set_line_width(9);rgba(c,GI);c.stroke()
    for i in range(11): a=2.5+i*.43;c.set_line_width(6);rgba(c,WH);c.move_to(x+r*.70*math.cos(a),y+r*.70*math.sin(a));c.line_to(x+r*.84*math.cos(a),y+r*.84*math.sin(a));c.stroke()
    a=2.5+3.75*v+.02*math.sin(g*34);c.set_line_width(10);rgba(c,RO);tondo(c);c.move_to(x,y);c.line_to(x+r*.64*math.cos(a),y+r*.64*math.sin(a));c.stroke();cer(c,x,y,13,WH);text(c,s,x,y+r*.66,r*.27,WH)
def s0(c,t,g,s):
    """la vasca sfreccia, l'acqua resta piatta"""
    t1=t_(0,1);fondo(c,(.42,.80,.80),(.20,.62,.66))
    for i in range(46):
        q=R[i];v=1.4+2.4*q[2];L=160+420*q[3];y=480+q[1]*840;x=W+300-((g*v+q[0])%1)*(W+900);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(5+13*q[4]);rgba(c,(CR,GI,WH)[i%3],.75);c.move_to(x,y);c.line_to(x+L,y);c.stroke()
    e=pop((t+.25)/.5);x=540-900*(1-e);vasca(c,x+4*math.sin(g*2),1130,1.18,g)
    for i in range(5):
        L=120+60*math.sin(g*13+i*2);c.set_line_width(14);rgba(c,CR,.9);y=905+i*52;c.move_to(x-450+i*26,y);c.line_to(x-450+i*26-L,y);c.stroke()
    if t<t1-.08: tit(c,'Vasca da bagno:',300,98);tit(c,f'{int(1200*ease((t+.1)/1.1))} km/h',440,140,RO)
    else: tit(c,'Neanche una goccia',300,94);tit(c,'fuori dal bordo',420,96,RO)
    tachi(c,895,588,94,ease((t+.1)/1.1)*.86,'km/h',g);nota(c,'in Italia, per la rotazione della Terra')
# continenti molto semplificati (longitudine, latitudine)
CO=[[(-17,15),(-17,21),(-9,31),(-6,35),(10,37),(11,33),(20,31),(32,31),(37,21),(43,12),(51,12),(42,-1),(40,-14),(35,-22),(32,-28),(26,-34),(18,-34),(12,-18),(13,-6),(9,3),(4,6),(-8,4)],
[(-9,37),(-9,43),(-2,44),(-1,48),(4,51),(9,54),(9,57),(18,54),(24,58),(29,60),(22,61),(24,65),(18,62),(16,57),(12,56),(6,58),(6,62),(14,67),(25,71),(40,67),(60,69),(75,73),(105,77),(140,73),(178,69),(163,61),(156,52),(155,59),(142,59),(135,54),(141,48),(129,42),(127,35),(121,39),(119,35),(121,29),(113,22),(108,20),(109,12),(104,10),(101,13),(103,2),(98,9),(94,17),(88,22),(80,14),(77,8),(73,18),(67,25),(57,26),(50,30),(56,25),(59,22),(52,16),(43,13),(39,21),(35,29),(36,36),(28,37),(27,40),(23,37),(20,40),(14,45),(12.5,44),(18,40),(16,38),(12,42),(8,44),(3,42),(0,39),(-5,36)],
[(-168,66),(-156,71),(-125,70),(-95,72),(-82,68),(-94,60),(-82,53),(-78,60),(-65,59),(-56,52),(-66,45),(-75,38),(-81,31),(-80,25),(-84,30),(-97,27),(-97,20),(-90,21),(-87,16),(-83,10),(-78,8),(-86,12),(-95,16),(-105,20),(-113,30),(-122,37),(-124,47),(-133,57),(-150,60),(-162,56)],
[(-78,8),(-70,12),(-60,9),(-50,1),(-35,-6),(-39,-16),(-48,-26),(-57,-37),(-66,-45),(-69,-54),(-74,-50),(-72,-35),(-70,-19),(-80,-6),(-80,1)],
[(114,-22),(122,-17),(131,-12),(137,-12),(136,-16),(142,-11),(146,-19),(153,-27),(150,-37),(141,-38),(132,-32),(116,-34)],[(-50,60),(-54,69),(-68,77),(-32,83),(-20,74),(-40,65)],[(-5,50),(1,51),(0,53),(-3,58),(-6,57),(-3,54)]]
def globo(c,x,y,r,lon0,til=12):
    """proiezione ortografica, nord in alto; lon0 cala: la superficie va da ovest a est (verso destra)"""
    cer(c,x,y,r,(.18,.56,.74));c.save();c.new_path();c.arc(x,y,r,0,7);c.clip();ti=math.radians(til)
    for P in CO:
        Q=[]
        for (a,b),(a2,b2) in zip(P,P[1:]+P[:1]):
            for k in range(6): Q.append((a+(a2-a)*k/6,b+(b2-b)*k/6))
        v=[];vis=0
        for a,b in Q:
            l=math.radians(a-lon0);b=math.radians(b);X=math.cos(b)*math.sin(l);Y=math.cos(ti)*math.sin(b)-math.sin(ti)*math.cos(b)*math.cos(l);Z=math.sin(ti)*math.sin(b)+math.cos(ti)*math.cos(b)*math.cos(l)
            if Z<0: d=math.hypot(X,Y) or 1;X/=d;Y/=d
            else: vis=1
            v.append((x+r*X,y-r*Y))
        if vis: c.new_path();[c.line_to(*p) for p in v];c.close_path();rgba(c,(.96,.80,.42));c.fill()
    g=C.RadialGradient(x-r*.35,y-r*.4,r*.3,x,y,r*1.05);g.add_color_stop_rgba(0,1,1,1,.12);g.add_color_stop_rgba(.7,0,.05,.2,.03);g.add_color_stop_rgba(1,0,.05,.25,.42);c.set_source(g);c.paint();c.restore();c.new_path();c.arc(x,y,r,0,7);c.set_line_width(9);rgba(c,IN);c.stroke()
def punto(x,y,r,lon0,a,b,til=12):
    l=math.radians(a-lon0);b=math.radians(b);ti=math.radians(til);return x+r*math.cos(b)*math.sin(l),y-r*(math.cos(ti)*math.sin(b)-math.sin(ti)*math.cos(b)*math.cos(l)),math.sin(ti)*math.sin(b)+math.cos(ti)*math.cos(b)*math.cos(l)
def s1(c,t,g,s):
    t1=t_(1,1);fondo(c,(.98,.80,.48),(.95,.60,.38));raggi(c,540,900,(1,.92,.70),.35,.06*g)
    L=60-26*t;globo(c,540,900,370,L)
    X,Y,Z=punto(540,900,370,L,12.5,42)
    if Z>0:
        cer(c,X,Y,13,RO);c.set_line_width(6);rgba(c,IN);c.move_to(X,Y);c.line_to(X,Y-60);c.stroke();vasca(c,X,Y-78,.30,g,1)
    tondo(c);c.save();c.translate(540,900);c.scale(1,.24);c.new_path();c.arc_negative(0,1150,440,2.5,.62);c.restore();c.set_line_width(17);rgba(c,RO);c.stroke()
    ex,ey=540+440*math.cos(.62),900+.24*(1150+440*math.sin(.62));c.new_path();c.move_to(ex+44,ey-22);c.line_to(ex-22,ey-34);c.line_to(ex+4,ey+30);c.close_path();rgba(c,RO);c.fill()
    targa(c,'la domanda di ieri',W/2,215,44,WH,1,RO);tit(c,'Perché non sentiamo',325,92,IN,ease((t-t1+.15)/.25));tit(c,'la Terra girare?',430,106,TU2,ease((t-t1-.45)/.25));nota(c,'continenti semplificati, rotazione accelerata')
def paesaggio(c,x0,y0,w,h,g,v=1):
    """vista dal finestrino: il treno va a destra, il paesaggio scorre a sinistra, piu veloce da vicino"""
    c.save();rr(c,x0,y0,w,h,46);c.clip();q=C.LinearGradient(0,y0,0,y0+h);q.add_color_stop_rgb(0,.55,.84,.88);q.add_color_stop_rgb(1,.95,.93,.78);c.set_source(q);c.paint();cer(c,x0+w*.75,y0+h*.24,48,(1,.94,.66))
    for L,(sp,hy,col) in enumerate(((40,.62,(.48,.72,.74)),(130,.72,(.36,.62,.50)),(420,.86,(.56,.72,.32)))):
        P=520;o=(g*sp*v)%P;c.new_path();c.move_to(x0-P,y0+h+9)
        for i in range(81): X=x0-10+i*(w+20)/80;c.line_to(X,y0+h*hy-(.13-.035*L)*h*math.sin((X+o)*2*math.pi/P+L*2)-.03*h*math.sin((X+o)*4*math.pi/P))
        c.line_to(x0+w+10,y0+h+9);c.close_path();rgba(c,col);c.fill()
    for i in range(6):
        X=x0+w+150-((g*520*v+i*230)%1380);c.rectangle(X-7,y0+h*.70,14,h*.3);rgba(c,(.42,.26,.18));c.fill();c.new_path();c.move_to(X-46,y0+h*.80);c.line_to(X,y0+h*.44);c.line_to(X+46,y0+h*.80);c.close_path();rgba(c,(.12,.42,.36));c.fill()
    c.restore();rr(c,x0,y0,w,h,46);c.set_line_width(22);rgba(c,(.98,.96,.90));c.stroke()
def s2(c,t,g,s):
    t1=t_(2,1);fondo(c,(.90,.30,.24),(.72,.16,.16));k=ease((t-t1+.05)/.35);c.rectangle(0,470,W,860);rgba(c,(.96,.86,.68));c.fill();c.rectangle(0,1090,W,240);rgba(c,(.80,.62,.42));c.fill();c.rectangle(0,1330,W,700);rgba(c,(.64,.13,.14));c.fill()
    paesaggio(c,300,520,700,430,g)
    # sedile, passeggera, tavolino con tazza immobile
    tondo(c);rr(c,50,640,190,600,60);rgba(c,TU2);c.fill();rr(c,50,1110,420,130,50);rgba(c,TU);c.fill();rr(c,60,650,170,110,45);rgba(c,CR);c.fill()
    c.set_line_width(120);rgba(c,GI);c.move_to(240,930);c.line_to(245,1060);c.stroke();c.set_line_width(76);rgba(c,IN);c.move_to(260,1095);c.line_to(500,1100);c.line_to(515,1275);c.stroke();rr(c,480,1262,125,50,22);rgba(c,RO);c.fill()
    c.save();c.translate(262,780+3*math.sin(g*1.5));c.rectangle(-20,50,40,50);rgba(c,mix(PE,(.6,.3,.2),.2));c.fill();cer(c,-34,10,92,(.36,.16,.12));cer(c,10,4,80,PE);c.new_path();c.arc(4,-8,88,math.pi*.92,math.pi*1.93);c.close_path();rgba(c,(.36,.16,.12));c.fill()
    for x in (18,64):
        if k<.5: c.save();c.translate(x,4);c.scale(1,max(.15,1-2*k));cer(c,0,0,9,IN);c.restore()
        else: c.set_line_width(7);rgba(c,IN);c.new_path();c.arc(x,0,13,.25,2.9);c.stroke()
    c.set_line_width(7);rgba(c,(.65,.25,.22));c.new_path();c.arc(44,34,18,.3,2.6);c.stroke();cer(c,86,18,10,PE);c.restore()
    c.set_line_width(40);rgba(c,(.93,.62,.16));c.move_to(262,925);c.line_to(330,1030);c.line_to(430,1045);c.stroke();cer(c,440,1046,24,PE)
    rr(c,560,1035,470,30,14);rgba(c,WH);c.fill();c.rectangle(780,1064,28,240);rgba(c,(.72,.76,.80));c.fill()
    rr(c,690,945,120,92,22);rgba(c,RO);c.fill();c.new_path();c.arc(818,985,24,-1.5,1.5);c.set_line_width(13);rgba(c,RO);c.stroke();c.save();c.translate(750,948);c.scale(1,.2);cer(c,0,0,54,(.35,.18,.10));c.restore()
    for j in range(2):
        c.new_path()
        for i in range(12): c.line_to(732+j*34+8*math.sin(i*.6+g*3+j),925-i*7)
        c.set_line_width(6);rgba(c,WH,.7);c.stroke()
    if t<t1-.05: tit(c,'Un treno',300,120);tit(c,'a velocità costante',425,96,TU2)
    else: tit(c,'A occhi chiusi',300,108);tit(c,'sembra fermo',430,112,TU2,ease((t-t1-.6)/.3))
def passeggero(c,x,y,z,a,col,g,dietro=0):
    """in piedi, appeso alla maniglia: ruota intorno ai piedi"""
    c.save();c.translate(x,y);c.scale(z,z);c.rotate(a);tondo(c)
    for q in (-26,26): c.set_line_width(38);rgba(c,IN);c.move_to(q,-150);c.line_to(q,-22);c.stroke();rr(c,q-24-(0 if dietro else -4),-34,56,34,14);rgba(c,(.30,.16,.12));c.fill()
    rr(c,-66,-330,132,205,48);rgba(c,col);c.fill();c.set_line_width(32);rgba(c,mix(col,IN,.18));c.move_to(-48,-290);c.line_to(-70,-185);c.stroke()
    cer(c,0,-392,58,PE);c.new_path();c.arc(0,-400,62,math.pi*(.55 if dietro else .95),math.pi*(2.45 if dietro else 2.0));c.close_path();rgba(c,(.30,.15,.10));c.fill()
    if not dietro: cer(c,26,-388,7,IN);c.new_path();c.arc(28,-364,9,0,7);c.set_line_width(5);rgba(c,(.6,.2,.2));c.stroke() if abs(a)>.08 else c.new_path()
    c.restore()
def s3(c,t,g,s):
    """tre esempi: frena, accelera, curva"""
    t1=t_(3,1);fondo(c);raggi(c,540,900,GI,.16,.04*g)
    TT=[t1,t1+.62,t1+1.38];N=['frena','accelera','curva'];K=[RO,TU2,(.83,.52,.06)]
    for i in range(3):
        x=40+i*340;u=t-TT[i];on=ease((u+.12)/.2);y=520;h=690
        rr(c,x,y,320,h,36);rgba(c,mix((.99,.97,.92),K[i],.22*on));c.fill_preserve();c.set_line_width(8+4*on);rgba(c,mix((.70,.70,.70),K[i],on));c.stroke()
        c.save();rr(c,x+6,y+6,308,h-12,32);c.clip();c.rectangle(x,1090,320,140);rgba(c,(.55,.45,.38));c.fill()
        # finestrini in scorrimento (treno verso destra); per la curva vista da dietro
        if i<2:
            v=[max(0,1-ease(u/.7)),1+1.5*ease(u/.7)][i] if u>0 else 1
            d=g if u<=0 else (TT[i]+s['start'])+[min(u,.7)*.55,u*1.7][i]
            rr(c,x+40,600,240,150,24);c.save();c.clip();rgba(c,(.60,.85,.88));c.paint()
            for m in range(5): X=x+330-((d*420+m*95)%475);c.rectangle(X,640,22,130);rgba(c,(.12,.42,.36));c.fill()
            c.restore()
        else:
            cu=60*ease(u/.5);rr(c,x+60,600,200,150,24);c.save();c.clip();rgba(c,(.60,.85,.88));c.paint();rgba(c,(.56,.72,.32));c.rectangle(x,690,400,80);c.fill()
            for d in (-1,1): c.set_line_width(7);rgba(c,IN);c.move_to(x+160+d*44,760);c.curve_to(x+160+d*24,725,x+160+d*10+cu*.4,705,x+160+d*6+cu*1.3,690);c.stroke()
            c.restore()
        w=ease(u/.35)*(1+.12*math.sin(max(0,u)*9)*math.exp(-2*max(0,u))) if u>0 else 0
        a=[.21,-.21,-.21][i]*w;fx,fy=x+160,1125;passeggero(c,fx-[34,-34,-34][i]*w,fy,.86,a,[GI,RO,TU][i],g,i==2)
        c.restore()
        targa(c,N[i],x+160,1284-20,44,WH,on,K[i])
        if on>0:
            if i==0: freccia(c,x+90,805-280+42,x+90+140*ease(u/.4)+1,805-280+42,15,K[i],on)
            else: freccia(c,x+230,567,x+230-140*ease(u/.4)-1,567,15,K[i],on)
    if t<t1-.05: tit(c,'Il corpo sente',300,108);tit(c,'solo i cambi',430,122,RO,ease((t-.8)/.25))
    else: tit(c,'Il corpo sente',300,108);tit(c,'solo i cambi',430,122,RO)
def s4(c,t,g,s):
    """vista da sopra il Polo Nord: antiorario; aria, nuvole e aereo di carta ruotano insieme"""
    t1=t_(4,1);fondo(c,(.10,.20,.40),(.06,.12,.27));cx,cy=540,900;w=-g*.62   # antiorario sullo schermo
    for i in range(60): q=R[i+100];cer(c,q[0]*W,q[1]*H,2+3*q[2]**3,CR,.7)
    k=ease((t-t1+.2)/.5);q=C.RadialGradient(cx,cy,280,cx,cy,418);q.add_color_stop_rgba(0,.60,.90,.95,.25+.5*k);q.add_color_stop_rgba(1,.60,.90,.95,.03);cer(c,cx,cy,418,WH,0);c.new_path();c.arc(cx,cy,418,0,7);c.set_source(q);c.fill()
    cer(c,cx,cy,290,(.18,.56,.74));c.save();c.new_path();c.arc(cx,cy,290,0,7);c.clip();c.translate(cx,cy);c.rotate(w)
    for P in CO:
        c.new_path()
        for (a,b),(a2,b2) in zip(P,P[1:]+P[:1]):
            for m in range(5):
                A=math.radians(a+(a2-a)*m/5);B=max(0,b+(b2-b)*m/5);r=290*math.cos(math.radians(B));c.line_to(r*math.cos(A),-r*math.sin(A))
        c.close_path();rgba(c,(.96,.80,.42));c.fill()
    cer(c,0,0,30,WH);c.restore();c.new_path();c.arc(cx,cy,290,0,7);c.set_line_width(8);rgba(c,CR);c.stroke()
    c.save();c.translate(cx,cy);c.rotate(w)
    # la vasca in Italia (12 E), dritta verso l'esterno
    c.save();c.rotate(-math.radians(12)+math.pi/2);vasca(c,0,-306,.25,g,1);c.restore()
    for i in range(7):
        a=1.0+i*.78;c.save();c.rotate(a);c.translate(0,-352-14*(i%2))
        for d,r in ((-34,20),(0,30),(34,20)): cer(c,d,0,r,WH,.95*k+.0)
        c.restore()
    c.restore()
    # frecce uguali per terra e aria
    for r,col,a in ((215,RO,1),(445,(.60,.92,.95),k)):
        tondo(c)
        for b in (0,math.pi):
            A0=b-.35+w;A1=b-1.25+w;c.new_path();c.arc_negative(cx,cy,r,A0,A1);c.set_line_width(16);rgba(c,col,a);c.stroke();X,Y=cx+r*math.cos(A1),cy+r*math.sin(A1);d=A1-math.pi/2;c.new_path();c.move_to(X+42*math.cos(d),Y+42*math.sin(d));c.line_to(X+30*math.cos(d+1.9),Y+30*math.sin(d+1.9));c.line_to(X+30*math.cos(d-1.9),Y+30*math.sin(d-1.9));c.close_path();rgba(c,col,a);c.fill()
    if t<t1-.05: tit(c,'La Terra gira',300,110,WH,1,NO);tit(c,'sempre uguale',425,112,GI,ease((t-.5)/.2),NO)
    else: tit(c,'E l\'aria',300,116,WH,1,NO);tit(c,'gira con noi',425,120,(.60,.92,.95),1,NO)
    nota(c,'vista da sopra il Polo Nord, non in scala')
def s5(c,t,g,s):
    t1=t_(5,1);k=ease((t-t1+.15)/.35);fondo(c,(.72,.90,.86),(.44,.76,.74))
    if k<1:
        c.push_group()
        # giostra: un giro in pochi secondi
        c.rectangle(0,480,532,850);c.clip();rgba(c,(1,.86,.52));c.paint();cx,cy=266,850
        for i in range(12): a=i*math.pi/6+g*1.257;c.new_path();c.move_to(cx,cy);c.arc(cx,cy,205,a,a+math.pi/6);c.close_path();rgba(c,(RO,CR)[i%2]);c.fill()
        cer(c,cx,cy,34,GI)
        for i in range(4):
            a=i*math.pi/2+g*1.257+.25;x,y=cx+165*math.cos(a),cy+165*math.sin(a);cer(c,x+20*math.cos(a),y+20*math.sin(a),32,TU);cer(c,x+20*math.cos(a),y+20*math.sin(a),20,(.32,.16,.10))
        c.reset_clip();c.rectangle(548,480,532,850);c.clip();rgba(c,(.12,.22,.44));c.paint();globo(c,814,850,205,20-g*.25)
        c.reset_clip();targa(c,'giostra',266,570,46,WH,1,RO);targa(c,'Terra',814,570,46,IN,1,GI);text(c,'1 giro in',266,1150,46,IN);text(c,'5 secondi',266,1225,66,RO);text(c,'1 giro in',814,1150,46,CR);text(c,'24 ore',814,1225,66,GI)
        c.pop_group_to_source();c.paint_with_alpha(1-k)
    if k>0:
        c.push_group();fondo(c,(.72,.90,.86),(.44,.76,.74));raggi(c,540,820,WH,.16,.05*g);d=ease((t-t1-1.0)/1.2);tondo(c)
        # bilancia con anguria e cassa
        rr(c,190,1010,700,46,20);rgba(c,(.70,.76,.80));c.fill();rr(c,250,1056,580,215,40);rgba(c,RO);c.fill();rr(c,315,1092,450,140,22);rgba(c,(.06,.12,.16));c.fill();v=100-.3*d;text(c,f'{v:.1f} kg'.replace('.',','),540,1195,96,(.56,1,.66))
        y=-7*d;c.save();c.translate(0,y);rr(c,290,640,500,370,20);rgba(c,(.80,.56,.32));c.fill()
        for i in range(4): rr(c,304,656+i*88,472,74,10);rgba(c,(.91,.70,.44));c.fill()
        for x in (310,722): c.rectangle(x,644,48,362);rgba(c,(.70,.46,.26));c.fill()
        targa(c,'100 kg',540,850,70,WH);c.restore()
        # il peso tolto: 0,3 su 100
        q=ease((t-t1-1.3)/.4);freccia(c,905,900,905,900-150*q-1,22,TU2,q);targa(c,'-0,3',905,980,50,WH,q,TU2)
        c.pop_group_to_source();c.paint_with_alpha(k)
    if t<t1-.1: tit(c,'E la curva?',300,120);tit(c,'È dolcissima',430,108,RO,ease((t-t_(5,0)-1.1)/.3))
    else: tit(c,'Appena lo 0,3%',300,112,RO);tit(c,'di peso in meno',425,100)
    nota(c,'valore massimo, all\'equatore' if t>=t1-.1 else 'non in scala')
def termo(c,x,y,h,s):
    rr(c,x-24,y-h,48,h,24);rgba(c,WH);c.fill();cer(c,x,y+10,42,WH);cer(c,x,y+10,30,RO);rr(c,x-11,y-h*.52,22,h*.55,11);rgba(c,RO);c.fill()
    for i in range(5): c.set_line_width(5);rgba(c,IN);c.move_to(x+8,y-h*.88+i*h*.17);c.line_to(x+24,y-h*.88+i*h*.17);c.stroke()
    targa(c,s,x+100,y-h*.5+72,46,WH)
def mano(c,x,y,g,a=1,tr=0):
    """mano aperta appoggiata, vista di fronte"""
    x+=tr*5*math.sin(g*46);c.save();c.translate(x,y);tondo(c)
    for col,e in ((mix(PE,(.35,.12,.10),.55),12),(PE,0)):
        rgba(c,col)
        for dx,L,an in ((-58,128,-.16),(-20,155,-.04),(20,150,.06),(56,118,.18)): c.set_line_width(38+e);c.move_to(dx,-20);c.line_to(dx+L*math.sin(an),-20-L);c.stroke()
        c.set_line_width(42+e);c.move_to(62,60);c.line_to(128,-6);c.stroke();rr(c,-80-e/2,-50-e/2,160+e,160+e,54);c.fill();c.set_line_width(100+e);c.move_to(0,100);c.line_to(0,190);c.stroke()
    rr(c,-68,186,136,130,20);rgba(c,RO);c.fill();c.restore()
def s6(c,t,g,s):
    """la domanda di domani: due pannelli alla stessa temperatura"""
    t1=t_(6,1);t0=t_(6,0);fondo(c);c.save();c.rectangle(0,480,W,850);c.clip()
    # legno
    c.rectangle(0,480,534,850);rgba(c,(.78,.52,.30));c.fill()
    for i in range(11):
        c.new_path()
        for j in range(30): yy=480+j*30;c.line_to(25+i*50+14*math.sin(yy/120+i*.7)+9*math.sin(yy/47+i),yy)
        c.set_line_width(7);rgba(c,(.60,.36,.19),.75);c.stroke()
    # metallo
    q=C.LinearGradient(546,480,W,1330)
    for p,v in ((0,.62),(.25,.90),(.45,.70),(.7,.95),(1,.66)): q.add_color_stop_rgb(p,v*.93,v*.98,v)
    c.rectangle(546,480,534,850);c.set_source(q);c.fill()
    for x in (580,1046):
        for y in (515,1165): cer(c,x,y,15,(.42,.48,.54));c.set_line_width(4);rgba(c,(.25,.3,.35));c.move_to(x-8,y-8);c.line_to(x+8,y+8);c.stroke()
    c.rectangle(534,480,12,850);rgba(c,IN);c.fill();a=ease((t-t0-.75)/.3);mano(c,266,960-0*a+140*(1-ease((t+.1)/.4)),g)
    tr=1 if t>t0+.9 else 0;mano(c,810,960+140*(1-ease((t+.1)/.4)),g,1,tr)
    for i in range(6):
        if tr:
            b=i*math.pi/3+.3;r=205+10*math.sin(g*3+i);x,y=810+r*math.cos(b),905+r*.78*math.sin(b);c.set_line_width(7);rgba(c,(.10,.42,.78),a)
            for m in range(3): z=m*math.pi/3+g*.6;c.move_to(x-27*math.cos(z),y-27*math.sin(z));c.line_to(x+27*math.cos(z),y+27*math.sin(z))
            c.stroke()
    c.restore()
    z=ease((t-t0-2.5)/.35)
    if z>0:
        c.save();c.translate(0,60*(1-z));termo(c,100,660,150,'20°');termo(c,646,660,150,'20°');c.restore()
    targa(c,'legno',400,560,44,WH,1,(.42,.24,.12));targa(c,'metallo',930,560,44,WH,1,(.28,.36,.44))
    tit(c,'Perché il metallo',300,100);tit(c,'sembra più freddo?',420,98,(.10,.42,.78),ease((t-t0-.8)/.25))
    q=ease((t-t1)/.3)
    if q>0: rr(c,60,1180,960,150,40);rgba(c,IN,.97*q);c.fill();text(c,'Tu che ne dici?',W/2,1240,52,GI,q);text(c,'Iscriviti: domani la risposta',W/2,1304,46,WH,ease((t-t1-.7)/.3))
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('ding',.05+.13*k,.035,420+70*k) for k in range(8)]+[('plop',f(0,1),.2),('plop',T[1]['start']+.05,.22),('ding',f(1,1)+.45,.06,740),('plop',T[2]['start']+.1,.18),('ding',f(2,1),.05,880),('ding',f(2,1)+.6,.05,660)]+[('plop',f(3,1)+x,.30) for x in (0,.62,1.38)]+[('ding',T[4]['start']+.1,.05,620),('ding',f(4,1),.06,930),('plop',T[5]['start']+.1,.2),('ding',f(5,1),.05,700)]+[('ding',f(5,1)+1.0+.2*k,.035,1200-60*k) for k in range(6)]+[('plop',T[6]['start']+.1,.22),('ding',f(6,0)+.9,.06,1480),('ding',f(6,0)+2.5,.06,990),('ding',f(6,1),.07,880),('ding',f(6,1)+.7,.08,1320)]
