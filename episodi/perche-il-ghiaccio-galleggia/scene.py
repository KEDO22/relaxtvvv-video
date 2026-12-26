from base import *
def s0(c,t,g,s):
    text(c,'Perché il ghiaccio',W/2,300,98);text(c,'galleggia?',W/2,425,124,CY)
    X,Y,w,h=250,600,580,680
    top=Y+215;y,ro=fall(t,-.32,430,top+88,'su')
    glass(c,X,Y,w,h);cube(c,W/2,y,210,ro);water(c,X+8,w-16,top,Y+h-8,g,6+16*math.exp(-1.5*t))
def s1(c,t,g,s):
    t1=s['frasi'][1][1]-s['start'];t2=s['frasi'][2][1]-s['start'];text(c,'Chi affonda?',W/2,330,104)
    for i,(x,lab) in enumerate(((90,'Quasi tutti'),(590,'Acqua'))):
        a=ease((t-(0 if i==0 else t2-.35))/.3)
        c.push_group();top=780;glass(c,x,600,400,600)
        if i==0:
            col=ease((t-.6)/2);sz=200-26*col;y=500 if t<t1 else min(1200-14-sz/2,500+800*(t-t1)**2 if t-t1<.6 else 788+520*(t-t1-.6))
            cube(c,x+200,y+(0 if t<t1 else 0),sz,0 if t<t1 else .06*math.sin(6*(t-t1))*math.exp(-t+t1),False)
            c.save();c.translate(0,0);
            g2=C.LinearGradient(0,780,0,1200);g2.add_color_stop_rgba(0,1,.78,.4,.45);g2.add_color_stop_rgba(1,.9,.5,.2,.6)
            c.new_path();c.move_to(x+8,780+wave(x,g,4))
            for j in range(1,31): c.line_to(x+8+384*j/30,780+wave(x+384*j/30,g,4))
            c.line_to(x+392,1150);c.arc(x+350,1150,42,0,math.pi/2);c.arc(x+50,1150,42,math.pi/2,math.pi);c.close_path();c.set_source(g2);c.fill();c.restore()
            if .5<t<t1:
                p=ease((t-.5)/.5);c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,WH,.9*p)
                for d in (-1,1):
                    xx=x+200+d*(158-22*math.sin(5*t)**2);c.move_to(xx,500);c.line_to(xx-d*34,500);c.move_to(xx-d*16,484);c.line_to(xx-d*34,500);c.line_to(xx-d*16,516);c.stroke()
        else:
            y,ro=fall(t,t2-.1,500,top+79,'su');cube(c,x+200,y,190,ro);water(c,x+8,384,top,1192,g,5)
        text(c,lab,x+200,1275,56,OR if i==0 else CY);c.pop_group_to_source();c.paint_with_alpha(a)
# molecole: rete a nido d'ape, il liquido occupa il 9% in meno
A=82;R=20;BX,BW,BB=140,800,1230
def rete():
    P=[];hx=math.sqrt(3)*A
    for r in range(-1,9):
        for q in range(-1,9):
            ox=BX+20+q*hx+(r%2)*hx/2;oy=BB-52-r*1.5*A
            P+=[(ox,oy),(ox,oy-A)]
    P=np.array(P);P=P[(P[:,0]>BX+30)&(P[:,0]<BX+BW-30)&(P[:,1]>690)&(P[:,1]<BB-30)];return P
ICE=rete();YI=ICE[:,1].min()-42;hI=BB-YI;hL=hI/1.09;YL=BB-hL
def simula():
    rng=np.random.default_rng(4);N=len(ICE);lo=np.array([BX+42,YL+44]);hi=np.array([BX+BW-42,BB-42]);p=rng.uniform(lo,hi,(N,2));v=rng.normal(0,1,(N,2));F=[]
    for k in range(1500):
        d=p[:,None]-p[None];q=np.sqrt((d**2).sum(-1))+1e-6;f=np.where(q<72,(72-q)/72,0);np.fill_diagonal(f,0)
        v+=(d/q[...,None]*f[...,None]).sum(1)*1.6+rng.normal(0,.34,(N,2));v*=.93;p=p+v
        for j in (0,1):
            m=p[:,j]<lo[j];p[m,j]=lo[j];v[m,j]=abs(v[m,j]);m=p[:,j]>hi[j];p[m,j]=hi[j];v[m,j]=-abs(v[m,j])
        if k>=900:F.append(p.copy())
    return np.array(F),rng.uniform(0,6.28,N)
