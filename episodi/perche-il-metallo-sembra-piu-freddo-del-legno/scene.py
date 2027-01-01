from base import *
# banco da laboratorio in cucina: piastrelle menta, legno miele, acciaio azzurro; il calore e fatto di faville arancioni
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): k=min(1,max(0,k)); return tuple(x*(1-k)+y*k for x,y in zip(a,b))
ME,ME2,LE,LE2,AC,AC2,CA,BL,IN,PE,CO=(.72,.90,.80),(.58,.81,.71),(.86,.60,.32),(.66,.41,.19),(.80,.86,.92),(.50,.59,.69),(1,.46,.12),(.16,.50,.92),(.15,.11,.27),(.96,.74,.60),(1,.95,.84)
R=np.random.default_rng(23).uniform(0,1,(700,6))
def fondo(c,a,b):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def tit(c,s,y,z,col=IN,a=1,bo=(1,1,.97)):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>940: z*=940/w;font(c,z);w=c.text_extents(s)[4]
    c.new_path();c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.2);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,bo,.96*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def targa(c,s,x,y,z=42,col=WH,a=1,fo=IN):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4];rr(c,x-w/2-24,y-z*1.08,w+48,z*1.55,z*.6);rgba(c,fo,.95*a);c.fill();text(c,s,x,y,z,col,a)
def nota(c,s): targa(c,s,W/2,1316,30,WH,.85)
def cer(c,x,y,r,col,a=1): c.new_path();c.arc(x,y,max(.1,r),0,7);rgba(c,col,a);c.fill()
def ell(c,x,y,rx,ry,col,a=1): c.save();c.translate(x,y);c.scale(max(.01,rx),max(.01,ry));c.new_path();c.arc(0,0,1,0,7);c.restore();rgba(c,col,a);c.fill()
def tondo(c): c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
def fav(c,x,y,r,a=1,col=CA):
    if a<=0: return
    g=C.RadialGradient(x,y,0,x,y,r*2.4);g.add_color_stop_rgba(0,*col,.55*a);g.add_color_stop_rgba(1,*col,0);c.new_path();c.arc(x,y,r*2.4,0,7);c.set_source(g);c.fill();cer(c,x,y,r,col,a);cer(c,x,y,r*.5,(1,.90,.45),a)
def freccia(c,x0,y0,x1,y1,w,col,a=1):
    if a<=0: return
    tondo(c);b=math.atan2(y1-y0,x1-x0);c.set_line_width(w);rgba(c,col,a);c.move_to(x0,y0);c.line_to(x1-w*1.3*math.cos(b),y1-w*1.3*math.sin(b));c.stroke();c.new_path();c.move_to(x1,y1)
    for d in (2.55,-2.55): c.line_to(x1+w*2.8*math.cos(b+d),y1+w*2.8*math.sin(b+d))
    c.close_path();c.fill()
def piastrelle(c,y1=1130):
    c.rectangle(0,0,W,y1);rgba(c,ME2);c.fill()
    for j in range(8):
        for i in range(8): v=.05*R[i*9+j][0];rr(c,i*154-70+(j%2)*77,-30+j*154,146,146,16);rgba(c,mix(ME,WH,.25*v*10));c.fill()
    c.rectangle(0,y1,W,H);rgba(c,(.36,.25,.42));c.fill();c.rectangle(0,y1,W,26);rgba(c,(.52,.38,.56));c.fill()
def legno(c,x,y,w,h,r=26):
    c.save();rr(c,x,y,w,h,r);c.clip();rgba(c,LE);c.paint();tondo(c)
    for i in range(int(h/26)+1):
        c.set_line_width(5+3*R[i][2]);rgba(c,LE2,.55);c.new_path();Y=y+14+i*26
        for k in range(21): X=x+w*k/20;c.line_to(X,Y+7*math.sin(X/90+i*1.3)+4*math.sin(X/37+i))
        c.stroke()
    c.restore();rr(c,x,y,w,h,r);c.set_line_width(7);rgba(c,LE2);c.stroke()
def metallo(c,x,y,w,h,g=0,r=14):
    c.save();rr(c,x,y,w,h,r);c.clip();q=C.LinearGradient(x,y,x+w,y+h);q.add_color_stop_rgb(0,.90,.94,.97);q.add_color_stop_rgb(.5,*AC);q.add_color_stop_rgb(1,.60,.69,.78);c.set_source(q);c.paint()
    for d in (0,90): X=x+((g*130+d)%(w+500))-250;c.new_path();c.move_to(X,y);c.line_to(X+46,y);c.line_to(X-40,y+h);c.line_to(X-86,y+h);c.close_path();rgba(c,WH,.42);c.fill()
    c.restore();rr(c,x,y,w,h,r);c.set_line_width(7);rgba(c,AC2);c.stroke()
