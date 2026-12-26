from base import *
def t_(i,j): return T[i]['frasi'][j][1]-T[i]['start']
VI,VC,CR=(.55,.16,.42),(.80,.42,.66),(.98,.94,.88);GA=(.62,.95,.40);GI=(1,.84,.36);EN=(1,.52,.22);INK=(.20,.06,.16)
def mix(a,b,k): return tuple(x*(1-k)+y*k for x,y in zip(a,b))
def tit(c,s,y,z,col=WH,a=1):
    if a<=0: return
    font(c,z);w=c.text_extents(s)[4]
    if w>930: z*=930/w;font(c,z);w=c.text_extents(s)[4]
    c.move_to(W/2-w/2,y);c.text_path(s);c.set_line_width(z*.15);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(*INK,.75*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def nota(c,s,y=1318): text(c,s,W/2,y,32,CR,.75,False)
def grad(c,a,b):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
BY=1130
def cucina(c):
    grad(c,(.36,.13,.30),(.78,.42,.34))
    for r in range(8):
        for q in range(-1,7):
            rr(c,q*190+(r%2)*95+6,r*150-20,178,138,14);c.set_source_rgba(1,.85,.75,.055);c.fill()
    c.rectangle(0,BY+70,W,H);c.set_source_rgb(.30,.13,.17);c.fill()
    rr(c,70,BY-8,940,120,36);c.set_source_rgb(.62,.36,.18);c.fill();rr(c,70,BY-22,940,104,36);c.set_source_rgb(.86,.60,.34);c.fill()
    c.set_line_width(4)
    for i in range(4): c.set_source_rgba(.55,.30,.14,.35);c.move_to(130+i*40,BY+4+i*18);c.curve_to(380,BY-4+i*18,650,BY+16+i*18,940-i*30,BY+4+i*18);c.stroke()
def bulbo(c,x,y,rx,ry):
    c.new_path();c.move_to(x,y-ry*1.42);c.curve_to(x+rx*.12,y-ry*1.0,x+rx*.95,y-ry*.85,x+rx,y);c.curve_to(x+rx*1.0,y+ry*.62,x+rx*.5,y+ry,x,y+ry)
    c.curve_to(x-rx*.5,y+ry,x-rx,y+ry*.62,x-rx,y);c.curve_to(x-rx*.95,y-ry*.85,x-rx*.12,y-ry*1.0,x,y-ry*1.42);c.close_path()
def radici(c,x,y):
    c.set_line_width(5);c.set_source_rgb(.72,.55,.38)
    for i in range(-4,5): c.move_to(x+i*5,y-6);c.line_to(x+i*11,y+16);c.stroke()
def intera(c,x,y,r):
    radici(c,x,y+r*.95);bulbo(c,x,y,r,r*.95);g=C.RadialGradient(x-r*.35,y-r*.3,r*.1,x,y,r*1.3);g.add_color_stop_rgb(0,.90,.50,.72);g.add_color_stop_rgb(.55,*mix(VI,VC,.25));g.add_color_stop_rgb(1,.33,.08,.27);c.set_source(g);c.fill_preserve()
    c.save();c.clip();c.set_line_width(4)
    for k in (-.78,-.5,-.2,.12,.42,.72):
        c.set_source_rgba(.25,.05,.2,.4);c.move_to(x,y-r*1.35);c.curve_to(x+k*r*1.5,y-r*.7,x+k*r*1.5,y+r*.5,x,y+r*.95);c.stroke()
    c.restore()
def aperta(c,x,y,r):
    """cipolla tagliata a meta: strati uno dentro l'altro"""
    radici(c,x,y+r*.95)
    for i in range(7):
        k=1-i*.135;yy=y+r*.95*(1-k)*.72
        bulbo(c,x,yy,r*k,r*.95*k);c.set_source_rgb(*(VI if i==0 else mix(CR,(.93,.80,.88),i/8)));c.fill_preserve();c.set_line_width(7 if i else 5);c.set_source_rgb(*(mix(VC,CR,.15) if i else INK));c.stroke()
def tagli(c,x,y,r,cuts):
    """strisce che si allargano dopo ogni taglio. cuts: [(posizione, apertura)] ordinati"""
    ed=[-2*r]+[p for p,_ in cuts]+[2*r];n=len(ed)-1;tot=sum(o for _,o in cuts);off=-tot/2
    for i in range(n):
        c.save();c.translate(off,0);c.rectangle(x+ed[i],y-2*r,ed[i+1]-ed[i],4*r);c.clip();aperta(c,x,y,r);c.restore()
        if i<n-1: off+=cuts[i][1]
def coltello(c,x,y,L=520):
    """visto di taglio: la punta del filo e in (x,y). sfuma sotto il titolo"""
    c.push_group()
    c.new_path();c.move_to(x,y);c.line_to(x+15,y-90);c.line_to(x+15,y-L*.55);c.line_to(x-15,y-L*.55);c.line_to(x-15,y-90);c.close_path()
    g=C.LinearGradient(x-15,0,x+15,0);g.add_color_stop_rgb(0,.70,.76,.84);g.add_color_stop_rgb(.5,1,1,1);g.add_color_stop_rgb(1,.62,.68,.78);c.set_source(g);c.fill_preserve();c.set_line_width(3);rgba(c,INK,.6);c.stroke()
    rr(c,x-24,y-L,48,L*.47,18);c.set_source_rgb(.16,.10,.16);c.fill()
    c.pop_group_to_source();m=C.LinearGradient(0,475,0,560);m.add_color_stop_rgba(0,0,0,0,0);m.add_color_stop_rgba(1,0,0,0,1);c.mask(m)
def ricciolo(c,x,y,s,g,a=1,col=GA):
    c.set_line_width(max(2,9*s));c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,col,a);c.new_path()
    for i in range(15): q=i/14;c.line_to(x+s*20*math.sin(q*6.3+g*4),y-s*78*q)
    c.stroke()
