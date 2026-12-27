from base import *
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): return tuple(x*(1-k)+y*k for x,y in zip(a,b))
NO,VE,LU,AM=(.02,.06,.07),(.10,.27,.24),(.80,1,.36),(1,.80,.30)
PE,PC=(.15,.17,.19),(.29,.32,.34)
RN=np.random.default_rng(12).uniform(0,1,(300,5))
def fondo(c,a,b):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def tit(c,s,y,z,col=WH,a=1):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>940: z*=940/w;font(c,z);w=c.text_extents(s)[4]
    c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.15);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(0,.04,.05,.8*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def nota(c,s): text(c,s,W/2,1312,32,WH,.65,False)
def alone(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.35,*col,a*.35);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def mandorla(c,x,y,w,d):
    c.new_path();c.move_to(x-w,y+d*w*.22);c.curve_to(x-w*.55,y-w*.95,x+w*.55,y-w*.95,x+w,y-d*w*.22);c.curve_to(x+w*.5,y+w*.85,x-w*.5,y+w*.85,x-w,y+d*w*.22);c.close_path()
def occhio(c,x,y,w,d,sh,luce,ap=1):
    """occhio di gatto di fronte: a brillare e la pupilla. sh: riflesso, luce: illuminazione"""
    c.save();c.translate(x,y);c.scale(1,max(.06,ap));c.translate(-x,-y)
    mandorla(c,x,y,w,d);c.set_source_rgb(*mix((.02,.035,.04),(.42,.62,.22),luce));c.fill_preserve();c.save();c.clip()
    c.save();c.translate(x,y);c.scale(.80,1);c.arc(0,0,w*.68,0,7);c.restore()
    g=C.RadialGradient(x,y,w*.05,x,y,w*.68);k=mix((0,.005,.01),(.95,1,.62),sh);g.add_color_stop_rgb(0,*k);g.add_color_stop_rgb(1,*mix((0,.005,.01),(.62,.95,.25),sh));c.set_source(g);c.fill()
    c.arc(x-w*.28,y-w*.32,w*.11,0,7);rgba(c,WH,.85*luce);c.fill();c.restore()
    mandorla(c,x,y,w,d);c.set_line_width(w*.10);c.set_source_rgb(*mix((.03,.05,.055),(.06,.07,.08),luce));c.stroke();c.restore()
    if sh>0 and ap>.4: alone(c,x,y,w*2.6,LU,.55*sh)
def muso(c,x,y,r,sh,luce,ap=1,g=0):
    P=mix((.018,.035,.04),PE,luce);Q=mix((.05,.085,.09),PC,luce)
    tw=.04*max(0,math.sin(g*2.1))**8
    for d in (-1,1):
        c.save();c.translate(x+d*r*.62,y-r*.62);c.rotate(d*tw*3)
        for k,col in ((1,P),(.6,mix((.03,.05,.055),(.55,.36,.38),luce))):
            c.new_path();c.move_to(-d*r*.42*k,-r*.10+r*.1*(1-k));c.line_to(d*r*.20*k,-r*.78*k);c.line_to(d*r*.36*k,r*.34*k);c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(r*.07*k);rgba(c,col);c.fill_preserve();c.stroke()
        c.restore()
    c.save();c.translate(x,y);c.scale(1.1,.94);c.arc(0,0,r,0,7);c.restore();gg=C.RadialGradient(x,y+r*.2,r*.1,x,y,r*1.1);gg.add_color_stop_rgb(0,*Q);gg.add_color_stop_rgb(1,*P);c.set_source(gg);c.fill_preserve();c.set_line_width(r*.02);rgba(c,mix((.10,.16,.17),(.40,.45,.46),luce));c.stroke()
    c.set_line_width(r*.05);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,mix(P,(.08,.09,.10),luce))
    for k in (-1,0,1): c.move_to(x+k*r*.18,y-r*.80);c.line_to(x+k*r*.12,y-r*.55);c.stroke()
    for d in (-1,1): occhio(c,x+d*r*.45,y-r*.08,r*.30,-d,sh,luce,ap)
    c.new_path();c.move_to(x-r*.11,y+r*.30);c.line_to(x+r*.11,y+r*.30);c.line_to(x,y+r*.42);c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(r*.05);rgba(c,mix((.05,.07,.075),(.85,.50,.52),luce));c.fill_preserve();c.stroke()
    c.set_line_width(r*.028);rgba(c,mix((.07,.11,.115),(.03,.03,.04),luce))
    for d in (-1,1): c.move_to(x,y+r*.43);c.curve_to(x,y+r*.60,x+d*r*.20,y+r*.62,x+d*r*.27,y+r*.50);c.stroke()
    c.set_line_width(max(2,r*.014));rgba(c,mix((.09,.14,.15),(.88,.92,.92),luce),.85)
    for d in (-1,1):
        for k in (-1,0,1): c.move_to(x+d*r*.32,y+r*(.40+.07*k));c.curve_to(x+d*r*.7,y+r*(.34+.12*k),x+d*r*1.1,y+r*(.34+.18*k),x+d*r*1.45,y+r*(.42+.24*k)+4*math.sin(g*2+k));c.stroke()
