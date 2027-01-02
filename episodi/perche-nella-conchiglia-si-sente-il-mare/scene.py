from base import *
# fumetto pop: giallo limone, inchiostro nero, retino a puntini; il suono e sempre blu cobalto, i rumori di citta rosso fragola
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
def f(i,j): return T[i]['frasi'][j][1]
def mix(a,b,k): k=min(1,max(0,k)); return tuple(x*(1-k)+y*k for x,y in zip(a,b))
GI,GS,IN,CB,CC,FR,PA,PE,MA=(1,.84,.20),(.98,.72,.08),(.09,.08,.14),(.10,.28,.88),(.36,.72,1),(.95,.22,.32),(1,.97,.88),(.98,.74,.58),(.45,.22,.12)
R=np.random.default_rng(41).uniform(0,1,(600,6))
def tondo(c): c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
def fs(c,col,w=9,bo=IN,a=1):
    rgba(c,col,a);c.fill_preserve();tondo(c);c.set_line_width(w);rgba(c,bo,a);c.stroke()
def cer(c,x,y,r,col,a=1): c.new_path();c.arc(x,y,max(.1,r),0,7);rgba(c,col,a);c.fill()
def ell(c,x,y,rx,ry): c.save();c.translate(x,y);c.scale(max(.01,rx),max(.01,ry));c.new_path();c.arc(0,0,1,0,7);c.restore()
def poli(c,P,ch=True):
    c.new_path();[c.line_to(*p) for p in P]
    if ch: c.close_path()
def fondo(c,a=GI,b=GS,g=0,raggi=True,cx=540,cy=900):
    c.rectangle(0,0,W,H);rgba(c,a);c.fill()
    if raggi:
        for i in range(12):
            k=i*math.pi/6+g*.05;c.new_path();c.move_to(cx,cy);c.line_to(cx+2200*math.cos(k),cy+2200*math.sin(k));c.line_to(cx+2200*math.cos(k+.26),cy+2200*math.sin(k+.26));c.close_path();rgba(c,b,.5);c.fill()
    for j in range(16):
        for i in range(19):
            r=3+13*j/15;c.new_path();c.arc(i*60+(j%2)*30,1330+j*40,r,0,7);rgba(c,b,.9);c.fill()
def tit(c,s,y,z,col=WH,a=1,bo=IN):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>930: z*=930/w;font(c,z);w=c.text_extents(s)[4]
    c.new_path();c.move_to(W/2-w/2,y);c.text_path(s);tondo(c);c.set_line_width(z*.24);rgba(c,bo,a);c.stroke_preserve();rgba(c,col,a);c.fill()
def targa(c,s,x,y,z=42,col=WH,a=1,fo=IN):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4];rr(c,x-w/2-24,y-z*1.08,w+48,z*1.55,z*.35);rgba(c,fo,a);c.fill();text(c,s,x,y,z,col,a)
def nota(c,s): targa(c,s,W/2,1316,30,WH,.9)
def onda(c,x0,x1,y,A,fase,w,col,a=1,L=90,cresc=0):
    """filo sonoro ondulato da x0 a x1"""
    if a<=0 or abs(x1-x0)<4: return
    tondo(c);c.new_path();n=max(8,int(abs(x1-x0)/8))
    for i in range(n+1):
        u=i/n;x=x0+(x1-x0)*u;c.line_to(x,y+(A+cresc*u)*math.sin(x/L*2*math.pi-fase)*min(1,u*6,(1-u)*6))
    c.set_line_width(w);rgba(c,col,a);c.stroke()