RN=np.random.default_rng(3).uniform(0,1,(400,5))
def spruzzo(c,x,y,u,n,vmax,seed=0,r=6,col=(.96,.90,1)):
    if u<=0: return
    for i in range(n):
        q=RN[(i+seed)%400];an=(q[0]-.5)*.85;v=vmax*(.35+.65*q[1]);u2=u-q[2]*.12
        if u2<=0: continue
        d=1-math.exp(-2.2*u2);px=x+v*math.sin(an)*d*.45;py=y-v*math.cos(an)*d*.45+300*u2*u2
        a=1-ease((u2-.65)/.4)
        if a>0 and py<y+60: c.arc(px,py,r*(.6+.7*q[3]),0,7);rgba(c,col,a);c.fill()
def gas(c,x,y,g,n,a,larg=170,alt=520):
    for i in range(n):
        q=RN[i+50];u=(g*.38+q[0])%1;ricciolo(c,x+(q[1]-.5)*larg*(1+u),y-alt*u,.55+.5*q[2],g+i,a*math.sin(math.pi*u)*.9)
def affetta(c,g,t,ts,gx=1):
    """tagli in sequenza sulla cipolla; ts: [(istante, posizione)]"""
    x,y,r=W/2,BY-205,195
    done=sorted((p,26*ease((t-a)/.25)) for a,p in ts if t>=a)
    if done: tagli(c,x,y,r,done)
    else: intera(c,x,y,r)
    nx=[(a,p) for a,p in ts if t<a+.28]
    if nx:
        a,p=nx[0];u=t-a;tot=sum(o for _,o in done);sx=x+p-tot/2+sum(o for q,o in done if q<p)
        top=y-330;yy=(BY-26-(BY-26-top)*(min(1,-u/.32))**1.4) if u<0 else BY-26-(BY-26-top)*ease((u-.08)/.2)
        coltello(c,sx+(13 if u>=0 else 0),yy)
    for k,(a,p) in enumerate(ts): spruzzo(c,x+p,y-190+abs(p)*.8,t-a+.1,60,1050,k*60)
    gas(c,x,y-90,g,9,ease((t-ts[0][0])/.8)*gx,170,270)
def s0(c,t,g,s):
    cucina(c);affetta(c,g,t,[(.12,0),(1.2,75),(2.1,-75),(3.0,132)]);tit(c,'Perché la cipolla',310,104);tit(c,'fa piangere?',435,128,GA)
    nota(c,'il gas in realtà è invisibile')
