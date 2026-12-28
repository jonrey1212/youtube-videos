from stick import *
import voice as Vc,soundfile as sf,subprocess
from scipy.signal import resample_poly
VS=[('af_heart','one'),('af_bella','two'),('am_michael','three'),('am_puck','four')]
L=["What if the Moon disappeared, right now?","First, the night gets very, very dark.","Then the tides shrink to about a third."]
sr=48000;tr=[];T0=[];t=.25
for v,n in VS:
    row=[]
    for l in [f"This is voice {n}."]+L:
        a,s=Vc.say(l,v);a=resample_poly(a,2,1);row.append((t,t+len(a)/sr,l));tr.append((t,a));t+=len(a)/sr+.28
    T0.append(row);t+=.35
DUR=t;au=np.zeros(int(DUR*sr))
for a,b in tr:i=int(a*sr);b=b[:len(au)-i];au[i:i+len(b)]+=b
R=np.random.default_rng(3);tt=np.arange(len(au))/sr;N=np.convolve(R.standard_normal(len(au)),np.ones(60)/60,'same')
au+=N*.05*(.6+.4*np.sin(tt*1.1))
def bell(f,d,g):
    q=np.arange(int(d*sr))/sr;return g*np.sin(2*np.pi*f*q)*np.exp(-q*4)
for r in T0:
    for f,o in((523,.0),(415,.12)):
        i=int((r[1][1]-.35+o)*sr);b=bell(f,1,.05);au[i:i+len(b)]+=b[:len(au)-i]
sf.write('demo.wav',np.stack([au,au],1),sr)
def crab(c,x,y,t,sd):
    for q in(-1,1):
        for k in range(3):rline(c,[(x+q*30,y+4),(x+q*(52+k*7),y-4+k*6),(x+q*(56+k*8),y+26)],t,sd+k,7)
        rline(c,[(x+q*34,y-12),(x+q*62,y-38-8*math.sin(t*11+q))],t,sd+7,8);rcirc(c,x+q*66,y-48-8*math.sin(t*11+q),15,t,RED,sd+8,7)
        rline(c,[(x+q*12,y-24),(x+q*12,y-44)],t,sd,6);rcirc(c,x+q*12,y-50,9,t,(1,1,1),sd,5);c.arc(x+q*12,y-49,3.5,0,2*pi);c.set_source_rgb(*LINE);c.fill()
    ell(c,x,y,46,30);fs(c,RED,8);rline(c,[(x-14,y+10),(x,y+3),(x+14,y+10)],t,sd,6)
def frame(c,t):
    n=max(k for k in range(4) if t>=T0[k][0][0]-.3) if t>.1 else 0;r=T0[n];gone=r[1][1]-.35;q=t-gone;dk=sm(t,gone,gone+.6);low=sm(t,r[3][0],r[3][0]+1.4)
    A,B=mix_('243a8f','0a0c22',dk),mix_('6f7be8','191d45',dk)
    g=C.LinearGradient(0,0,0,1250);g.add_color_stop_rgb(0,*A);g.add_color_stop_rgb(1,*B);c.set_source(g);c.paint()
    for x,y,rr,p in STARS:
        if y<1050:c.set_source_rgba(1,1,1,(.25+.6*dk)*(.6+.4*math.sin(t*3+p)));c.arc(x,y,rr*(1+.6*dk),0,2*pi);c.fill()
    if q<.25:
        k=1 if q<0 else max(0,1-q*4);
        for w in(230,190):c.arc(760,560,w*k,0,2*pi);c.set_source_rgba(1,1,.85,.1);c.fill()
        if k>.02:
            c.save();c.translate(760,560);c.scale(k,k);rcirc(c,0,0,140,t,h('fff3c4'),4,12)
            for x,y,rr in((-45,-40,26),(40,20,34),(-30,55,18),(55,-55,14)):rcirc(c,x,y,rr,t,h('ead9a0'),int(rr),7)
            c.restore()
    elif q<.8:
        for k in range(10):
            a=k*pi/5;d=60+q*230;rline(c,[(760+d*math.cos(a),560+d*math.sin(a)),(760+(d+45)*math.cos(a),560+(d+45)*math.sin(a))],t,k,11,h('fff3c4'))
    sea=1010+95*low;P=[(-30,sea+(22-15*low)*math.sin(k*.9+t*2.4)) for k in range(1)]
    c.move_to(-30,HH);[c.line_to(-30+k*40,sea+(24-17*low)*math.sin(k*.8+t*2.6)) for k in range(30)];c.line_to(WW+40,HH);c.close_path();fs(c,mix_('2f8fe0','123a6e',dk),11)
    sand=[(-30,1390),(180,1330),(420,1235),(700,1180),(900,1165),(WW+40,1150),(WW+40,HH+30),(-30,HH+30)];rshape(c,sand,t,mix_('ffd98a','8a7690',dk),3,11,2)
    # wet sand line, crabs
    if low>.3:
        for k,(x,y) in enumerate(((250,1345),(455,1262))):crab(c,x,y+40*(1-low),t,40+k*9)
    f,p=('happy','wave') if t<r[1][0] else ('smile','stand') if q<0 else ('shocked','panic') if q<1.5 else ('scared','shrug') if t<r[3][0] else ('smug','point')
    stick(c,800,1068,1.18,p,f,t,look=(-.2,-1) if q<1.5 and t>r[1][0] else (-1,.3) if low>.2 else (0,0),flip=p=='point')
    pill(c,f'VOICE {n+1}',HX,250,84,h('ff4d5e'),k=back((t-r[0][0]+.3)*4))
    for a,b,l in r[1:]:
        if a-.03<=t<b+.2:
            w=l.split();wt=np.cumsum([0]+[len(x)+2 for x in w]);wt=a+(b-a)*wt/wt[-1];i=max(0,int(np.searchsorted(wt,t))-1);g0=i//3*3;ch=w[g0:g0+3]
            c.select_font_face('Anton',0,0);c.set_font_size(104);S_=[x.upper().strip('.,') for x in ch];wd=[c.text_extents(x)[4] for x in S_];x=HX-(sum(wd)+24*(len(wd)-1))/2
            for k,(x_,d) in enumerate(zip(S_,wd)):text(c,x_,x,1590,104,h('ffe14a') if g0+k==i else (1,1,1),al=0,o=26);x+=d+24
def mix_(a,b,k):return mix(h(a),h(b),k)
if __name__=='__main__':
    print(DUR,[round(r[0][0],1) for r in T0])
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','30','-i','-','-i','demo.wav','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart','stick-figure-voice-test.mp4'],stdin=subprocess.PIPE)
    for n in range(int(DUR*30)):
        s=C.ImageSurface(C.FORMAT_RGB24,WW,HH);frame(C.Context(s),n/30);p.stdin.write(bytes(s.get_data()))
    p.stdin.close();print(p.wait())
    subprocess.run('ffmpeg -y -loglevel error -i stick-figure-voice-test.mp4 -vf "fps=1.4,scale=216:-1,tile=10x2" -frames:v 1 d.jpg; ffmpeg -hide_banner -i demo.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2',shell=True)