def ghiaccio(c,x,y,s,m,g=0):
    """cubetto appoggiato in (x,y); m: quanto e sciolto (0..1)"""
    if m>0: ell(c,x,y+2,s*(.55+.22*m),s*.075+s*.02*m,(.55,.84,.98),.85);ell(c,x-s*.3*m,y-2,s*.3,s*.025,WH,.6)
    k=max(0,1-m)
    if k<.03: return
    w=s*(.45+.55*k);h=s*k**.8;r=min(w,h)*(.16+.30*m);rr(c,x-w/2,y-h,w,h,r);q=C.LinearGradient(x-w/2,y-h,x+w/2,y);q.add_color_stop_rgba(0,.96,1,1,.96);q.add_color_stop_rgba(1,.58,.84,.99,.92);c.set_source(q);c.fill_preserve();c.set_line_width(6);rgba(c,(.35,.66,.90));c.stroke()
    tondo(c);c.set_line_width(8*k+2);rgba(c,WH,.95);c.move_to(x-w*.32,y-h*.55);c.line_to(x-w*.10,y-h*.80);c.stroke();c.move_to(x-w*.30,y-h*.28);c.line_to(x+w*.08,y-h*.72);c.stroke()
def orologio(c,x,y,r,v):
    cer(c,x,y,r+12,IN);cer(c,x,y,r,CO);tondo(c)
    for i in range(12): a=i*math.pi/6;c.set_line_width(5);rgba(c,IN);c.move_to(x+r*.80*math.cos(a),y+r*.80*math.sin(a));c.line_to(x+r*.90*math.cos(a),y+r*.90*math.sin(a));c.stroke()
    a=-math.pi/2+v*2*math.pi;c.new_path();c.move_to(x,y);c.arc(x,y,r*.72,-math.pi/2,a);c.close_path();rgba(c,CA,.35);c.fill();c.set_line_width(9);rgba(c,CA);c.move_to(x,y);c.line_to(x+r*.70*math.cos(a),y+r*.70*math.sin(a));c.stroke();cer(c,x,y,10,IN)
def s0(c,t,g,s):
    """gara di scioglimento"""
    t1=t_(0,1);piastrelle(c);v=ease((t-.1)/4.9)
    for x in (70,570): ell(c,x+220,1196,235,18,IN,.45)
    legno(c,50,1030,440,160);metallo(c,590,1030,440,160,g*.6)
    m=min(1,(.06*t+.94*ease((t-.4)/4.0)));ghiaccio(c,270,1032,270,.035*t,g);ghiaccio(c,810,1032,270,m,g)
    for i in range(6):
        q=R[i+40];p=(g*.9+q[2])%1;w=270*(1-.5*m)
        if .05<m<.9: cer(c,810+(q[0]-.5)*w*.9,1030-(1-p)*210*(1-m),8*(1-.3*p),(.45,.78,.98),.9)
    orologio(c,540,640,84,v);targa(c,'legno',270,1142,46,WH,1,LE2);targa(c,'metallo',810,1142,46,WH,1,(.28,.38,.50))
    if t<t1-.1: tit(c,'Stessa stanza,',300,104);tit(c,'stesso ghiaccio',430,104,BL)
    else: tit(c,'Sul metallo',300,112);tit(c,'sparisce prima!',430,110,BL)
    nota(c,'tempo accelerato')