def orecchio(c,x,y,z):
    c.save();c.translate(x,y);c.scale(z,z);tondo(c)
    c.new_path();c.move_to(-60,190);c.curve_to(-120,120,-150,20,-150,-70);c.curve_to(-150,-210,-60,-280,50,-270);c.curve_to(160,-260,210,-170,190,-60);c.curve_to(175,30,110,60,90,140);c.curve_to(70,230,0,270,-60,190);c.close_path();fs(c,PE,13)
    for P in (((-92,-60),(-95,-180),(-20,-220),(50,-212),(120,-200),(145,-130),(130,-60),(118,0),(60,20),(45,90)),((-40,-50),(-35,-130),(30,-150),(60,-110),(80,-70),(40,-30),(0,-10),(-30,10),(-30,70),(20,110))):
        c.new_path();c.move_to(*P[0]);[c.curve_to(*P[i],*P[i+1],*P[i+2]) for i in (1,4,7)];c.set_line_width(13);rgba(c,(.72,.36,.26));c.stroke()
    ell(c,-6,20,24,40);rgba(c,(.50,.20,.18));c.fill();c.restore()
def tazza(c,x,y,z,rot):
    """tazza coricata: bocca verso destra"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);tondo(c)
    for w,col in ((66,IN),(40,FR)): c.new_path();c.move_to(-90,-145);c.curve_to(-100,-290,70,-290,70,-150);c.set_line_width(w);rgba(c,col);c.stroke()
    c.new_path();c.move_to(150,-165);c.line_to(-120,-150);c.curve_to(-185,-140,-185,140,-120,150);c.line_to(150,165);c.close_path();fs(c,FR,13)
    c.new_path();c.move_to(-95,-112);c.line_to(70,-122);c.set_line_width(18);rgba(c,WH,.65);c.stroke()
    ell(c,150,0,62,165);fs(c,WH,13);ell(c,154,0,42,132);rgba(c,(.25,.12,.20));c.fill();c.restore()
def s0(c,t,g,s):
    """dalla tazza vuota esce un mare di suono"""
    t1=t_(0,1);fondo(c,g=g,cx=400,cy=900);k=ease((t+.25)/.7)
    c.save();c.rectangle(0,480,W,850);c.clip()
    for j in range(7):
        y=900+(j-3)*50;X1=430+(300-18*abs(j-3))*k;onda(c,410,X1,y,22+6*(j%2),g*13+j*.7,24,(CB,CC)[j%2],1,150)
    for i in range(9):
        p=(g*.7+R[i][0])%1;x=430+280*p;y=900+(R[i][1]-.5)*330;cer(c,x,y,10+8*R[i][2],WH,k*math.sin(p*math.pi))
    c.restore()
    tazza(c,265+5*math.sin(g*24),900+4*math.cos(g*21),1.02,.05*math.sin(g*3));orecchio(c,855,900,1.05*(1+.02*math.sin(g*13)))
    if t>t1-.1:
        q=pop((t-t1+.1)/.35);c.save();c.translate(300,1205);c.scale(q,q);tondo(c);c.new_path();c.move_to(0,-78);c.curve_to(50,-10,52,20,52,36);c.arc(0,36,52,0,math.pi);c.curve_to(-52,20,-50,-10,0,-78);c.close_path();fs(c,CC,10);c.set_line_width(20);rgba(c,FR);c.move_to(-74,-66);c.line_to(74,82);c.stroke();c.restore();targa(c,'zero acqua',540,1222,50,WH,ease((t-t1)/.25),CB)
    tit(c,'Suona',300,128);tit(c,'come il mare',440,128,CC)
def chioc(c,x,y,z,rot=-.25,fl=1):
    """conchiglia a spirale, apertura a destra in basso"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(z*fl,z);tondo(c)
    for cx,cy,rx,ry in ((-250,-96,42,46),(-196,-76,66,76),(-118,-46,92,112)): ell(c,cx,cy,rx,ry);fs(c,(1,.72,.52),12)
    c.new_path();c.move_to(-90,-170);c.curve_to(60,-240,260,-150,262,10);c.curve_to(260,150,120,210,-10,170);c.curve_to(-120,130,-170,-90,-90,-170);c.close_path();fs(c,(1,.80,.60),13)
    for k in (0,1,2): c.new_path();c.move_to(-60+62*k,-165-8*k);c.curve_to(-100+62*k,-60,-80+62*k,40,-40+40*k,40+8*k);c.set_line_width(12);rgba(c,(.90,.46,.34));c.stroke()
    c.new_path();c.move_to(70,-60);c.curve_to(180,-90,244,-30,236,30);c.curve_to(220,120,110,170,20,140);c.curve_to(-20,80,10,-30,70,-60);c.close_path();fs(c,(.96,.40,.42),12);c.new_path();c.move_to(90,-20);c.curve_to(160,-40,200,0,190,36);c.curve_to(170,90,100,120,50,104);c.curve_to(30,60,50,0,90,-20);c.close_path();rgba(c,(.48,.12,.22));c.fill();c.restore()
