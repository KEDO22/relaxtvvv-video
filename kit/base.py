"""Funzioni comuni: disegno, sottotitoli, render. Ogni episodio fa: from base import *"""
import cairocffi as C,numpy as np,json,math,subprocess,os,sys
EP=os.environ["EPISODIO"]
W,H,FPS=1080,1920,30
T=json.load(open(EP+'/_lavoro/tempi.json'))
BG1,BG2=(.035,.06,.14),(.05,.13,.25)
CY=(.36,.85,1);WA=(.13,.47,.86);WH=(.96,.98,1);OR=(1,.70,.28);RD=(1,.42,.38)
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def pop(x):
    x=min(1,max(0,x)); return 1+2.2*(x-1)**3+1.2*(x-1)**2
def rgba(c,col,a=1): c.set_source_rgba(*col,a)
def font(c,size,bold=True): c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL); c.set_font_size(size)
def text(c,s,x,y,size,col=WH,a=1,bold=True):
    font(c,size,bold); e=c.text_extents(s); c.move_to(x-e[4]/2,y); rgba(c,col,a); c.show_text(s)
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def bg(c):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*BG1);g.add_color_stop_rgb(1,*BG2);c.set_source(g);c.paint()
def wave(x,t,A=6): return A*math.sin(x/70+t*2.6)+A*.5*math.sin(x/37-t*3.3)
def water(c,x,w,top,bot,t,A=6,r=40):
    c.new_path();c.move_to(x,top+wave(x,t,A))
    for i in range(1,41): c.line_to(x+w*i/40,top+wave(x+w*i/40,t,A))
    c.line_to(x+w,bot-r);c.arc(x+w-r,bot-r,r,0,math.pi/2);c.arc(x+r,bot-r,r,math.pi/2,math.pi);c.close_path()
    g=C.LinearGradient(0,top,0,bot);g.add_color_stop_rgba(0,.30,.72,1,.75);g.add_color_stop_rgba(1,*WA,.95);c.set_source(g);c.fill_preserve()
    c.save();c.clip();c.set_line_width(7);rgba(c,WH,.7);c.move_to(x,top+wave(x,t,A))
    for i in range(1,41): c.line_to(x+w*i/40,top+wave(x+w*i/40,t,A))
    c.stroke();c.restore()
def glass(c,x,y,w,h):
    c.set_line_width(12);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,WH,.85)
    c.new_path();c.move_to(x,y);c.line_to(x,y+h-50);c.arc_negative(x+50,y+h-50,50,math.pi,math.pi/2);c.line_to(x+w-50,y+h);c.arc_negative(x+w-50,y+h-50,50,math.pi/2,0);c.line_to(x+w,y);c.stroke()
    c.set_line_width(10);rgba(c,WH,.22);c.move_to(x+34,y+60);c.line_to(x+34,y+h-120);c.stroke()
def cube(c,x,y,s,rot,ice=True):
    c.save();c.translate(x,y);c.rotate(rot);rr(c,-s/2,-s/2,s,s,s*.16)
    g=C.LinearGradient(-s/2,-s/2,s/2,s/2)
    if ice: g.add_color_stop_rgba(0,.95,1,1,.95);g.add_color_stop_rgba(1,.62,.86,1,.85)
    else: g.add_color_stop_rgb(0,1,.82,.45);g.add_color_stop_rgb(1,.93,.55,.2)
    c.set_source(g);c.fill_preserve();c.set_line_width(6);rgba(c,WH,.9 if ice else .5);c.stroke()
    if ice:
        c.set_line_width(8);c.set_line_cap(C.LINE_CAP_ROUND);rgba(c,WH,.95);c.move_to(-s*.3,-s*.12);c.line_to(-s*.12,-s*.3);c.stroke();c.move_to(-s*.3,s*.08);c.line_to(s*.02,-s*.24);c.stroke()
    c.restore()
def mol(c,x,y,r,ang,a=1):
    for d in (-.91,.91):
        c.arc(x+math.cos(ang+d)*r*.95,y+math.sin(ang+d)*r*.95,r*.56,0,2*math.pi);rgba(c,WH,a);c.fill()
    c.arc(x,y,r,0,2*math.pi);g=C.RadialGradient(x-r*.3,y-r*.35,r*.1,x,y,r);g.add_color_stop_rgba(0,1,.62,.56,a);g.add_color_stop_rgba(1,.90,.24,.25,a);c.set_source(g);c.fill()
def fall(t,t0,y0,yeq,kind):
    """caduta e assestamento del cubetto"""
    tt=t-t0
    if tt<0: return y0,0
    tf=.42
    if tt<tf: return y0+(yeq-60-y0)*(tt/tf)**2,.25*tt/tf
    u=tt-tf
    if kind=='su': return yeq+(-60*math.cos(5.2*u)+150*math.sin(5.2*u))*math.exp(-1.7*u),.25*math.cos(4*u)*math.exp(-1.2*u)+.05*math.sin(1.6*u)
def sotto(c,t,s):
    for i,(f,a,b) in enumerate(s['frasi']):
        if a-.05<=t<(min(b+.1,s['frasi'][i+1][1]-.05) if i+1<len(s['frasi']) else b+.1):
            w=f.split();font(c,62);rows=[[]]
            for x in w:
                if c.text_extents(' '.join(rows[-1]+[x]))[4]>860: rows.append([])
                rows[-1].append(x)
            n=sum(len(x)+1 for x in w);p=(t-a)/(b-a)*n;y=1400;k=0
            c.save();q=.94+.06*ease((t-a+.05)/.12);c.translate(W/2,1430);c.scale(q,q);c.translate(-W/2,-1430)
            for r in rows:
                font(c,62);tw=c.text_extents(' '.join(r))[4];x=W/2-tw/2;sp=c.text_extents('a a')[4]-2*c.text_extents('a')[4]
                for m in r:
                    on=k<=p<k+len(m)+1;c.move_to(x,y);c.text_path(m);c.set_line_width(16);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(.02,.04,.1,.9);c.stroke_preserve();rgba(c,OR if on else WH);c.fill()
                    x+=c.text_extents(m)[4]+sp;k+=len(m)+1
                y+=84
            c.restore()