def mano(c,x,y,z,g,fr=0,fl=1):
    """mano di profilo con l'indice che tocca in (x,y); fr: freddo"""
    c.save();c.translate(x,y);c.scale(z*fl,z);tondo(c);P=PE;O=(.78,.48,.38)
    def dito(pts,w):
        for k,col in ((14,O),(0,P)):
            c.set_line_width(w+k);rgba(c,col);c.new_path();c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(*p)
            c.stroke()
    dito([(150,-330),(112,-180),(128,-96)],58);dito([(205,-320),(178,-170),(190,-100)],58)
    for k,col in ((7,O),(0,P)): rr(c,40-k,-470-k,240+2*k,250+2*k,80);rgba(c,col);c.fill()
    dito([(90,-330),(30,-190),(0,-34)],62)
    c.set_line_width(62);rgba(c,P);c.move_to(90,-330);c.line_to(60,-265);c.stroke()
    dito([(235,-300),(150,-235),(118,-262)],56)
    rr(c,90,-640,210,210,30);rgba(c,(.93,.34,.36));c.fill();rr(c,74,-462,240,46,20);rgba(c,(1,.55,.52));c.fill()
    if fr>0:
        q=C.LinearGradient(0,0,0,-150);q.add_color_stop_rgba(0,*BL,.85*fr);q.add_color_stop_rgba(1,*BL,0);c.set_line_width(60);c.set_source(q);c.move_to(0,-34);c.line_to(26,-170);c.stroke()
    c.set_line_width(6);rgba(c,O);c.new_path();c.arc(-6,-30,15,2.2,4.3);c.stroke();c.restore()
def brivido(c,x,y,a,g):
    tondo(c)
    for d in (-1,):
        for k in range(2):
            c.new_path();X=x+d*(66+34*k)
            for i in range(9): c.line_to(X+(9 if i%2 else -9)+3*math.sin(g*40+i),y-130+i*18)
            c.set_line_width(8);rgba(c,BL,a*(1-.35*k));c.stroke()
def fiocco(c,x,y,r,a):
    tondo(c);c.set_line_width(r*.16);rgba(c,BL,a)
    for i in range(6):
        b=i*math.pi/3;u,v=math.cos(b),math.sin(b);c.move_to(x,y);c.line_to(x+r*u,y+r*v);c.stroke()
        for d in (-.6,.6): c.move_to(x+r*.6*u,y+r*.6*v);c.line_to(x+r*.6*u+r*.3*math.cos(b+d),y+r*.6*v+r*.3*math.sin(b+d));c.stroke()
def s1(c,t,g,s):
    t1=t_(1,1);fondo(c,(1,.90,.62),(.98,.74,.50))
    for i in range(7):
        for j in range(12): cer(c,i*180+(j%2)*90,j*130+480,11,WH,.35)
    c.rectangle(0,1130,W,900);rgba(c,(.36,.25,.42));c.fill();c.rectangle(0,1130,W,26);rgba(c,(.52,.38,.56));c.fill()
    legno(c,50,1060,440,150);metallo(c,590,1060,440,150,g*.6);a=ease((t-1.0)/.25);e=.0+ease((t+.1)/.45);e2=ease((t-.45)/.45);tr=4*math.sin(g*45)*a*(1-ease((t-3.2)/.4))
    mano(c,215,1058-45*(1-e),.80,g);mano(c,765+tr,1058-45*(1-e2),.80,g,a);brivido(c,765,1000,a,g)
    for i in range(3): fiocco(c,(640,960,1010)[i],(760,640,860)[i]+12*math.sin(g*2+i),(44,36,28)[i],ease((t-1.1-.15*i)/.3))
    targa(c,'legno',330,1165,46,WH,1,LE2);targa(c,'metallo',870,1165,46,WH,1,(.28,.38,.50))
    targa(c,'la domanda di ieri',W/2,215,44,WH,1,BL)
    if t<t1-.05: tit(c,'Il metallo sembra',330,100);tit(c,'più freddo',445,118,BL)
    else: tit(c,'Perché sembra',330,104);tit(c,'più freddo?',445,124,BL)
def termometro(c,x,y,v,col,a=1):
    """sonda digitale: punta appoggiata in (x,y)"""
    c.save();c.translate(x,y);tondo(c);c.set_line_width(20);rgba(c,(.66,.70,.76));c.move_to(0,-8);c.line_to(0,-170);c.stroke();rr(c,-165,-400,330,240,54);rgba(c,WH);c.fill_preserve();c.set_line_width(10);rgba(c,IN);c.stroke();rr(c,-130,-366,260,128,24);rgba(c,(.13,.22,.20));c.fill();text(c,f'{v:.0f}°C',0,-278,80,(.62,1,.70));cer(c,-56,-200,16,col);cer(c,56,-200,16,(.75,.78,.82));c.restore()