def s1(c,t,g,s):
    """una ragazza in citta ascolta la conchiglia; il traffico scorre dietro"""
    t1=t_(1,1);fondo(c,(.52,.86,.90),(.36,.74,.84),g,False)
    for i in range(7):
        h=330+230*R[i+20][0];x=i*165-60;c.rectangle(x,1130-h,150,h+20);fs(c,(PA,GI,(1,.62,.52))[i%3],9)
        for a in range(2):
            for b in range(int(h/85)): c.rectangle(x+30+a*56,1160-h+b*80,34,46);rgba(c,IN if R[i*9+a*3+b][4]>.3 else CC);c.fill()
    c.rectangle(0,1120,W,800);rgba(c,(.30,.29,.40));c.fill();c.rectangle(0,1120,W,12);rgba(c,IN);c.fill()
    for i in range(8): x=(i*180-g*120)%1440-180;c.rectangle(x,1290,100,14);rgba(c,GI);c.fill()
    for i,(v,y,col) in enumerate(((330,1215,FR),(-260,1262,CB))):
        x=((v*g+i*700+300)%1700)-300;c.save();c.translate(x,y);c.scale(1 if v>0 else -1,1);c.new_path();c.move_to(-130,0);c.line_to(-130,-48);c.line_to(-80,-54);c.line_to(-46,-100);c.line_to(50,-100);c.line_to(86,-52);c.line_to(134,-42);c.line_to(134,0);c.close_path();fs(c,col,9);c.rectangle(-36,-88,70,34);rgba(c,WH);c.fill()
        for d in (-78,78): cer(c,d,2,28,IN);cer(c,d,2,11,WH)
        c.restore()
    # personaggio
    b=5*math.sin(g*2.2);tondo(c);c.save();c.translate(470,b)
    c.new_path();c.move_to(-210,1330);c.curve_to(-200,1130,-90,1090,0,1090);c.curve_to(90,1090,200,1130,210,1330);c.close_path();fs(c,(.58,.30,.78),12)
    c.rectangle(-44,1000,88,110);fs(c,PE,10)
    c.new_path();c.arc(0,820,205,0,7);fs(c,MA,12)
    ell(c,0,850,150,172);fs(c,PE,12);c.new_path();c.move_to(-158,830);c.curve_to(-150,660,20,640,60,700);c.curve_to(110,720,158,760,158,830);c.curve_to(90,800,30,770,10,730);c.curve_to(-40,790,-100,820,-158,830);c.close_path();rgba(c,MA);c.fill()
    for d in (-58,58): c.new_path();c.arc(d,866,26,math.pi*1.05,math.pi*1.95);c.set_line_width(11);rgba(c,IN);c.stroke();cer(c,d*1.55,915,22,FR,.4)
    c.new_path();c.arc(0,920,38,.3,math.pi-.3);c.set_line_width(11);rgba(c,IN);c.stroke()
    for w,col in ((92,IN),(68,(.58,.30,.78))): c.new_path();c.move_to(165,1260);c.line_to(300,1120);c.line_to(262,985);c.set_line_width(w);rgba(c,col);c.stroke()
    c.restore()
    for j in range(3):
        p=(g*.8+j/3)%1;c.new_path();c.arc(640,860+b,150+190*p,-.9,.75);c.set_line_width(20*(1-p)+5);rgba(c,CB,(1-p)*min(1,p*6));c.stroke()
    chioc(c,715,880+b,.56,-.1,-1)
    c.new_path();c.arc(722,965+b,44,0,7);fs(c,PE,10)
    targa(c,'la domanda di ieri',W/2,190,44,WH,1,FR);tit(c,'Perché si sente',325,108);tit(c,'il mare?',452,124,GI)
