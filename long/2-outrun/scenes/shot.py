import sys,base64
from film import page,P
with P() as p:
    g=page(p,8990,sys.argv[1]);open('t.jpg','wb').write(base64.b64decode(g.evaluate(f'frame({sys.argv[2]},.98)').split(',')[1]))
