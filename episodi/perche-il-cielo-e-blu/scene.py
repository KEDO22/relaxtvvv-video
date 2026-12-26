from base import *
def f(i,j): return T[i]['frasi'][j][1]
def t_(i,j): return f(i,j)-T[i]['start']
RO,BL=(1,.33,.27),(.30,.62,1)
SPET=[(1,.30,.27),(1,.60,.20),(1,.88,.30),(.35,.88,.45),(.30,.62,1),(.66,.42,1)]
def mix(a,b,k): return tuple(x*(1-k)+y*k for x,y in zip(a,b))
def cielo(c,su,giu):
    g=C.LinearGradient(0,0,0,1330);g.add_color_stop_rgb(0,*su);g.add_color_stop_rgb(1,*giu);c.set_source(g);c.paint()
def sole(c,x,y,r,g,col=(1,.93,.60)):
    k=C.RadialGradient(x,y,r*.8,x,y,r*2.6);k.add_color_stop_rgba(0,*col,.55);k.add_color_stop_rgba(1,*col,0);c.set_source(k);c.arc(x,y,r*2.6,0,7);c.fill()
    c.arc(x,y,r*(1+.02*math.sin(g*3)),0,7);rgba(c,col);c.fill()
def nuvola(c,x,y,s,a=.92):
    c.new_path()
    for dx,dy,r in ((-70,10,42),(-20,-18,58),(45,-6,50),(92,14,34)): c.new_sub_path();c.arc(x+dx*s,y+dy*s,r*s,0,7)
    c.rectangle(x-72*s,y+8*s,166*s,42*s);c.set_source_rgba(1,1,1,a);c.fill()
def colline(c,g,k=0):
    for base,amp,col,fr,ph in ((1120,55,(.20,.55,.42),.0052,0),(1200,45,(.13,.42,.33),.0071,2),(1290,26,(.08,.29,.25),.0098,4)):
        c.new_path();c.move_to(0,H)
        for i in range(55): x=i*20;c.line_to(x,base+amp*math.sin(x*fr+ph))
        c.line_to(W,H);c.close_path();rgba(c,mix(col,(.16,.07,.12),k));c.fill()
def persona(c,x,y,s=1,col=(.05,.09,.18)):
    rgba(c,col);c.save();c.translate(x,y);c.scale(s,s);rr(c,-24,-112,48,72,20);c.fill();rr(c,-22,-52,18,54,8);c.fill();rr(c,4,-52,18,54,8);c.fill();c.arc(4,-140,25,0,7);c.fill();c.restore()
def titolo(c,s,y,z,col=WH,a=1):
    font(c,z);e=c.text_extents(s);c.move_to(W/2-e[4]/2,y);c.text_path(s);c.set_line_width(z*.14);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(.02,.08,.22,.55*a);c.stroke_preserve();rgba(c,col,a);c.fill()
def onda(c,x0,x1,y,lam,amp,fase,col,sp=9,a=1):
    if x1<=x0: return
    c.new_path();n=int((x1-x0)/6)+2
    for i in range(n): x=x0+(x1-x0)*i/(n-1);c.line_to(x,y+amp*math.sin(2*math.pi*x/lam-fase))
    c.set_line_width(sp);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);rgba(c,col,a);c.stroke()
def paesaggio(c,g,su,giu,k=0):
    cielo(c,su,giu);sole(c,820,640,72,g);nuvola(c,(180+26*g)%1400-160,760,1.15);nuvola(c,(860+17*g)%1400-160,900,.8,.8);colline(c,g,k);persona(c,330,1215,1.1)
def s0(c,t,g,s):
    paesaggio(c,g,(.10,.38,.86),(.60,.83,.98));titolo(c,'Perché il cielo',300,112);titolo(c,'è blu?',430,150,(1,.90,.42))
def s1(c,t,g,s):
    t1=t_(1,1);sole(c,-10,880,190,g,(1,.96,.80));titolo(c,'Luce bianca',330,104)
    x=170+330*ease(t/.7);c.rectangle(170,868,x-170,24);rgba(c,WH);c.fill()
    k=ease((t-t1+.25)/.7)
    if k>0:
        titolo(c,'= tutti i colori',440,72,(1,.90,.42),k)
        c.save();c.rectangle(500,480,580,840);c.clip()
        for i,col in enumerate(SPET):
            y=880+(i-2.5)*118*k;c.move_to(500,880);c.line_to(590,y);c.set_line_width(10);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,col,k);c.stroke()
            onda(c,590,590+490*k,y,150-15*i,30,g*11,col)
        c.restore()
    c.new_path();c.move_to(500,770);c.line_to(600,960);c.line_to(400,960);c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(.75,.90,1,.30);c.fill_preserve();c.set_line_width(9);rgba(c,WH,.9);c.stroke()