def vicolo(c,g,sh,luce,ap=1):
    fondo(c,(.01,.05,.07),(.05,.17,.17))
    for q in range(4):
        x=40+q*270;c.rectangle(x,500-(q%2)*50,230,900);c.set_source_rgb(.025,.075,.085);c.fill()
        for i in range(3):
            for j in range(5):
                on=RN[q*15+i*5+j][0]>.80;c.rectangle(x+32+i*64,550+j*100,36,52);c.set_source_rgba(*((1,.75,.35) if on else (.08,.17,.18)),.65);c.fill()
    # muretto
    c.rectangle(0,1130,W,H);c.set_source_rgb(*mix((.05,.09,.09),(.34,.24,.19),luce));c.fill()
    for r in range(13):
        for q in range(-1,8):
            rr(c,q*160+(r%2)*80+5,1160+r*66,150,56,8);v=RN[r*9+q+20][1]*.05;c.set_source_rgb(*mix((.06+v,.11+v,.11+v),(.50+v,.33+v,.25+v),luce));c.fill()
    c.rectangle(0,1108,W,44);c.set_source_rgb(*mix((.08,.13,.13),(.62,.48,.38),luce));c.fill()
    P=mix((.018,.035,.04),PE,luce);x=W/2
    c.set_line_width(46);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,P);s=30*math.sin(g*1.7);c.move_to(x+110,1085);c.curve_to(x+300,1100,x+330,1160,x+300+s,1270);c.stroke()
    c.new_path();c.move_to(x-150,1115);c.curve_to(x-190,960,x-120,860,x,850);c.curve_to(x+120,860,x+190,960,x+150,1115);c.close_path();rgba(c,P);c.fill()
    for d in (-1,1): c.save();c.translate(x+d*52,1098);c.scale(1.5,.7);c.arc(0,0,30,0,7);c.restore();rgba(c,mix(P,PC,.5*luce));c.fill()
    muso(c,x,745,165,sh,luce,ap,g)
def fari(c,x,a):
    """luce che spazza la scena"""
    g=C.RadialGradient(x,900,30,x,900,620);g.add_color_stop_rgba(0,1,.94,.68,.30*a);g.add_color_stop_rgba(1,1,.9,.6,0);c.set_source(g);c.paint()
