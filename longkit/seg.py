# python3 seg.py NAME FROM TO: renders only frames FROM..TO of a tall video to seg.mp4, to repair one shot
import sys,base64,subprocess;sys.argv=[sys.argv[0],*sys.argv[1:],'tall']
import film;from playwright.sync_api import sync_playwright as P
n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
with P() as p:
    g=film.page(p,9655,n);f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','seg.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b):f.stdin.write(base64.b64decode(g.evaluate(f'frame({i/24})').split(',')[1]))
    f.stdin.close();f.wait()