def s2(c,t,g,s):
    t1=t_(2,1);piastrelle(c,1130);legno(c,50,1030,440,170);metallo(c,590,1030,440,170,g*.6)
    v=ease((t-.1)/1.8);e=pop((t+.2)/.5);termometro(c,270,1030-260*(1-e),18+6*v,LE);termometro(c,810,1030-260*(1-e),18+6*v,BL)
    k=pop((t-t1+.05)/.35)
    if t>t1-.05: cer(c,540,730,78*k,(1,.80,.22));tondo(c);c.set_line_width(20*k);rgba(c,IN);[(c.move_to(540-36*k,730+d),c.line_to(540+36*k,730+d),c.stroke()) for d in (-19*k,19*k)]
    targa(c,'legno',270,1142,46,WH,1,LE2);targa(c,'metallo',810,1142,46,WH,1,(.28,.38,.50))
    if t<t1-.05: tit(c,'E il termometro?',330,110)
    else: tit(c,'Sono uguali:',300,106);tit(c,'24 °C',445,140,CA)
def dito(c,x,y,z,fr=0,te=0):
    """polpastrello ingrandito che preme in (x,y)"""
    c.push_group();c.save();c.translate(x,y);c.scale(z,z);c.new_path();c.move_to(-150,-620);c.line_to(-150,-150);c.curve_to(-150,-30,-90,0,0,0);c.curve_to(90,0,150,-30,150,-150);c.line_to(150,-620);c.close_path();q=C.LinearGradient(0,-500,0,0);q.add_color_stop_rgb(0,1,.66,.48);q.add_color_stop_rgb(.55,*mix((1,.66,.48),PE,.5));q.add_color_stop_rgb(1,*mix((1,.70,.54),(.42,.66,.95),fr));c.set_source(q);c.fill_preserve();c.set_line_width(9);rgba(c,(.72,.38,.28));c.stroke()
    c.new_path();c.move_to(150,-420);c.curve_to(96,-420,86,-300,92,-210);c.curve_to(98,-150,130,-140,149,-150);c.close_path();rgba(c,mix((1,.87,.80),(.72,.80,.98),fr));c.fill_preserve();c.set_line_width(6);rgba(c,(.72,.38,.28),.7);c.stroke();c.restore();c.pop_group_to_source();P=c.get_source();m=C.LinearGradient(0,y-620*z+10,0,y-620*z+170*z);m.add_color_stop_rgba(0,0,0,0,0);m.add_color_stop_rgba(1,0,0,0,1);c.set_source(P);c.mask(m)
def s3(c,t,g,s):
    """34 sopra, 24 sotto: il calore scende"""
    t1=t_(3,1);fondo(c,(1,.80,.55),(.55,.72,.90));Y=1000;rr(c,-30,Y,W+60,330,10);rgba(c,(.62,.74,.86));c.fill();c.rectangle(0,Y,W,12);rgba(c,(.42,.55,.70));c.fill();c.rectangle(0,Y+320,W,700);rgba(c,(.36,.25,.42));c.fill()
    dito(c,540,Y+2-120*(1-ease((t+.1)/.4)),.86);k=ease((t-t1+.15)/.4)
    for i in range(46):
        q=R[i+60];x0=540+(q[0]-.5)*210
        if k<=0: fav(c,x0+6*math.sin(g*5+i),520+q[1]*420+6*math.cos(g*6+i*2),13)
        else:
            p=(max(0,t-t1+.15)*.50+q[1])%1;y=520+p*730;u=max(0,(y-Y)/250);x=x0+(q[0]-.5)*700*u;fav(c,x+5*math.sin(g*5+i),y,13,min(1,p*9)*(1-u**2))
    targa(c,'pelle: circa 34 °C',540,610 if 0 else 560,50,WH,ease((t-1.1)/.3),(.84,.28,.16))
    targa(c,'oggetto: 24 °C',540,1222,50,WH,ease((t-.5)/.3),(.20,.38,.62))
    for d in (-1,1): freccia(c,540+d*240,760,540+d*240,760+200*k+1,30,CA,k)
    if t<t1-.05: tit(c,'La tua pelle',300,108);tit(c,'è più calda',430,116,(.88,.28,.10))
    else: tit(c,'Il calore',300,116);tit(c,'esce dalla mano',430,106,(.88,.28,.10))
    nota(c,'faville = calore, schema semplificato')