def batti(t,*ts): return 1-.95*max([0]+[1-abs(t-a)/.12 for a in ts])
def s0(c,t,g,s):
    t1=t_(0,1)
    if t<t1-.05:
        # primo piano: gli occhi si accendono di colpo nel nero
        sh=min(1,.25+ease(t/.28)*.75);z=560-150*ease(t/1.5)
        fondo(c,(.002,.012,.016),(.01,.045,.045));muso(c,W/2,930,z,sh,.10*ease((t-.25)/.8),batti(t,1.05),g)
        tit(c,'Sembrano accesi',330,112,LU)
    else:
        vicolo(c,g,.82+.18*math.sin(g*2.4),.55,1);fari(c,W/2+240*math.sin(g*1.3),1)
        tit(c,'Ma non fanno luce',330,104)
def s1(c,t,g,s):
    t1=t_(1,1);b=ease((t-.15)/.6)*(1-ease((t-t1)/.35));l=.75*(1-b)
    fondo(c,mix((.03,.13,.14),(.004,.01,.012),b),mix((.09,.26,.24),(.008,.02,.022),b))
    alone(c,W/2,880,560,(1,.92,.6),.35*(1-b));muso(c,W/2,950,300,1-b,l,batti(t,t1+.8),g)
    if t<t1-.05: tit(c,'Buio totale',320,112);tit(c,'niente bagliore',430,78,(.62,.78,.78),ease((t-.6)/.3))
    else: tit(c,'Perché gli occhi dei gatti',310,90);tit(c,'brillano?',435,124,LU)
# occhio in sezione: luce da sinistra, retina in fondo a destra, specchio nella parte alta del fondo
EX,EY,ER=690,880,300
LX,LY=EX-205,EY
FO=(EX+ER*math.cos(-.42)-10,EY+ER*math.sin(-.42)+4)
def sezione(c,g,ret=0,spe=0):
    c.arc(EX-ER+66,EY,128,math.pi*.5,math.pi*1.5);c.set_source_rgba(.70,.95,1,.20);c.fill_preserve();c.set_line_width(9);c.set_source_rgba(.80,.97,1,.85);c.stroke()
    c.arc(EX,EY,ER,0,7);q=C.RadialGradient(EX-80,EY-80,30,EX,EY,ER);q.add_color_stop_rgb(0,.17,.36,.36);q.add_color_stop_rgb(1,.07,.19,.20);c.set_source(q);c.fill()
    c.set_line_width(18);c.set_line_cap(C.LINE_CAP_BUTT);c.arc(EX,EY,ER+6,-math.pi+.44,math.pi-.44);c.set_source_rgb(.86,.90,.86);c.stroke()
    c.set_line_width(20);c.arc(EX,EY,ER-14,-1.55,1.55);c.set_source_rgb(*mix((.72,.38,.36),(1,.60,.50),ret));c.stroke()
    if spe>0: c.set_line_width(14);c.arc(EX,EY,ER+4,-1.25,-1.25+1.35*spe);rgba(c,LU);c.stroke()
    # iride con apertura (pupilla larga) e cristallino
    c.set_line_width(20);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(.50,.72,.26)
    for d in (-1,1): c.move_to(EX-ER+34,EY+d*124);c.line_to(EX-ER+42,EY+d*82);c.stroke()
    c.save();c.translate(LX,LY);c.scale(.60,1);c.arc(0,0,102,0,7);c.restore();c.set_source_rgba(.80,.97,1,.32);c.fill_preserve();c.set_line_width(6);c.set_source_rgba(.88,1,1,.85);c.stroke()
AN=-.20
def raggi(c,g,k,col,indietro=False):
    """fascio parallelo che entra e converge sulla retina; k: avanzamento"""
    ux,uy=math.cos(AN),math.sin(AN)
    for o in (-46,0,46):
        a=(LX-uy*o,LY+ux*o);p0=(a[0]-285*ux,a[1]-285*uy);P=np.array([p0,a,FO])
        if indietro: P=P[::-1]
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];d=np.linspace(0,L[-1]*min(1,k),60);X=np.interp(d,L,P[:,0]);Y=np.interp(d,L,P[:,1])
        c.new_path()
        for x,y in zip(X,Y): c.line_to(x,y)
        c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,col,.55);c.stroke()
        for j in range(6):
            u=((g*.75+j/6)%1)*L[-1]
            if u<L[-1]*min(1,k): c.arc(np.interp(u,L,P[:,0]),np.interp(u,L,P[:,1]),10,0,7);rgba(c,mix(col,WH,.5));c.fill()