def occhio(c,x,y,w,ap,g,rosso=0,sguardo=(0,0)):
    """occhio di fronte; ap: apertura 0-1"""
    h=w*.5*ap+2
    def forma():
        c.new_path();c.move_to(x-w,y+w*.05);c.curve_to(x-w*.5,y-h*1.3,x+w*.5,y-h*1.3,x+w,y);c.curve_to(x+w*.5,y+h*1.05,x-w*.5,y+h*1.05,x-w,y+w*.05);c.close_path()
    c.save();c.translate(x,y);c.scale(1.28,1);c.arc(0,0,w*.98,0,7);c.restore();c.set_source_rgb(.93,.68,.54);c.fill()
    forma();c.set_source_rgb(1,mix((.98,0,0),(.86,0,0),rosso)[0],mix((.96,0,0),(.84,0,0),rosso)[0]);c.fill()
    c.save();forma();c.clip();ix,iy=x+sguardo[0]*w,y+sguardo[1]*w
    if rosso>0:
        c.set_line_width(4)
        for i in range(12):
            d=-1 if i%2 else 1;yy=y+(i-6)*w*.05;c.set_source_rgba(.88,.25,.28,.55*rosso);c.move_to(x+d*w*.95,yy*.6+y*.4);c.curve_to(x+d*w*.75,yy-8,x+d*w*.65,yy+10,x+d*w*.48,yy);c.stroke()
    c.arc(ix,iy,w*.40,0,7);q=C.RadialGradient(ix,iy,w*.1,ix,iy,w*.4);q.add_color_stop_rgb(0,.30,.70,.55);q.add_color_stop_rgb(1,.07,.33,.32);c.set_source(q);c.fill()
    for i in range(28): a=i*2*math.pi/28;c.set_line_width(w*.012);c.set_source_rgba(.75,.95,.75,.35);c.move_to(ix+math.cos(a)*w*.2,iy+math.sin(a)*w*.2);c.line_to(ix+math.cos(a)*w*.37,iy+math.sin(a)*w*.37);c.stroke()
    c.arc(ix,iy,w*.18,0,7);c.set_source_rgb(.03,.03,.07);c.fill();c.arc(ix-w*.11,iy-w*.13,w*.075,0,7);rgba(c,WH);c.fill();c.restore()
    forma();c.set_line_width(w*.045);c.set_source_rgb(.38,.16,.16);c.stroke()
    c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(9):
        q=(i+.5)/9;px=x-w+2*w*q;py=y-h*.975*4*q*(1-q)*1.0+w*.03;d=(q-.5)*2;c.set_line_width(w*.035);c.set_source_rgb(.22,.10,.12);c.move_to(px,py);c.line_to(px+d*w*.13,py-w*.16*(1.2-abs(d)*.5)*(2*ap-1));c.stroke()
def s1(c,t,g,s):
    cucina(c);t1=t_(1,1);bl=1-.95*max(0,1-abs(t-1.5)/.12)-.95*max(0,1-abs(t-3.4)/.12)
    occhio(c,W/2,606,128,max(.05,bl),g,0,(.05*math.sin(g*1.4),.09));intera(c,W/2,BY-150,152+3*math.sin(g*3))
    tit(c,'Intera?' ,320,112);tit(c,'Non succede niente' if t<t1 else 'Il gas non c\'è ancora',430,76,CR if t<t1 else GA)