def s4(c,t,g,s):
    """due sezioni affiancate: nel legno il calore ristagna vicino al dito, nel metallo si sparge"""
    t1=t_(4,1);c.rectangle(0,0,W,H);rgba(c,(1,.90,.72));c.fill();Y=880;c.rectangle(540,0,540,H);rgba(c,(.78,.88,.98));c.fill()
    on=ease((t-t1+.15)/.3);legno(c,-30,Y,566,420,8);metallo(c,546,Y,566,420,g*.5,8);fr=ease((t-t1-.5)/1.3)
    c.save();c.rectangle(0,480,540,400+6);c.clip();dito(c,270,Y+2,.68,.06);c.restore();c.save();c.rectangle(540,480,540,406);c.clip();dito(c,810,Y+2,.68,fr);c.restore()
    c.save();c.rectangle(0,480,538,820);c.clip()
    # diffusione: la distanza cresce piano e si attenua
    for i in range(40):
        q=R[i+120];p=(t*.16+q[2])%1;a=.25+2.64*q[0]
        if p<.35: y=560+(Y-560)*(p/.35);x=270+(q[0]-.5)*120;fav(c,x+4*math.sin(g*5+i),y,11,min(1,p*12))
        else: u=(p-.35)/.65;d=135*u**.6;fav(c,270+(q[0]-.5)*120*(1-u)+d*math.cos(a)+5*math.sin(g*6+i),Y+8+d*math.sin(a),11,1-u**4)
    c.restore();c.save();c.rectangle(542,480,538,820);c.clip()
    V=.16*(1-on)+.85*on
    for i in range(84):
        q=R[i+200];p=(((t*.16 if t<t1 else t1*.16+(t-t1)*.85))+q[2])%1;a=.10+2.94*q[0]
        if i>=40 and on<.5: continue
        if p<.25: y=560+(Y-560)*(p/.25);fav(c,810+(q[0]-.5)*120,y,11,min(1,p*12)*(1 if on>0 else .9))
        else: u=(p-.25)/.75;d=470*u;fav(c,810+(q[0]-.5)*120*(1-u)+d*math.cos(a),Y+8+d*math.sin(a),11,1-u**3)
    c.restore();c.rectangle(544,480,540,820);rgba(c,(.78,.88,.98),.72*(1-on));c.fill();c.rectangle(536,480,8,850);rgba(c,WH);c.fill()
    targa(c,'legno',270,1250,50,WH,1,LE2);targa(c,'metallo',810,1250,50,WH,1,(.28,.38,.50))
    if t<t1-.05: tit(c,'Nel legno',300,112,LE2);tit(c,'passa piano',430,112)
    else: tit(c,'Nel metallo',300,112,BL);tit(c,'corre via',430,124)
    nota(c,'sezione, schema semplificato')
def s5(c,t,g,s):
    """percorso inverso: dalla stanza e dal blocco verso il ghiaccio"""
    t1=t_(5,1);fondo(c,(.20,.15,.38),(.36,.26,.52));YY=(800,1230)
    for r in (0,1):
        y=YY[r]-90;(legno if r==0 else metallo)(c,40,y,1000,120,*(() if r==0 else (g*.5,)))
        on=1 if r==0 else ease((t-t1+.2)/.3);v=.13 if r==0 else .13+.0;tt=t*.13 if r==0 or t<t1 else t1*.13+(t-t1)*.62
        m=.10+.025*t if r==0 else .10+.025*t+.52*ease((t-t1+.1)/2.0);h=215*max(0,1-m)**.8
        ghiaccio(c,540,y+2,215,m,g)
        n=26 if r==0 or t<t1 else 52
        for i in range(n):
            q=R[i+300+60*r];d=-1 if q[0]<.5 else 1;p=(tt+q[2])%1;X0=540+d*(470 if r else 300)
            if p<.75: u=p/.75;x=X0+(540+d*60*q[3]-X0)*u;Y=y+30+66*q[1];fav(c,x,Y+(y+12-Y)*max(0,u-.7)/.3,10,min(1,p*8))
            else: u=(p-.75)/.25;fav(c,540+d*60*q[3],y+12-u*h*.62,10,1-u)
        targa(c,'legno' if r==0 else 'metallo',180,y-40,46,WH,1,LE2 if r==0 else (.28,.38,.50))
    k=ease((t-1.1)/.3)
    for r in (0,1): freccia(c,760,YY[r]-130,760-90*k-1,YY[r]-130,20,CA,k) if 0 else None
    if t<t1-.05: tit(c,'Nel ghiaccio',300,112);tit(c,'il calore entra',430,110,(.90,.30,.08))
    else: tit(c,'Dal metallo',300,112,BL);tit(c,'arriva prima',430,116,(.90,.30,.08))
    nota(c,'faville = calore, schema semplificato')