def cuore(c,x,y,r):
    c.save();c.translate(x,y);c.scale(r,r);c.new_path();c.move_to(0,.85);c.curve_to(-1.5,-.1,-.85,-1.15,0,-.42);c.curve_to(.85,-1.15,1.5,-.1,0,.85);c.close_path();c.restore();fs(c,FR,13)
def s2(c,t,g,s):
    """mito: battito che accelera, suono che resta uguale"""
    t1=t_(2,1);fondo(c,(1,.66,.70),(.98,.50,.58),g,True,540,880);k=ease((t-t1+.05)/.3)
    def puls(v): return max(0,math.sin(g*v))**4
    if k<1:
        c.push_group();tondo(c)
        for w,col in ((210,IN),(184,(.80,.12,.24)),(150,(.97,.40,.44))): c.new_path();c.move_to(-60,900);c.curve_to(300,740,760,1080,1140,880);c.set_line_width(w);rgba(c,col);c.stroke()
        for i in range(11):
            p=(g*.33+i/11)%1;q=R[i+50];u=1-p;X=u**3*-60+3*u*u*p*300+3*u*p*p*760+p**3*1140;Y=u**3*900+3*u*u*p*740+3*u*p*p*1080+p**3*880+(q[1]-.5)*80
            c.save();c.translate(X,Y);c.rotate(.5*math.sin(g*2+i));ell(c,0,0,44,32);fs(c,(.86,.10,.22),7);ell(c,0,0,20,12);rgba(c,(.62,.04,.16));c.fill();c.restore()
        c.pop_group_to_source();c.paint_with_alpha(1-k)
    if k>0:
        c.push_group();cr=ease((t-t1)/1.1);cuore(c,290,770,120*(1+.16*puls(4+7)));chioc(c,790,790,.62,-.15)
        for x,lab,v,col in ((290,'battito',.38+.52*cr,FR),(790,'suono',.45,CB)):
            rr(c,x-165,950,330,74,24);fs(c,WH,10)
            if v>.1: rr(c,x-155,960,310*v,54,16);rgba(c,col);c.fill()
            text(c,lab,x,1100,58,IN)
        targa(c,'sale',290,1190,46,WH,ease((t-t1-.5)/.25),FR);targa(c,'resta uguale',790,1190,46,WH,ease((t-t1-1.2)/.25),CB);c.pop_group_to_source();c.paint_with_alpha(k)
    if t<t1-.05: tit(c,'È il sangue',300,122);tit(c,'che scorre?',440,122,(1,.86,.30))
    else: tit(c,'No: corri,',300,118);tit(c,'e non cambia',440,118,(1,.86,.30))
    nota(c,'schema semplificato')
# cavita: contorno vero su cui i rumori rimbalzano (riflessione speculare)
def bezp(p,n=14):
    O=[]
    for q in p:
        for i in range(n): u=i/n;O.append(tuple((1-u)**3*q[0][k]+3*(1-u)**2*u*q[1][k]+3*(1-u)*u*u*q[2][k]+u**3*q[3][k] for k in (0,1)))
    return O