# cellule: file di mattoncini, ognuno con la sua sacca
CW,CH=212,250;X0,Y0=W/2-2.5*CW,470
def celle():
    L=[];rg=np.random.default_rng(8)
    for r in range(-1,5):
        for q in range(-1,6):
            x=X0+(q+.5)*CW;y=Y0+(r+.5)*CH+(CH/2 if q%2 else 0)-60
            e=[(rg.uniform(-34,34),-46+i*30+rg.uniform(-6,6)) for i in range(4)]
            m=[]
            for k in range(8):
                sx=(-1,1)[k%2];m.append((sx*(CW/2-25),-84+(k//2)*56+rg.uniform(-9,9)))
            L.append((x,y,e,m,q,r))
    return L
CE=celle()
def enzima(c,x,y,an,r=17,a=1):
    c.new_path();c.move_to(x,y);c.arc(x,y,r,an+.5,an+5.78);c.close_path();rgba(c,EN,a);c.fill_preserve();c.set_line_width(3);rgba(c,(.5,.15,.05),a);c.stroke()
def zolfo(c,x,y,an,a=1):
    for d in (-1,1): c.arc(x+d*9*math.cos(an),y+d*9*math.sin(an),9.5,0,7);rgba(c,GI if d>0 else (1,.95,.70),a);c.fill()
def cella(c,x,y,e,m,g,cont=True,sac=1,mur=1):
    rr(c,x-CW/2+5,y-CH/2+5,CW-10,CH-10,34);c.set_source_rgba(.90,.62,.80,.55);c.fill_preserve();c.set_line_width(10);c.set_source_rgba(1,.90,.95,mur);c.stroke()
    if sac>0:
        c.save();c.translate(x,y);c.scale(1,1.38);c.arc(0,0,62,0,7);c.restore();c.set_source_rgba(.48,.20,.55,.62*sac);c.fill_preserve();c.set_line_width(6);c.set_source_rgba(.86,.68,1,sac);c.stroke()
    if cont:
        for i,(a,b) in enumerate(e): enzima(c,x+a+4*math.sin(g*2+i*2+x),y+b+4*math.cos(g*1.7+i+y),g*.8+i*2)
        for i,(a,b) in enumerate(m): zolfo(c,x+a+3*math.sin(g*2.3+i+y),y+b+4*math.cos(g*1.9+i*2+x),i+g*.7)
def legenda(c,a):
    if a<=0: return
    c.push_group();rr(c,130,1236,820,76,30);c.set_source_rgba(*INK,.88);c.fill();enzima(c,180,1274,.2,19);zolfo(c,480,1274,.4)
    font(c,38);rgba(c,EN);c.move_to(212,1288);c.show_text('enzima');rgba(c,GI);c.move_to(508,1288);c.show_text('molecola con zolfo');c.pop_group_to_source();c.paint_with_alpha(a)
def campo(c): c.rectangle(0,480,W,840);c.clip()
def s2(c,t,g,s):
    grad(c,(.30,.10,.30),(.50,.17,.38));t1=t_(2,1);k=ease(t/1.3);R=170+900*k**2
    if k<.99: aperta(c,W/2,900,300)
    c.save();campo(c);c.arc(W/2,900,R,0,7);c.clip();c.set_source_rgb(.62,.28,.52);c.paint();z=.45+.55*k;c.translate(W/2,900);c.scale(z,z);c.translate(-W/2,-900)
    for x,y,e,m,q,r in CE: cella(c,x,y,e,m,g)
    c.restore()
    if k<.99: c.save();campo(c);c.arc(W/2,900,R,0,7);c.set_line_width(14);rgba(c,WH);c.stroke();c.restore()
    tit(c,'Dentro le cellule',320,104);tit(c,'separati' ,435,96,GA,ease((t-t1+.1)/.25));legenda(c,ease((t-1.5)/.4))
def s3(c,t,g,s):
    grad(c,(.30,.10,.30),(.50,.17,.38));t1=t_(3,1);tip=430+900*ease((t-.15)/1.1);G=62*ease((t-.7)/.9);tip-=1000*ease((t-2.3)/.7)
    c.save();campo(c);c.set_source_rgb(.30,.09,.30);c.paint();lib=[]
    for x,y,e,m,q,r in CE:
        dx=(-1 if x<W/2 else 1)*G
        if q==2:
            u=t-(.15+1.1*max(0,min(1,(y-430)/900)))
            if u>0:
                k=ease(u/.35)
                for d in (-1,1):
                    c.save();c.rectangle(W/2 if d>0 else -200,0,W/2+200,H);c.clip();c.translate(d*G*k,0);cella(c,x,y,e,m,g,False,1-k,1);c.restore()
                lib.append((x,y,e,m,u))
            else: cella(c,x,y,e,m,g)
        else: cella(c,x+dx*.5,y,e,m,g)
    n=0
    for x,y,e,m,u in lib:
        k=ease(u/1.2)
        for i,(a,b) in enumerate(e):
            sx=1 if (i%2) else -1;px=x+a*(1-k)+sx*k*(58+14*math.sin(g*1.5+i*3+y));py=y+b+k*26*math.sin(g*1.3+i*2);enzima(c,px,py,g*2+i*2)
        for i,(a,b) in enumerate(m):
            n+=1;tc=1.3+1.9*RN[n][0];w=u-tc;px=x+a*(1-.3*k)+16*k*math.sin(g*1.8+i*2);py=y+b+22*k*math.cos(g*1.6+i)
            if w<0: zolfo(c,px,py,i+g)
            else:
                if w<.3: c.arc(px,py,14+70*w,0,7);c.set_line_width(5);rgba(c,GA,1-w/.3);c.stroke()
                ricciolo(c,px+20*math.sin(g*2+n),py-240*w,1.05,g+n,min(1,w/.2)*(1-ease((w-1.2)/.6)))
    c.restore()
    if tip<1330 or True:
        c.save();campo(c);wd=min(30,G*.8+8);c.new_path();c.move_to(W/2,tip);c.line_to(W/2+wd,tip-150);c.line_to(W/2+wd,470);c.line_to(W/2-wd,470);c.line_to(W/2-wd,tip-150);c.close_path();q=C.LinearGradient(W/2-wd,0,W/2+wd,0);q.add_color_stop_rgb(0,.66,.72,.82);q.add_color_stop_rgb(.5,1,1,1);q.add_color_stop_rgb(1,.6,.66,.78);c.set_source(q);c.fill();c.restore()
    if t<t1: tit(c,'La lama li mescola',340,104)
    else: tit(c,'Nasce il gas',330,120,GA);tit(c,'in pochi secondi',430,64,CR)
    legenda(c,1)
def pelle(c,x,dent,larg,apert,punta,rot):
    """buccia e polpa viste di lato: prima si piega sotto la lama, poi si rompe"""
    y0=900;c.save();c.rectangle(x-225,480,450,790);c.clip()
    def prof(px): return y0+dent*math.exp(-((px-x)/larg)**2)
    for lay,col in enumerate(((.55,.16,.42),(.97,.86,.93),(.90,.66,.82),(.97,.86,.93),(.90,.66,.82))):
        oy=(0,24,112,200,288)[lay];k=1-lay*.16
        for d in (-1,1):
            c.new_path();n=30
            c.move_to(x+d*230,1300)
            for i in range(n+1):
                px=x+d*(230-230*i/n);c.line_to(px+d*apert*math.exp(-abs(px-x)/70)*(1 if rot else 0),y0+oy+dent*k*math.exp(-((px-x)/larg)**2))
            c.line_to(x+d*(apert if rot else 0),1300);c.close_path();c.set_source_rgb(*col);c.fill()
    if rot: c.new_path();c.move_to(x-apert,y0+dent-6);c.line_to(x+apert,y0+dent-6);c.line_to(x,y0+dent+130);c.close_path();c.set_source_rgb(.35,.10,.28);c.fill()
    c.restore()
def filo(c,x,y,r):
    """profilo della lama, r: raggio della punta"""
    w=46;c.save();c.rectangle(x-225,480,450,790);c.clip();c.new_path();c.arc(x,y-r,r,.35,math.pi-.35);c.line_to(x-w,y-240);c.line_to(x-w,470);c.line_to(x+w,470);c.line_to(x+w,y-240);c.close_path()
    q=C.LinearGradient(x-w,0,x+w,0);q.add_color_stop_rgb(0,.62,.69,.80);q.add_color_stop_rgb(.5,.98,.99,1);q.add_color_stop_rgb(1,.56,.63,.76);c.set_source(q);c.fill_preserve();c.set_line_width(4);rgba(c,INK,.7);c.stroke();c.restore()
def s4(c,t,g,s):
    grad(c,(.18,.10,.26),(.42,.16,.36));t1=t_(4,1);tb=t1-.15
    for x,r,lab,col in ((285,3,'affilata',CR),(795,24,'poco affilata',EN)):
        rr(c,x-225,480,450,790,36);c.set_source_rgba(1,1,1,.07);c.fill();sm=r<9
        te=1.5 if sm else tb;D=14 if sm else 120;gi=.5
        if t<te: dent=D*ease((t-gi)/(te-gi));ty=900+dent if t>gi else 900-190*(1-ease(t/gi))
        else: dent=D*math.exp(-6*(t-te));ty=900+D+ (70 if sm else 60)*ease((t-te)/.3)
        ro=t>=te;pelle(c,x,dent,30 if sm else 95,(15 if sm else 36)*ease((t-te)/.2) if ro else 0,r,ro);filo(c,x,ty,r)
        if ro:
            c.save();c.rectangle(x-225,480,450,790);c.clip();per=.95;kk=int((t-te)/per);u=(t-te)-kk*per
            for d in (-1,1): 
                n=(1 if d<0 else 2) if sm else 60
                spruzzo(c,x+d*(40 if sm else 62),900,u+.02,n,900 if sm else 1500,17+d+kk*7,8,(.86,1,.72))
            c.restore()
        c.save();rr(c,x-225,480,450,790,36);c.set_line_width(6);rgba(c,CR,.35);c.stroke();c.restore();rr(c,x-190,1176,380,72,30);c.set_source_rgba(*INK,.85);c.fill();text(c,lab,x,1227,46,col)
    if t<t1: tit(c,'La lama conta',340,112)
    else:
        z=pop((t-t1-.5)/.4) if t>t1+.5 else 0
        if z>0: tit(c,'fino a 40 volte',330,118*max(.3,z),GA)
        else: tit(c,'Quanti schizzi?',340,112)
        tit(c,'più gocce',430,64,CR,ease((t-t1-.7)/.3))
    nota(c,'lama molto ingrandita')
def lacrima(c,x,y,r,a=1):
    c.new_path();c.move_to(x,y-r*1.9);c.curve_to(x+r*.3,y-r*1.1,x+r,y-r*.6,x+r,y);c.arc(x,y,r,0,math.pi);c.curve_to(x-r,y-r*.6,x-r*.3,y-r*1.1,x,y-r*1.9);c.close_path();q=C.LinearGradient(0,y-r*2,0,y+r);q.add_color_stop_rgba(0,.85,.97,1,.9*a);q.add_color_stop_rgba(1,.32,.72,1,.95*a);c.set_source(q);c.fill();c.arc(x-r*.35,y-r*.05,r*.2,0,7);rgba(c,WH,.9*a);c.fill()
def s5(c,t,g,s):
    grad(c,(.50,.22,.34),(.86,.52,.42));t1=t_(5,1);x,y,w=W/2,780,300;ro=ease((t-.7)/.8)*(1-.6*ease((t-t1-.8)/1.2));ap=1-.35*ease((t-.8)/.4)+.2*ease((t-t1-1)/.8)-.85*max(0,1-abs(t-1.35)/.13)-.85*max(0,1-abs(t-t1-.5)/.13)
    occhio(c,x,y,w,max(.06,ap),g,ro)
    if t>t1-.3:
        k=ease((t-t1+.3)/.5);h=w*.5*max(.06,ap);c.set_line_width(20);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(.45,.80,1,.75*k);c.move_to(x-w*.86,y+h*.30);c.curve_to(x-w*.45,y+h*.95,x+w*.45,y+h*.95,x+w*.86,y+h*.27);c.stroke()
        for i,(dx,ph) in enumerate(((-150,0),(20,.45),(165,.2),(-60,.7))):
            u=(t-t1+.1)*.75-ph
            if u>0: u%=1;lacrima(c,x+dx+6*math.sin(u*9),y+h*.85+30+400*u*u+30*u,24+8*math.sin(math.pi*min(1,u*2)/2),1-ease((u-.85)/.15))
    for i in range(16):
        q=RN[i+90];u=t*.62-q[0]*.9+.35
        if u<0: continue
        sx=150+780*q[1];tx,ty=x+(q[2]-.5)*w*1.0,y+20+(q[3]-.5)*w*.3
        if u<1: k=ease(u);ricciolo(c,sx+(tx-sx)*k,1310+(ty-1310)*k,.9-.3*k,g+i,min(1,u*5))
        else:
            v=max(0,t-t1-.1-q[4]*1.3);ricciolo(c,tx+(q[2]-.5)*60*v,ty+(260*v*v+40*v),.6,g+i,1-ease(v/1.1),mix(GA,(.45,.80,1),ease(v/.6)))
    tit(c,'Il gas raggiunge l\'occhio' if t<t1 else 'Le lacrime lo lavano via',360,80,GA if t<t1 else (.62,.88,1))
def s6(c,t,g,s):
    t1=t_(6,1);cucina(c)
    if t<t1:
        intera(c,W/2,BY-205,195);coltello(c,W/2,BY-500-12*math.sin(g*3))
        tit(c,'Dentro non c\'è gas',340,104)
    else:
        affetta(c,g,t-t1,[(.35,0),(1.15,75)]);tit(c,'Lo crea',320,112,GA);tit(c,'quando la tagli',435,104)
SC=[s0,s1,s2,s3,s4,s5,s6]
def f(i,j): return T[i]['frasi'][j][1]
FX=[('plop',a,.14) for a in (.12,1.2,2.1,3.0)]+[('ding',f(2,1),.05,740),('plop',T[3]['start']+.5,.12)]+[('ding',f(3,1)+.16*k,.03,700+90*k) for k in range(6)]+[('plop',T[4]['start']+1.5,.08),('plop',f(4,1)-.1,.22),('ding',f(4,1)+.6,.08,988)]+[('plop',f(5,1)+.45*k,.08) for k in range(4)]+[('plop',f(6,1)+.35,.15),('plop',f(6,1)+1.15,.12)]
