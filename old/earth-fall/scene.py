from draw import *
SLAM=wt_(2,'slam')+.08
def frame(c,t):
    i=min(int(round(t*FPS)),N-1);sh=0
    if t<ST[1]-.05:
        y=HOV+ .5*2300*max(0,t-.12)**2;cam=max(0,(y-HY))*.88
        surface(c,t,cam,0,y);hero(c,HX,y-cam,1.45,.12*math.sin(t*5),t,cl(t*2.2),1,look=(0,cl(t*3)))
    elif t<ST[2]-.05:
        space(c,t);a=ST[1]-.05;q=(t-a)/(ST[2]-ST[1]);z=back(q*4)
        R=390*(.8+.2*z);globe(c,HX,840,R,t,0,0,44);yy=840-R+2*R*sm(q,.0,1.0)*.42
        c.set_dash([4,26]);c.set_line_cap(1);c.set_line_width(9);c.move_to(HX,yy);c.line_to(HX,840+R);c.set_source_rgba(1,1,1,.8);c.stroke();c.set_dash([])
        hero(c,HX,yy,.5,0,t,1,1)
        k=back((t-wt_(1,'other'))/.2)
        if t>wt_(1,'other'):pill(c,'OUT HERE?',HX,840+R+52,62,h('ff3d6e'),k=k)
    elif t<ST[3]-.05:
        if t<SLAM-.72:
            space(c,t);q=t-ST[2];globe(c,HX,840,400,t,q*1.5,0,44)
            for a in(0,pi):
                r=475;a0=a-.9+q*1.5;a1=a+.35+q*1.5;c.set_line_cap(1);c.set_line_width(20);c.set_source_rgb(*h('fff04a'));c.arc(HX,840,r,a0,a1);c.stroke()
                ex,ey=HX+r*math.cos(a1),840+r*math.sin(a1);c.save();c.translate(ex,ey);c.rotate(a1+pi/2);poly(c,[(42,0),(-14,-34),(-14,34)]);c.fill();c.restore()
            pill(c,'1,000 MPH SPIN AT THE EQUATOR',HX,270,50,h('ff3d6e'),k=back(q*4))
        else:
            q=t-SLAM;hit=q>=0;s=-(SW-105)*cl((q+.72)/.72)**2.2
            if hit:sh=34*math.exp(-q*7)*math.sin(q*75)
            c.save();c.translate(sh,sh*.5);off=(t-SLAM+.72)*1500 if not hit else 1080+500*(1-math.exp(-q*3))
            walls(c,6.3e6,off,1300*(1 if not hit else math.exp(-q*4)),s,1,kmpp=.02)
            for k in range(3):
                X=960-k*85+((-t*300)%85);poly(c,[(X,560),(X-44,595),(X,630),(X-14,595)]);c.set_source_rgba(1,.94,.29,.9 if not hit else 0);c.fill()
            if hit:
                n=14;p=[]
                for k in range(n*2):
                    r=(185 if k%2 else 285)*back(q*7)*(1-.25*cl(q));a=k*pi/n+.1;p.append((HX+90+r*math.cos(a),HY-20+r*math.sin(a)))
                poly(c,p);fs(c,h('fff04a'),10)
            hero(c,HX+(0 if not hit else 14*math.exp(-q*3)),HY,1.35,(.12*math.sin(t*6) if not hit else -.55*back(q*5)),t,1 if not hit else .3,1,look=(1,0))
            if hit:text(c,'SPLAT',HX,420,190*back(q*7),h('ff3d6e'),o=30)
            c.restore()
    elif t<ST[4]-.05:
        space(c,t);q=t-ST[3];k=back((q-.1)/.55);globe(c,HX,790,370,t,.0,pi/2*(1-k),44)
        c.set_line_width(12);c.set_source_rgb(*h('fff04a'));c.set_dash([26,20])
        for s in(-1,1):c.move_to(HX,790+s*385);c.line_to(HX,790+s*440);c.stroke()
        c.set_dash([])
        if q>.45:
            pill(c,'SOUTH POLE',HX,310,54,h('19a8c8'),k=back((q-.45)*5));pill(c,'NORTH POLE',HX,1262,54,h('19a8c8'),k=back((q-.6)*5) if q>.6 else 0)
    elif t<POP:
        sec=trip(t);z,v=phys(sec);sp=SPD[i];up=t>ST[7]+.0;d=-1 if up else 1
        near=math.exp(-max(0,(t-CENT))*4) if t>=CENT else 0
        j=(sp/3600)**2*7;sh=j*math.sin(t*91);c.save();c.translate(sh+near*30*math.sin(t*80),j*math.cos(t*77))
        walls(c,(z if not up else -z),scr[i],sp,0,d)
        cen=math.exp(-(z/1.1e6)**2)
        if cen>.02:
            R=950;g=C.RadialGradient(HX,HY,20,HX,HY,R);g.add_color_stop_rgba(0,1,.95,.65,.95*cen);g.add_color_stop_rgba(.35,1,.75,.25,.5*cen);g.add_color_stop_rgba(1,1,.6,.1,0);c.set_source(g);c.paint()
        zero=CENT+.25<t<ST[7]
        rot=.1*math.sin(t*7) if not zero else (t-CENT-.25)*1.1
        if up:rot=.1*math.sin(t*6)
        if zero:
            for k in range(8):
                a=k*pi/4;r=315+18*math.sin(t*9);c.save();c.translate(HX+r*math.cos(a),HY+r*math.sin(a));c.rotate(a);poly(c,[(60,0),(10,-34),(10,-13),(-45,-13),(-45,13),(10,13),(10,34)]);fs(c,(1,1,1),7);c.restore()
        hero(c,HX,HY,1.4,rot,t,(.35+.65*sp/3600) if not zero else .12,.9 if not zero else .25,look=(0,(-1 if up else 1) if not zero else 0),up=-1 if up else 1)
        c.restore()
        if t<ST[5]-.1:
            a1,a2=wt_(4,'air'),wt_(4,'heat')
            for s,a,x in(('NO AIR',a1,235),('NO HEAT',a2,845)):
                if t>a:pill(c,s,x,1210,62,h('ff3d6e'),k=back((t-a)*6))
        if t<CENT+.3 or up:hud(c,t,v*2.23694,sec)
        elif t<wt_(6,'zero')-.02:hud(c,t,v*2.23694,sec,False)
        if t>=wt_(6,'zero')-.02 and not up:
            text(c,'0 G',HX,430,270*back((t-wt_(6,'zero')+.02)*6),(1,1,1),o=34)
        minimap(c,z,t)
        r=abs(z)/6.371e6;nm=LAY[0 if r>.985 else 1 if r>.546 else 2 if r>.192 else 3][2]
        pill(c,nm,145,748,30,h('241640'))
        if t>=CENT:
            a=cl(1-(t-CENT)/.28);c.set_source_rgba(1,1,.92,a);c.paint()
    else:
        q=t-POP;e=1-(1-cl(q/1.15))**2;y=HOV+900*(1-e)
        G=wt_(9,'grab');M=wt_(9,'miss.') if any(w[0].startswith('miss.') for w in W[9]) else EN[9]-.4
        rc=sm(t,G,G+.35)*(1-sm(t,M-.05,M+.22));still=cl(1-q/1.1)
        surface(c,t,0,1,y)
        fin=sm(t,M,DUR-.03)
        hero(c,HX+(62*rc)+ (6*math.sin(t*40)*rc*(t<M)),y+30*rc+4*math.sin(t*2.2)*(1-fin)*(e),1.45,(.2*rc),t*(1-0),still*.9,cl(still+.25+.6*rc+fin),reach=rc,look=(rc*1.0,(-.6 if q<1.1 else 0)*(1-rc)),up=-1)
        k=back(q*5)
        pill(c,'38:11',HX,330,120,h('241640'),h('fff04a'),k=k);text(c,'MINUTES TO CROSS THE PLANET',HX,480,46,o=12)
    if ST[4]-.05<=t<ST[5]-.1:pass
    caption(c,t)
def render(a,b,out):
    import subprocess,os
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-threads','1','-crf','17','-pix_fmt','yuv420p','tmp_'+out],stdin=subprocess.PIPE)
    for n in range(a,b):
        s=C.ImageSurface(C.FORMAT_RGB24,WW,HH);frame(C.Context(s),n/FPS);p.stdin.write(bytes(s.get_data()))
    p.stdin.close();assert p.wait()==0;os.rename('tmp_'+out,out)
if __name__=='__main__':
    if sys.argv[1]=='stills':
        from PIL import Image;import time
        ts=[float(x) for x in sys.argv[3:]];ims=[]
        for t in ts:
            s=C.ImageSurface(C.FORMAT_RGB24,WW,HH);t0=time.time();frame(C.Context(s),t);print(t,round(time.time()-t0,2))
            ims.append(Image.frombuffer('RGBA',(WW,HH),bytes(s.get_data()),'raw','BGRA',0,1).convert('RGB').resize((432,768)))
        w=min(5,len(ims));r=-(-len(ims)//w);S=Image.new('RGB',(432*w,768*r))
        for k,m in enumerate(ims):S.paste(m,(k%w*432,k//w*768))
        S.save(sys.argv[2],quality=88)
    else:render(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