CAV=bezp([((800,760),(650,640),(420,620),(290,730)),((290,730),(190,820),(190,980),(300,1060)),((300,1060),(440,1160),(660,1130),(800,1010))])+[(800,1010)]
GUS=bezp([((830,700),(660,560),(400,540),(220,670)),((220,670),(80,800),(90,1020),(230,1130)),((230,1130),(420,1260),(680,1210),(830,1070))])+[(830,1070)]
def traccia(x,y,vx,vy,n=900,v=9):
    P=[(x,y)]
    for _ in range(n):
        nx,ny=x+vx*v,y+vy*v
        for a,b in zip(CAV,CAV[1:]):
            d=(b[0]-a[0],b[1]-a[1]);de=(nx-x)*d[1]-(ny-y)*d[0]
            if abs(de)<1e-9: continue
            s=((a[0]-x)*d[1]-(a[1]-y)*d[0])/de;u=((a[0]-x)*(ny-y)-(a[1]-y)*(nx-x))/de
            if -1e-6<=s<=1 and 0<=u<=1:
                L=math.hypot(*d);n_=(-d[1]/L,d[0]/L);k=vx*n_[0]+vy*n_[1];vx-=2*k*n_[0];vy-=2*k*n_[1];nx,ny=x,y;break
        x,y=nx,ny;P.append((x,y))
        if x>1160: break
    return P
TR=[traccia(1120,y0,*(lambda a:(-math.cos(a),math.sin(a)))(a)) for y0,a in ((800,.06),(960,-.05),(700,.33),(880,.02),(1060,-.28),(760,.20),(1010,-.14))]
def sorg(c,i,x,y,g):
    c.save();c.translate(x,y);tondo(c)
    if i==0:
        c.new_path();c.move_to(-76,20);c.line_to(-76,-14);c.line_to(-44,-20);c.line_to(-24,-52);c.line_to(34,-52);c.line_to(56,-18);c.line_to(78,-10);c.line_to(78,20);c.close_path();fs(c,FR,8);[(cer(c,d,22,18,IN),cer(c,d,22,7,WH)) for d in (-44,46)]
    elif i==1:
        rr(c,-72,-56,144,92,34);fs(c,WH,8);c.new_path();c.move_to(-30,32);c.line_to(-50,70);c.line_to(8,34);c.close_path();rgba(c,IN);c.fill();[cer(c,d,-10+6*math.sin(g*7+d),11,IN) for d in (-36,0,36)]
    else:
        for k in range(3):
            c.new_path();y0=-30+k*30;c.move_to(-70+12*k,y0);c.curve_to(-20,y0-22,10,y0+20,60-10*k+6*math.sin(g*5+k),y0-4);c.set_line_width(13);rgba(c,IN);c.stroke()
    c.restore()
def s3(c,t,g,s):
    t1=t_(3,1);fondo(c,(1,.90,.45),(1,.78,.26),g,False);tondo(c)
    for x,y,a,b in ((92,560,44,40),(150,612,70,64),(236,690,110,104)): ell(c,x,y,a,b);fs(c,(1,.72,.52),12)
    poli(c,GUS+CAV[::-1]);fs(c,(1,.72,.52),13);poli(c,CAV);rgba(c,(.50,.14,.24));c.fill();poli(c,CAV,False);c.set_line_width(12);rgba(c,IN);c.stroke()
    for k in range(4): a=2.35+k*.42;X,Y=470+330*math.cos(a),900+290*math.sin(a);c.new_path();c.move_to(X,Y);c.line_to(X+36*math.cos(a),Y+34*math.sin(a));c.set_line_width(11);rgba(c,(.90,.46,.34));c.stroke()
    for j,P in enumerate(TR):
        for r in range(3):
            n=(t+.9-.16*j-1.55*r)*62
            if t<t1-.3: n=min(n,26+6*math.sin(g*3+j)) if 0 else n
            n=int(n)
            if n<2: continue
            e=min(n,len(P)-1);i0=max(0,n-26)
            if i0>=e: continue
            a=max(.25,1-n/420)
            for w,col in ((20,WH),(11,CB if n>45 else FR)): c.new_path();[c.line_to(*q) for q in P[i0:e+1]];c.set_line_width(w);rgba(c,col,a);c.stroke()
            cer(c,*P[e],15,CB if n>45 else FR,a)
    for i,(x,y) in enumerate(((955,560),(965,1215),(960,690))): sorg(c,i,x+5*math.sin(g*9+i*2),y if i!=2 else 1100,g) if i!=2 else None
    sorg(c,2,960,690,g)
    if t<t1-.05: tit(c,'Sono i rumori',300,112);tit(c,'intorno a te',440,120,(1,.52,.56))
    else: tit(c,'Entrano',300,122);tit(c,'e rimbalzano',440,120,CC)
    nota(c,'conchiglia in sezione, schema semplificato')