from scipy.optimize import linear_sum_assignment
LIQ,ANG=simula()
OFF=int((T[2]['end']-T[2]['start'])*FPS)
def ordina():
    d=((LIQ[OFF+15][:,None]-ICE[None])**2).sum(-1);return ICE[linear_sum_assignment(d)[1]]
ICE2=ordina()
NB=[(i,j) for i in range(len(ICE2)) for j in range(i) if abs(np.hypot(*(ICE2[i]-ICE2[j]))-A)<4]
def box(c,lev,ghi):
    rr(c,BX,650,BW,BB-650+8,36);c.set_source_rgba(1,1,1,.045);c.fill()
    c.save();rr(c,BX,650,BW,BB-650+8,36);c.clip();c.rectangle(BX,lev,BW,BB-lev+20);c.set_source_rgba(.25+.3*ghi,.6+.2*ghi,.95,.24);c.fill();c.set_line_width(6);rgba(c,CY,.9);c.move_to(BX,lev);c.line_to(BX+BW,lev);c.stroke();c.restore()
    rr(c,BX,650,BW,BB-650+8,36);c.set_line_width(8);rgba(c,WH,.7);c.stroke();text(c,'schema semplificato',W/2,1290,34,WH,.6,False)
def angs(i,t,k): return ANG[i]+(1-k)*(1.3*math.sin(1.7*t+ANG[i]*3))
def s2(c,t,g,s):
    text(c,'Acqua liquida',W/2,330,104,CY);text(c,'le molecole si muovono',W/2,420,50,WH,.85,False);box(c,YL,0)
    for i,p in enumerate(LIQ[int(t*FPS)]): mol(c,p[0],p[1],R,angs(i,g,0))
def ghiaccio(c,t,g,k,vuoti,bond):
    lev=YL+(YI-YL)*k;box(c,lev,k);pl=LIQ[min(len(LIQ)-1,OFF+int(t*FPS))];P=pl*(1-k)+ICE2*k
    P=P+np.stack([np.sin(g*9+ANG*5),np.cos(g*8+ANG*7)],1)*1.6*k
    if bond>0:
        c.set_line_width(7);rgba(c,CY,.75*bond)
        for i,j in NB: c.move_to(*P[i]);c.line_to(*P[j])
        c.stroke()
    if vuoti>0:
        hx=math.sqrt(3)*A;n=0
        for r in range(-1,8):
            for q in range(-1,9):
                cx=BX+20+q*hx+(r%2)*hx/2+hx/2;cy=BB-52-r*1.5*A-A/2
                # centro valido solo se ha 6 vicini
                if (abs(np.hypot(ICE[:,0]-cx,ICE[:,1]-cy)-A)<4).sum()==6:
                    b=pop((vuoti-n*.045)/.35) if vuoti>n*.045 else 0;n+=1
                    if b>0:
                        c.arc(cx,cy,42*b,0,2*math.pi);rgba(c,OR,.30);c.fill_preserve();c.set_line_width(6);rgba(c,OR,.95);c.stroke()
    for i,p in enumerate(P): mol(c,p[0],p[1],R,angs(i,g,k))
    return lev
def s3(c,t,g,s):
    t1=s['frasi'][1][1]-s['start'];k=ease((t-.25)/1.5)
    text(c,'Ghiaccio' if k>.3 else 'Acqua liquida',W/2,330,104,CY)
    if t<t1: text(c,'0 °C: si bloccano',W/2,420,50,WH,ease((t-.7)/.3)*.85,False)
    else: text(c,'spazi vuoti',W/2,425,62,OR,ease((t-t1)/.25))
    ghiaccio(c,t,g,k,max(0,t-t1),ease((t-1.5)/.5))
def s4(c,t,g,s):
    t1=s['frasi'][1][1]-s['start'];tn=1.25
    if t<t1-.1:
        n=round(9*ease((t-tn)/.8));text(c,f'+{n}%' if t>tn else 'Stesse molecole',W/2,370,190 if t>tn else 100,OR if t>tn else WH)
        text(c,'di volume, circa' if t>tn else f'{len(ICE2)} prima, {len(ICE2)} dopo',W/2,450,50,WH,.85,False)
        lev=ghiaccio(c,9,g,1,0,1);a=ease((t-tn)/.3)
        if a>0:
            c.set_dash([22,16]);c.set_line_width(7);rgba(c,OR,a);c.move_to(BX,YL);c.line_to(BX+BW,YL);c.stroke();c.set_dash([])
            c.rectangle(BX+4,lev,BW-8,YL-lev);rgba(c,OR,.28*a);c.fill()
    else:
        u=t-t1+.1;text(c,'Meno denso',W/2,330,104,CY);text(c,'= galleggia',W/2,440,84,OR,ease((u-1.2)/.25))
        X,Y,w,h=250,600,580,640;top=Y+190;y=top+96+(230*math.exp(-3*u)*math.cos(4.5*u) if u>0 else 230)
        glass(c,X,Y,w,h);cube(c,W/2,y,230,.16*math.exp(-u)*math.sin(4*u)+.04*math.sin(1.5*u));water(c,X+8,w-16,top,Y+h-8,g,8)
