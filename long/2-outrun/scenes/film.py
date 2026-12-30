"""python3 film.py voice stills [times]  -> voice_s.jpg, 24 test frames (or the times you give)
   python3 film.py voice part K N         -> renders part K of N"""
import http.server,threading,sys,base64,subprocess,json,time
from playwright.sync_api import sync_playwright as P
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
V=1 if 'tall' in sys.argv else 0
def page(p,port,name):
    h=http.server.ThreadingHTTPServer(('127.0.0.1',port),Q);threading.Thread(target=h.serve_forever,daemon=True).start()
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox','--disable-background-networking']);g=b.new_page()
    g.on('console',lambda m:'GPU stall' in m.text or print('LOG',m.text[:400]));g.on('pageerror',lambda e:print('ERR',str(e)[:600]));g.goto(f'http://127.0.0.1:{port}/index.html?t={name}.json&v={V}');g.wait_for_function('window.READY',timeout=90000);return g
if __name__=='__main__':
    name,mode=sys.argv[1:3]
    with P() as p:
        g=page(p,8200+(int(sys.argv[3]) if mode=='part' else 9)+20*V+100*int(name.split('-')[0]),name);I=g.evaluate('INFO');json.dump(I,open(name+'_info.json','w'))
        if mode=='stills':
            print(I);ts=[float(x) for x in sys.argv[3:] if x!='tall'] or None;c=I['cuts'];ts=ts or [I['DUR']*(k+.5)/20 for k in range(20)]
            t0=time.time()
            for k,t in enumerate(ts):open(f'st{k:02d}.jpg','wb').write(base64.b64decode(g.evaluate(f'frame({t})').split(',')[1]))
            print((time.time()-t0)/len(ts),'s/frame');subprocess.run(f"ffmpeg -y -loglevel error -i st%02d.jpg -frames:v 1 -vf 'scale={300 if V else 480}:-1,tile={8 if V else 5}x{-(-len(ts)//(8 if V else 5))}' {name}_s.jpg; rm st*.jpg",shell=True)
        else:
            k,n=int(sys.argv[3]),int(sys.argv[4]);N=round(I['DUR']*24);a,b=N*k//n,N*(k+1)//n
            f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',f'{name}{"t" if V else ""}_{k}.mp4'],stdin=subprocess.PIPE)
            for i in range(a,b):f.stdin.write(base64.b64decode(g.evaluate(f'frame({i/24})').split(',')[1]))
            f.stdin.close();f.wait()