PK=(3,7,12)
def s4(c,t,g,s):
    """barre delle note -> tre si alzano -> diventano onde con una barchetta"""
    t1=t_(4,1);fondo(c,(.98,.95,.84),(.90,.85,.70),g,False);k=ease((t-t1+.15)/.7);b=ease((t-.35)/.7)
    N=16;x0=100;dx=55;B=1180
    def h(i):
        r=90+46*math.sin(g*(5+R[i+80][0]*6)+i*2)*.6+30*R[i+80][1];m=max(math.exp(-(i-p)**2/.55) for p in PK);return r*(1-.25*b*(1-m))+b*m*(330+26*math.sin(g*9+i))
    if k<1:
        for i in range(N):
            m=max(math.exp(-(i-p)**2/.55) for p in PK);H_=h(i);rr(c,x0+i*dx+4,B-H_,dx-10,H_,12);fs(c,mix((.62,.60,.66),CB,b*m*1.3),7,IN,1-k)
        c.set_line_width(9);rgba(c,IN,1-k);c.move_to(80,B+6);c.line_to(1000,B+6);c.stroke();text(c,'note basse',190,B+72,40,IN,1-k);text(c,'note alte',905,B+72,40,IN,1-k)
    if k>0:
        for L,(y,A,v,col) in enumerate(((880,70,1.5,CC),(980,80,2.1,(.20,.48,.96)),(1090,70,2.8,CB))):
            if L==1:
                x=540+60*math.sin(g*.8);yy=lambda X:980+(1-k)*300-80*math.sin(X/130+g*2.1+1.3)
                c.save();c.translate(x,yy(x)+4);c.rotate(math.atan2(yy(x+30)-yy(x-30),60)*.7);c.new_path();c.move_to(-96,-58);c.line_to(96,-58);c.line_to(58,14);c.line_to(-58,14);c.close_path();fs(c,WH,10,IN,k);c.new_path();c.move_to(-50,-58);c.line_to(0,-170);c.line_to(50,-58);c.close_path();fs(c,(1,.90,.90),10,IN,k);c.restore()
            c.new_path()
            for i in range(55): X=i*20;c.line_to(X,y+(1-k)*300-A*math.sin(X/130+g*v+L*1.3))
            c.line_to(W,H+20);c.line_to(0,H+20);c.close_path();rgba(c,col,k);c.fill_preserve();c.set_line_width(11);rgba(c,IN,k);c.stroke()
        for i in range(12):
            q=R[i+110];X=(q[0]*W-g*60*(1+q[1]))%W;Y=1130+q[2]*120;tondo(c);c.set_line_width(9);rgba(c,WH,.7*k);c.move_to(X,Y);c.line_to(X+46,Y);c.stroke()
    if t<t1-.05: tit(c,'Rinforza',300,122);tit(c,'certe note',440,126,CC)
    else: tit(c,'E il fruscio',300,118);tit(c,'sembra il mare',440,118,CC)
    nota(c,'schema semplificato')