def torcia(c):
    c.save();c.translate(LX-315*math.cos(AN),LY-315*math.sin(AN));c.rotate(AN)
    c.new_path();c.move_to(30,-66);c.line_to(30,66);c.line_to(-26,38);c.line_to(-110,38);c.line_to(-110,-38);c.line_to(-26,-38);c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(.88,.40,.24);c.fill_preserve();c.set_line_width(8);c.set_source_rgb(.45,.16,.10);c.stroke()
    c.save();c.translate(30,0);c.scale(.3,1);c.arc(0,0,64,0,7);c.restore();c.set_source_rgb(1,.97,.75);c.fill();c.restore()
def etich(c,s,x,y,px,py,col,a):
    if a<=0: return
    c.set_line_width(4);rgba(c,col,.8*a);c.move_to(x,y-44 if py<y else y+14);c.line_to(px,py);c.stroke();text(c,s,x,y,44,col,a)
def s2(c,t,g,s):
    t1=t_(2,1);fondo(c,(.02,.09,.10),(.07,.25,.23));k=.42*ease((t-.2)/.8)+.58*ease((t-t1-.45)/.9)
    alone(c,LX-285,LY+60,220,(1,.92,.6),.4);sezione(c,g,ease((t-t1-1.2)/.3));raggi(c,g,k,AM);torcia(c)
    if t>t1+1.3: alone(c,*FO,90,AM,.8)
    if t<t1: tit(c,'Serve una luce',340,108,AM)
    else: tit(c,'Entra nell\'occhio',340,104)
    etich(c,'pupilla',350,1160,EX-ER+44,EY+66,(.80,.97,1),ease((t-t1-.4)/.3));etich(c,'retina',940,560,EX+ER*.80,EY-ER*.60,(1,.68,.58),ease((t-t1-1.2)/.3))
    nota(c,'occhio in sezione, schema semplificato')
# retina ingrandita: la luce scende dall'alto
BX=[96+i*111 for i in range(9)];BT,BB,SP=600,890,1050
def basto(c,x,on):
    c.set_line_cap(C.LINE_CAP_ROUND)
    if on>0: alone(c,x,800,130,AM,.55*on)
    c.set_line_width(12);c.set_source_rgb(.62,.30,.32);c.move_to(x,BT-30);c.line_to(x,BT+70);c.stroke()
    c.arc(x,BT+30,25,0,7);c.set_source_rgb(.80,.42,.40);c.fill()
    rr(c,x-23,BT+90,46,BB-BT-90,22);rgba(c,mix((.94,.60,.52),(1,.90,.45),on));c.fill()
    c.set_line_width(3);c.set_source_rgba(.45,.15,.18,.45)
    for i in range(8): c.move_to(x-20,BT+116+i*21);c.line_to(x+20,BT+116+i*21);c.stroke()
def specchio(c,k,g):
    if k<=0: return
    c.save();c.rectangle(0,SP-10,W*k,190);c.clip();q=C.LinearGradient(0,SP,0,SP+150);q.add_color_stop_rgb(0,.88,1,.55);q.add_color_stop_rgb(.35,.40,.80,.42);q.add_color_stop_rgb(1,.08,.36,.32);c.set_source(q);c.rectangle(0,SP,W,150);c.fill()
    for r in range(3):
        for i in range(-1,13): rr(c,i*92+(r%2)*46,SP+14+r*44,84,34,9);c.set_source_rgba(.92,1,.72,.26);c.fill()
    x=(g*420)%1700-300;c.move_to(x,SP);c.line_to(x+90,SP);c.line_to(x+10,SP+150);c.line_to(x-80,SP+150);c.close_path();c.set_source_rgba(1,1,1,.35);c.fill();c.restore()