def pesce(c,x,y,sz,d,t,col):
    c.save();c.translate(x,y);c.scale(d*sz,sz);w=.25*math.sin(t*9)
    c.move_to(-.8,0);c.line_to(-1.5,-.5+w);c.line_to(-1.5,.5+w);c.close_path();rgba(c,col);c.fill()
    c.save();c.scale(1,.55);c.arc(0,0,1,0,2*math.pi);c.restore();rgba(c,col);c.fill()
    c.arc(.5,-.13,.13,0,6.3);rgba(c,WH);c.fill();c.arc(.54,-.13,.065,0,6.3);c.set_source_rgb(0,0,.1);c.fill();c.restore()
def s5(c,t,g,s):
    t1=s['frasi'][1][1]-s['start'];top=640
    text(c,'Il lago gela',W/2,330,104);text(c,'dall\'alto',W/2,440,104,CY)
    c.rectangle(0,top,W,1330-top);gr=C.LinearGradient(0,top,0,1330);gr.add_color_stop_rgb(0,.25,.66,.95);gr.add_color_stop_rgb(1,.05,.24,.52);c.set_source(gr);c.fill()
    c.move_to(0,1290)
    for i in range(41): c.line_to(W*i/40,1285+22*math.sin(i*.7)+10*math.sin(i*1.9))
    c.line_to(W,H);c.line_to(0,H);c.close_path();c.set_source_rgb(.10,.12,.2);c.fill()
    for i in (0,1,3,4):
        c.set_line_width(12);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(.2,.7,.5,.8);x=90+i*235
        c.move_to(x,1290);c.curve_to(x+18*math.sin(g*1.5+i),1240,x-18*math.sin(g*1.5+i),1200,x+24*math.sin(g*1.5+i),1160);c.stroke()
    th=8+130*ease(t/2.2)
    c.rectangle(0,top-th*.083,W,th);gi=C.LinearGradient(0,top,0,top+th);gi.add_color_stop_rgb(0,.97,1,1);gi.add_color_stop_rgb(1,.68,.88,1);c.set_source(gi);c.fill()
    c.set_line_width(5);rgba(c,WA,.35)
    for x,q in ((160,.5),(420,.7),(700,.45),(930,.65)):
        if th>60: c.move_to(x,top+8);c.line_to(x+26,top+th*q*.6);c.line_to(x+8,top+th*q);c.stroke()
    v=1
    pesce(c,(-120+230*g)%1300-110,960,62,1,g,OR);pesce(c,1190-(190*g)%1300,1080,46,-1,g+1,RD);pesce(c,(500+150*g)%1300-110,1165,38,1,g+2,(1,.88,.5))
    for i in range(9):
        r=np.random.default_rng(i);x=r.uniform(0,W);y=(r.uniform(0,600)+150*g)%600;c.arc(x+8*math.sin(g*3+i),y,r.uniform(4,9),0,6.3);rgba(c,WH,.45 if y>470 or y<230 else .12);c.fill()
    text(c,'ghiaccio',W/2,top+92,46,(.05,.3,.6),ease((t-1.4)/.4));text(c,'sul fondo, circa 4 °C',W/2,1250,46,WH,ease((t-t1)/.3))
SC=[s0,s1,s2,s3,s4,s5]
def f(i,j): return T[i]['frasi'][j][1]
# effetti sonori: (tipo, secondo, volume[, frequenza])
FX=[('plop',.1,.22),('plop',f(1,1)+.45,.16),('plop',f(1,2)+.32,.22),('plop',f(4,1)+.1,.16),('ding',T[4]['start']+1.3,.09,880),('ding',T[3]['start']+1.7,.05,1320)]+[('ding',f(3,1)+.1*k,.035,990+110*k) for k in range(5)]