def s5(c,t,g,s):
    """camera anecoica: cunei, conchiglia, misuratore"""
    t1=t_(5,1);c.rectangle(0,0,W,H);rgba(c,(.13,.12,.20));c.fill()
    A,B_=(.27,.26,.38),(.19,.18,.28)
    for j in range(9):
        for i in range(8):
            x,y=i*144-36,480+j*94-94
            if j%1==0 and y<1110:
                v=(i+j)%2;P=[(x,y),(x+144,y),(x+144,y+94),(x,y+94)];poli(c,P);rgba(c,B_);c.fill()
                for a in range(3):
                    if v: poli(c,[(x+a*48,y),(x+a*48+24,y),(x+a*48+24,y+94),(x+a*48,y+94)])
                    else: poli(c,[(x,y+a*31),(x+144,y+a*31),(x+144,y+a*31+16),(x,y+a*31+16)])
                    rgba(c,A);c.fill()
    c.rectangle(0,0,W,478);rgba(c,(.13,.12,.20));c.fill();c.rectangle(0,1110,W,900);rgba(c,(.16,.15,.24));c.fill()
    q=C.RadialGradient(400,880,40,400,880,430);q.add_color_stop_rgba(0,1,.84,.20,.50);q.add_color_stop_rgba(1,1,.84,.20,0);c.set_source(q);c.rectangle(0,480,W,820);c.fill()
    ell(c,400,1236,190,32);rgba(c,IN,.7);c.fill();c.rectangle(384,1010,32,210);fs(c,(.62,.60,.70),9);ell(c,400,1226,120,24);fs(c,(.62,.60,.70),9);chioc(c,400,890,.95,-.2)
    # misuratore
    v=28-40*ease((t-.15)/2.0);rr(c,740,690,270,420,40);fs(c,PA,12);rr(c,770,724,210,140,18);rgba(c,(.10,.20,.16));c.fill();text(c,f'{v:.0f}'.replace('-','−'),875,818,92,(.55,1,.62));text(c,'decibel',875,930,46,IN)
    c.new_path();c.arc(875,1060,78,math.pi,2*math.pi);c.set_line_width(12);rgba(c,IN);c.stroke();a=math.pi+(v+15)/45*math.pi;c.move_to(875,1060);c.line_to(875+66*math.cos(a),1060+66*math.sin(a));rgba(c,FR);c.stroke();cer(c,875,1060,11,IN)
    c.rectangle(850,630,50,62);fs(c,(.5,.5,.58),10)
    k=ease((t-t1)/.3)
    if k>0:
        onda(c,560,720,905,0,0,12,CC,k);c.save();c.translate(630,640);z=pop((t-t1)/.35);c.scale(z,z);rr(c,-90,-62,180,112,44);fs(c,WH,10);c.new_path();c.move_to(-50,44);c.line_to(-86,92);c.line_to(-8,48);c.close_path();rgba(c,WH);c.fill();[cer(c,d,-6,11,IN) for d in (-40,0,40)];c.restore()
    if t<t1-.05: tit(c,'In una stanza',300,112,WH,1,(.02,.02,.05));tit(c,'senza rumori',440,120,GI,1,(.02,.02,.05))
    else: tit(c,'La conchiglia',300,112,WH,1,(.02,.02,.05));tit(c,'resta muta',440,128,GI,1,(.02,.02,.05))
    nota(c,'camera anecoica, disegno semplificato')