def scia(c,x,y,d,a=1,col=AM):
    q=C.LinearGradient(0,y-d*110,0,y);q.add_color_stop_rgba(0,*col,0);q.add_color_stop_rgba(1,*col,.9*a);c.set_source(q);c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(x,y-d*110);c.line_to(x,y);c.stroke();c.arc(x,y,12,0,7);rgba(c,mix(col,WH,.6),a);c.fill()
def pioggia(c,t,g,spec,ts):
    """fotoni: negli spazi tra i bastoncelli o dentro. Tornano solo se c'e lo specchio"""
    V=620;on=[0]*9;D=[]
    for n in range(34):
        q=RN[n+60];a=n*.17-1.2;u=t-a
        if u<0: continue
        i=int(q[0]*9);presa=n%3==0
        if presa:
            y=490+V*u
            if y<790: D.append((BX[i],y,1,1))
            else: on[i]=max(on[i],1-ease((y-790)/330))
        else:
            i=min(i,7);x=BX[i]+55;y=490+V*u
            if y<SP-6: D.append((x,y,1,1))
            elif a+(SP-490)/V>=ts and spec:
                y2=2*(SP-6)-y;ripresa=n%3==1;j=i+(1 if q[2]>.5 else 0);p=ease((SP-y2)/190);x2=x+(BX[j]-x)*p if ripresa else x
                if ripresa:
                    if y2>820: D.append((x2,y2,-1,1))
                    else: on[j]=max(on[j],1-ease((820-y2)/330))
                elif y2>486: D.append((x2,y2,-1,1))
            elif y<1290: D.append((x,y,1,1-ease((y-SP)/220)))
    for x,o in zip(BX,on): basto(c,x,o)
    for x,y,d,a in D: scia(c,x,y,d,a)
def zona(c):
    fondo(c,(.05,.10,.12),(.12,.10,.13));c.rectangle(0,480,W,BB-460);c.set_source_rgba(.55,.22,.25,.28);c.fill()
def s3(c,t,g,s):
    t1=t_(3,1);zona(c);c.save();c.rectangle(0,480,W,840);c.clip();specchio(c,ease((t-t1-.35)/.7),g);pioggia(c,t,g,True,t1+.9);c.restore()
    if t<t1: tit(c,'Dentro la retina',310,104);tit(c,'una parte passa oltre',425,66,AM,ease((t-.8)/.3))
    else: tit(c,'Uno specchio',310,112,LU);tit(c,'il tapetum lucidum',420,62,WH,ease((t-t1-.5)/.3))
    text(c,'bastoncelli',W/2,985,44,(1,.78,.70),ease((t-.3)/.3)*(1-ease((t-t1-.2)/.3)));nota(c,'molto ingrandita, schema semplificato')
def s4(c,t,g,s):
    t1=t_(4,1);zona(c);c.save();c.rectangle(0,480,W,840);c.clip();specchio(c,1,g);pioggia(c,t+1.5,g,True,0);c.restore()
    if t<t1: tit(c,'Rimbalza',350,124,LU)
    else: tit(c,'Seconda occasione',350,104,AM)
    text(c,'specchio',W/2,SP+98,54,(.02,.16,.14));nota(c,'molto ingrandita, schema semplificato')
def lampada(c,x,y,r,on):
    if on>0: alone(c,x,y,r*2.1,AM,.6*on)
    c.arc(x,y,r,0,7);rgba(c,mix((.15,.24,.25),(1,.90,.52),on));c.fill();rr(c,x-r*.42,y+r*.85,r*.84,r*.55,r*.12);c.set_source_rgb(.58,.64,.64);c.fill()
    c.set_line_width(4);c.set_source_rgba(.55,.32,.05,.8*on);c.move_to(x-r*.3,y+r*.7);c.line_to(x-r*.25,y);c.line_to(x,y+r*.2);c.line_to(x+r*.25,y);c.line_to(x+r*.3,y+r*.7);c.stroke()