R_=np.random.default_rng(5)
def molecole():
    P=[]
    while len(P)<26:
        p=R_.uniform((150,560),(930,1240))
        if all(np.hypot(*(p-q[:2]))>112 for q in P): P.append(np.array([*p,R_.uniform(0,3.14)]))
    return np.array(P)
M=molecole()
def aria(c,g):
    rr(c,90,490,900,800,44);c.set_source_rgba(.30,.55,.95,.10);c.fill()
    for x,y,a in M:
        a+=.5*math.sin(g*1.3+x);x+=5*math.sin(g*2+y);y+=5*math.cos(g*1.7+x)
        for d in (-1,1): c.arc(x+d*15*math.cos(a),y+d*15*math.sin(a),19,0,7);c.set_source_rgba(.68,.76,.90,.85);c.fill()
def percorso(y,urti,rng):
    P=[(60,y)];d=0.;n=0
    p=np.array([60.,y])
    while n<urti:
        C_=[m[:2] for m in M if 90<np.hypot(*(m[:2]-p))<330 and (n or m[0]<520)]
        if not C_: break
        if n==0: C_=sorted(C_,key=lambda m:abs(m[1]-y)*2+m[0])[:3]
        q=C_[rng.integers(len(C_))];P.append(tuple(q));p=np.array(q);n+=1
    a=rng.uniform(0,6.28) if urti else 0;P.append((p[0]+1500*math.cos(a),p[1]+1500*math.sin(a)));return np.array(P)
rg=np.random.default_rng(11)
ROS=[(percorso(560+i*85,0,rg),.12*i) for i in range(9)]
BLU=[(percorso(570+(i*37%8)*88,3,rg),.075*i) for i in range(22)]
def fotone(c,P,dist,col,coda=170):
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    if dist<=0 or dist-coda>L[-1]: return
    q=np.linspace(max(0,dist-coda),min(dist,L[-1]),26);X=np.interp(q,L,P[:,0]);Y=np.interp(q,L,P[:,1])
    c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(25):
        c.set_line_width(4+9*i/25);rgba(c,col,(i+1)/25);c.move_to(X[i],Y[i]);c.line_to(X[i+1],Y[i+1]);c.stroke()
    c.arc(X[-1],Y[-1],11,0,7);rgba(c,mix(col,WH,.55));c.fill()
def s2(c,t,g,s):
    t1=t_(2,1);b=t>=t1-.1
    titolo(c,'Il blu rimbalza' if b else 'Il rosso passa',330,104,BL if b else RO);aria(c,g);text(c,'schema semplificato',W/2,1326,30,WH,.6,False)
    c.save();rr(c,60,470,960,830,44);c.clip()
    for k in range(3):
        for P,d in ROS: fotone(c,P,(t-.35-d-1.25*k)*1000,RO if not b else mix(RO,(.2,.1,.2),.35))
        for P,d in BLU: fotone(c,P,(t-t1+.1-d-1.7*k)*820,BL,150)
    c.restore()
def s3(c,t,g,s):
    titolo(c,'Oltre 4 volte',330,112,BL);text(c,'luce deviata dall\'aria',W/2,420,48,WH,.85,False)
    for x,v,col,lab in ((330,1,RO,'rosso'),(750,4.35,BL,'blu')):
        h=140*v*pop((t-.25)/1.0);rr(c,x-110,1190-h,220,h,min(26,max(1,h/2)));gg=C.LinearGradient(0,1190-h,0,1190);gg.add_color_stop_rgb(0,*mix(col,WH,.25));gg.add_color_stop_rgb(1,*col);c.set_source(gg);c.fill()
        text(c,lab,x,1262,56,col)
        if t>.9: text(c,'1' if v==1 else 'più di 4',x,1165-h,66,WH,ease((t-.9)/.3))
    text(c,'650 nm',330,1310,34,WH,.6,False);text(c,'450 nm',750,1310,34,WH,.6,False)