def s6(c,t,g,s):
    """domanda di domani: ragno che passeggia, mosca incollata"""
    t1=t_(6,1);c.rectangle(0,0,W,H);rgba(c,(.05,.42,.44));c.fill()
    for j in range(20):
        for i in range(19): cer(c,i*60+(j%2)*30,j*100,7,(.08,.50,.52))
    cx,cy=500,870;n=14;ro=.012*math.sin(g*2);AN=[i*2*math.pi/n+ro+.06*math.sin(i*5) for i in range(n)];tondo(c)
    for a in AN: c.move_to(cx,cy);c.line_to(cx+1100*math.cos(a),cy+1100*math.sin(a))
    c.save();c.rectangle(0,480,W,850);c.clip();c.set_line_width(5);rgba(c,WH,.9);c.stroke();c.new_path();m=n*10
    for i in range(m+1):
        r=66+i/m*430;a=AN[i%n]+2*math.pi*(i//n);p=(cx+r*math.cos(a),cy+r*math.sin(a))
        if i==0: c.move_to(*p)
        else:
            r0=66+(i-.5)/m*430;a0=(AN[(i-1)%n]+2*math.pi*((i-1)//n)+a)/2;q=(cx+r0*.90*math.cos(a0),cy+r0*.90*math.sin(a0));c.curve_to(*q,*q,*p)
    c.set_line_width(4);rgba(c,WH,.85);c.stroke()
    for i in range(m): r=66+(i+.5)/m*430*.995;a=(AN[i%n]+(AN[(i+1)%n]+(2*math.pi if i%n==n-1 else 0)))/2;cer(c,cx+r*.925*math.cos(a),cy+r*.925*math.sin(a),6,GI)
    c.restore()
    # mosca incollata
    b=7*math.sin(g*42)*(1 if (g*1.1)%1<.6 else .15);c.save();c.translate(770+b,745);c.rotate(.5+b*.02);tondo(c)
    for d in (-1,1): c.save();c.rotate(d*(.75+.25*math.sin(g*60)*(1 if abs(b)>1 else .1)));ell(c,0,-62,26,58);fs(c,(.80,.93,1),6,IN,.9);c.restore()
    ell(c,0,0,34,48);fs(c,(.25,.24,.36),7);[cer(c,d,-44,18,FR) for d in (-18,18)];c.restore()
    # ragno che cammina
    u=ease(min(1,t/3.1));x=230+330*u;y=1090-190*u;c.save();c.translate(x,y);c.rotate(1.05);fa=t*11 if u<1 else 0
    for d in (-1,1):
        for k in range(4):
            a=-.95+k*.62;sw=.16*math.sin(fa+k*math.pi+(d>0)*math.pi);a+=sw;X,Y=d*math.cos(a)*105,math.sin(a)*105-18;X2,Y2=d*math.cos(a*1.25)*168,math.sin(a*1.25)*175
            for w,col in ((22,IN),(10,(.66,.36,.86))): c.new_path();c.move_to(d*30,-20+k*10);c.line_to(X,Y);c.line_to(X2,Y2);c.set_line_width(w);rgba(c,col);c.stroke()
    ell(c,0,58,62,76);fs(c,(.66,.36,.86),11);[cer(c,0,26+k*32,12-k*2,GI) for k in range(3)];ell(c,0,-34,44,46);fs(c,(.52,.26,.72),11)
    for d in (-17,17): cer(c,d,-56,15,WH);cer(c,d,-60,7,IN)
    c.restore();targa(c,'bloccata',770,612,42,WH,ease((t-.9)/.25)*(1-ease((t-t1+.2)/.3)) if 0 else ease((t-.9)/.25),FR)
    tit(c,'Perché il ragno',300,112);tit(c,'non si incolla?',440,118,GI,ease((t-.9)/.25))
    q=ease((t-t1)/.3)
    if q>0: rr(c,60,1180,960,150,34);rgba(c,IN,.97*q);c.fill();text(c,'Secondo te?',W/2,1240,52,GI,q);text(c,'Iscriviti: domani la risposta',W/2,1304,46,WH,ease((t-t1-.8)/.3))
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('plop',.1,.2),('plop',.7,.12),('plop',f(0,1)+.05,.2),('ding',f(0,1)+.2,.05,990),('plop',T[1]['start']+.05,.2),('ding',f(1,1),.07,880)]+[('plop',T[2]['start']+.2+.62*k,.13) for k in range(4)]+[('plop',f(2,1)+.36*k,.13) for k in range(5)]+[('ding',f(2,1)+1.2,.06,660)]+[('ding',T[3]['start']+.15+.3*k,.03,900+120*k) for k in range(4)]+[('plop',f(3,1)+.28*k,.10) for k in range(8)]+[('ding',T[4]['start']+.6+.14*k,.06,(523,784,1175)[k]) for k in range(3)]+[('plop',f(4,1)+.1,.18),('ding',f(5,1)+.05,.06,440),('plop',T[6]['start']+.05,.2)]+[('plop',T[6]['start']+.5+.35*k,.08) for k in range(7)]+[('ding',f(6,1),.07,880),('ding',f(6,1)+.8,.08,1320)]