def s6(c,t,g,s):
    """domanda di domani: vetta innevata vicino al sole, valle verde"""
    t1=t_(6,1);fondo(c,(.30,.62,.95),(.80,.93,.98));cer(c,850,590,92+4*math.sin(g*3),(1,.86,.30))
    for i in range(12): a=i*math.pi/6+g*.3;tondo(c);c.set_line_width(13);rgba(c,(1,.86,.30));c.move_to(850+118*math.cos(a),590+118*math.sin(a));c.line_to(850+150*math.cos(a),590+150*math.sin(a));c.stroke()
    for pts,col in (([(-60,1200),(150,820),(330,1010),(430,900),(700,1200)],(.52,.66,.84)),([(560,1200),(820,880),(960,990),(1040,930),(1200,1200)],(.58,.72,.88))):
        c.new_path();[c.line_to(*p) for p in pts];c.close_path();rgba(c,col);c.fill()
    c.new_path();[c.line_to(*p) for p in ((90,1230),(300,900),(380,820),(520,560),(610,690),(670,740),(860,1030),(1000,1230))];c.close_path();rgba(c,(.38,.40,.58));c.fill()
    c.new_path();[c.line_to(*p) for p in ((520,560),(610,690),(670,740),(860,1030),(1000,1230),(620,1230),(560,980),(600,800))];c.close_path();rgba(c,(.29,.30,.48));c.fill()
    c.new_path();[c.line_to(*p) for p in ((520,560),(610,690),(670,740),(725,824),(668,806),(630,860),(585,800),(530,880),(480,810),(430,850),(380,820))];c.close_path();rgba(c,WH);c.fill()
    for i in range(8): cer(c,i*170-40,1260,120,(.34,.66,.38));
    c.rectangle(0,1240,W,800);rgba(c,(.28,.56,.34));c.fill()
    for i in range(44):
        q=R[i+400];p=(g*.16+q[1])%1;x=300+460*q[0]+30*math.sin(g+i);y=600+p*260
        cer(c,x,y,4+4*q[2],WH,.95*math.sin(p*math.pi))
    # escursionista infreddolito in vetta
    b=2.5*math.sin(g*30);c.save();c.translate(520+b,566);c.scale(.62,.62);tondo(c);c.set_line_width(20);rgba(c,IN)
    for d in (-14,14): c.move_to(d,-40);c.line_to(d,0);c.stroke()
    rr(c,-34,-118,68,86,26);rgba(c,(.95,.35,.28));c.fill();cer(c,0,-140,28,PE);c.new_path();c.arc(0,-148,30,math.pi,0);c.close_path();rgba(c,(.99,.76,.22));c.fill();cer(c,0,-182,10,WH);c.restore()
    targa(c,'freddo!',300,660,44,WH,ease((t-1.0)/.3),BL)
    tit(c,'Perché in montagna',285,92);tit(c,'fa più freddo?',402,112,(.10,.36,.80),ease((t-.9)/.25))
    targa(c,'eppure il Sole è più vicino',540,1120,42,IN,ease((t-1.9)/.3)*(1-ease((t-t1+.1)/.25)),(1,.86,.30))
    q=ease((t-t1)/.3)
    if q>0: rr(c,60,1180,960,150,40);rgba(c,IN,.97*q);c.fill();text(c,'Tu che dici?',W/2,1240,52,(1,.86,.30),q);text(c,'Iscriviti: domani la risposta',W/2,1304,46,WH,ease((t-t1-.8)/.3))
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('ding',.1,.07,1180)]+[('plop',.9+.42*k,.10) for k in range(9)]+[('plop',T[1]['start']+.25,.2),('plop',T[1]['start']+.8,.2),('ding',T[1]['start']+1.05,.06,1660),('ding',f(1,1),.06,830)]+[('ding',T[2]['start']+.15+.2*k,.03,700+60*k) for k in range(8)]+[('ding',f(2,1),.09,1320),('plop',T[3]['start']+.2,.2)]+[('plop',f(3,1)+.24*k,.10) for k in range(6)]+[('plop',T[4]['start']+.4,.10),('plop',T[4]['start']+1,.10)]+[('plop',f(4,1)+.13*k,.10) for k in range(15)]+[('ding',f(5,0)+1.2,.05,740)]+[('plop',f(5,1)+.13*k,.10) for k in range(11)]+[('plop',T[6]['start']+.05,.2),('ding',f(6,0)+.9,.06,990),('ding',f(6,1),.07,880),('ding',f(6,1)+.8,.08,1320)]
