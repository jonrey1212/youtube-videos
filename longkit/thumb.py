import re
src=open('film.py').read().split("if __name__")[0]
import sys;sys.argv=['x','T-thumb','x'];exec(src)
with P() as p:
    g=page(p,8990,'T-thumb');open('th.jpg','wb').write(base64.b64decode(g.evaluate('frame(.5,.97)').split(',')[1]))
from PIL import Image,ImageDraw,ImageFont
im=Image.open('th.jpg').convert('RGB').resize((1920,1080));d=ImageDraw.Draw(im);f=subprocess.run("fc-list | grep -i 'InterDisplay-Black\\|Inter Display Black\\|InterDisplay.*Black' | head -1 | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.strip();print(f)
def tx(x,y,t,s,c,a='la',w=22):d.text((x,y),t,font=ImageFont.truetype(f,s),fill=c,anchor=a,stroke_width=w,stroke_fill='#0d0a18')
tx(70,1030,'<1 SEC',200,'#ffffff','ls');tx(1850,1030,'15 SEC',200,'#ffd83a','rs')
im.resize((1280,720),Image.LANCZOS).save('thumb.jpg',quality=92)