PT=[(110+i*123,560+((i*5)%4)*105) for i in range(8)]+[(170+i*150,1000-((i*3)%2)*60) for i in range(6)]
def s4(c,t,g,s):
    k=ease(t/1.6);cielo(c,mix((.03,.05,.13),(.10,.38,.86),k),mix((.05,.09,.2),(.60,.83,.98),k));sole(c,900,590,62,g);colline(c,g);persona(c,540,1235,1.2)
    titolo(c,'Blu da ogni punto',330,100);e=(545,1062)
    for i,(x,y) in enumerate(PT):
        if y>940 and 380<x<700: continue
        u=((t-.15-.07*i)*1.05)%1.0 if t>.15+.07*i else -1
        c.arc(x,y,13,0,7);c.set_source_rgba(1,1,1,.8*k);c.fill()
        if u>=0:
            a=max(0,u-.28);c.set_line_width(10);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(.05,.20,.75,.9);u2=u*.93
            c.move_to(x+(e[0]-x)*a,y+(e[1]-y)*a);c.line_to(x+(e[0]-x)*u2,y+(e[1]-y)*u2);c.stroke()
def raggio(c,x0,y0,x1,y1,k,c0,c1,ent):
    n=60
    c.set_line_cap(C.LINE_CAP_BUTT);c.set_line_width(20)
    for i in range(int(n*k)):
        a,b=i/n,(i+1.3)/n;q=max(0,(a-ent)/(1-ent));rgba(c,mix(c0,c1,q));c.move_to(x0+(x1-x0)*a,y0+(y1-y0)*a);c.line_to(x0+(x1-x0)*b,y0+(y1-y0)*b);c.stroke()
def s5(c,t,g,s):
    t1=t_(5,1);k=ease(t/1.4);cielo(c,mix((.10,.38,.86),(.17,.10,.30),k),mix((.60,.83,.98),(.98,.50,.26),k))
    titolo(c,'Al tramonto',330,108,(1,.80,.45));titolo(c,'più aria da attraversare' if t<t1 else 'resta il rosso',430,60,WH if t<t1 else (1,.52,.42))
    cx,cy,r,ra=640,2010,820,985
    c.arc(cx,cy,ra,0,7);c.set_source_rgba(.55,.80,1,.36);c.fill();c.set_line_width(4);c.arc(cx,cy,ra,0,7);c.set_source_rgba(1,1,1,.5);c.stroke()
    c.arc(cx,cy,r,0,7);c.set_source_rgb(.09,.30,.27);c.fill()
    y=1182;ent=(cx-math.sqrt(ra**2-(cy-y)**2)-(-20))/(cx+20)
    raggio(c,cx,560,cx,y-20,ease((t-.2)/.8),(1,.98,.88),(1,.96,.80),.76);sole(c,cx,548,46,g)
    raggio(c,-20,y-30,cx-20,y-30,ease((t-.8)/1.3),(1,.98,.88),(1,.24,.16),max(.02,ent));sole(c,4,y-30,56,g,(1,.72,.38))
    persona(c,cx,1196,.62)
    a=ease((t-1.0)/.4);text(c,'mezzogiorno',cx+200,700,42,WH,a);text(c,'poca aria',cx+200,752,36,WH,.85*a,False)
    b=ease((t-1.8)/.4);text(c,'tramonto: tanta aria',270,1050,42,WH,b)
    if t>t1-.2:
        for i in range(9):
            u=((t-t1+.2)*.8+i*.137)%1;x=90+i*58;d=-1 if i%2 else 1;c.arc(x+30*u,y-30+d*(18+150*u),9*(1-u*.5),0,7);rgba(c,(.35,.66,1),1-u);c.fill()
    text(c,'non in scala',W/2,1322,32,WH,.7,False)
def s6(c,t,g,s):
    k=ease((t-.5)/.8)*(1-ease((t-(s['end']-s['start'])+.75)/.6))
    paesaggio(c,g,mix((.10,.38,.86),(.33,.12,.72),k),mix((.60,.83,.98),(.82,.66,.98),k))
    titolo(c,'Perché non',310,116);titolo(c,'è viola?',450,150,(1,.90,.42))
SC=[s0,s1,s2,s3,s4,s5,s6]
FX=[('ding',f(1,1)+.1*k,.035,660+110*k) for k in range(6)]+[('plop',f(2,1)+.25*k,.10) for k in range(5)]+[('ding',T[3]['start']+.8,.08,880),('ding',f(6,0)+.9,.07,740)]
