"""python3 say.py   reads script.txt in one flowing take -> voice.wav + voice.txt, keeping the take a speech checker understands best"""
from tts import *;import difflib,re,random
SID=8;SPEED=1.08      # voice C, chosen by the user on 28 December 2026. Do not change either.
T=' '.join(open('script.txt').read().split());n=lambda s:re.sub(r"[^a-z' ]",'',s.lower()).split()
s=supert();best=None
for i in range(4):
    a,sr=gen(s,T,sid=SID,num_steps=16+i*2,speed=SPEED,silence_scale=.5,extra={'lang':'en'});h=' '.join(w[0] for w in words(a,sr));r=difflib.SequenceMatcher(None,n(T),n(h)).ratio()
    print(round(r,3),round(len(a)/sr,1),'s');best=max(best or (0,),(r,i,a,sr,h),key=lambda x:x[0])
sf.write('voice.wav',best[2],best[3]);open('voice.txt','w').write(T);print('heard:',best[4])