def s5(c,t,g,s):
    t1=t_(5,1);fondo(c,(.03,.11,.12),(.08,.27,.25));tit(c,'Basta circa 1/6',320,108,LU);tit(c,'della luce',430,72)
    for y,col in ((500,LU),(920,AM)): rr(c,60,y,960,380,40);c.set_source_rgba(0,0,0,.28);c.fill_preserve();c.set_line_width(5);rgba(c,col,.45);c.stroke()
    muso(c,270,715,125,.0,.9,batti(t,1.2),g);lampada(c,720,660,56,ease((t-.4)/.3));text(c,'gatto',720,840,54,LU)
    # persona stilizzata
    x,y=270,1090;c.save();c.rectangle(64,924,400,372);c.clip();c.save();c.translate(x,y+215);c.scale(1.25,.8);c.arc(0,0,130,math.pi,0);c.restore();c.set_source_rgb(.88,.46,.28);c.fill();c.restore()
    c.arc(x,y,92,0,7);c.set_source_rgb(.90,.68,.52);c.fill();c.arc(x,y-12,97,math.pi,0);c.curve_to(x+60,y-50,x-60,y-50,x-97,y-12);c.close_path();c.set_source_rgb(.26,.15,.11);c.fill()
    b=max(.1,batti(t,2.0))
    for d in (-1,1): c.save();c.translate(x+d*34,y+8);c.scale(1,b);c.arc(0,0,11,0,7);c.restore();c.set_source_rgb(.08,.07,.08);c.fill()
    c.set_line_width(6);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(.55,.25,.20);c.arc(x,y+28,28,.5,math.pi-.5);c.stroke()
    for i in range(6): lampada(c,560+(i%3)*160,985+(i//3)*125,40,ease((t-t1+.2-.14*i)/.2))
    text(c,'noi',720,1272,54,AM)
def s6(c,t,g,s):
    t1=t_(6,1)
    if t<t1-.05:
        fondo(c,(.02,.09,.10),(.07,.25,.23));sezione(c,g,0,1);k=ease((t-.9)/1.1);raggi(c,g,1,mix(AM,(.3,.3,.2),.55*k));raggi(c,g,k,LU,True);alone(c,*FO,100,LU,.8)
        tit(c,'Quella che sfugge',320,96);tit(c,'torna indietro',435,96,LU,ease((t-1)/.3));etich(c,'specchio',935,560,EX+ER*.82,EY-ER*.62,LU,1);nota(c,'occhio in sezione, schema semplificato')
    else:
        u=t-t1;vicolo(c,g,.82+.18*math.sin(g*2.4),.55);fari(c,W/2+240*math.sin(g*1.3),1)
        for d in (-1,1):
            for j in range(3):
                v=(u*.8+j/3)%1;c.arc(W/2+d*74,732,34+80*v,0,7);c.set_line_width(6);rgba(c,LU,.5*(1-v)*ease(u/.3));c.stroke()
        tit(c,'Ecco il bagliore',350,112,LU)
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('ding',.08,.10,980),('ding',.16,.07,1480),('plop',f(0,1),.14),('plop',f(1,0)+.2,.16),('ding',f(1,1)+.1,.05,980),('ding',f(2,1)+1.3,.05,740),('ding',f(3,1)+.4,.07,1180),('ding',f(3,1)+.7,.05,1480)]+[('plop',f(4,0)+.35*k,.09) for k in range(5)]+[('ding',T[5]['start']+.5,.06,980)]+[('plop',f(5,1)-.1+.14*k,.10) for k in range(6)]+[('ding',f(6,1),.07,1320)]
