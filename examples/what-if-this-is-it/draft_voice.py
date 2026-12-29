# draft only: one take per beat so the pauses land; joins them into draft.wav
from tts import *;from clear import clear;import re,difflib
P=[("What if this is it?",.45),("You sit in your car before work, because you can't make yourself go in.",.4),("You get home. You scroll till two.",.22),("You watch strangers live the life you said you'd have by now.",.45),("Tomorrow, you say.",.3),("You've been saying that shit for three years.",.5),("And you're not lazy.",.35),("You're scared.",.45),("Scared you'll give it everything, and it still won't be enough.",.35),("So you don't try, and you call it bad timing.",.95),("Fuck that.",.6),("Remember every day you thought would break you?",.4),("You're still here.",.65),("So start.",.4),("Start tired.",.28),("Start broke.",.28),("Start bad.",.4),("Nobody's going to clap.",.35),("Do it anyway.",.6),("Because one year from now, you're sitting in that same parking lot.",.6),("Or you're driving right the fuck past it.",.1)]
s=supert();n=lambda x:re.sub(r"[^a-z']",'',x.lower());out=[]
for T,p in P:
    best=None
    for i in range(5):
        a,sr=gen(s,T,sid=5,num_steps=32,speed=1.0,silence_scale=.5,extra={'lang':'en'});a=a.astype(float);W=words(a,sr)
        r=difflib.SequenceMatcher(None,[n(x) for x in T.split()],[n(w[0]) for w in W]).ratio()
        # prefer correct words, then slower, weightier reads
        sc=r*10+min(len(a)/sr/len(T.split()),.45)*2
        if best is None or sc>best[0]:best=(sc,a,' '.join(w[0] for w in W))
    a=best[1];k=np.where(abs(a)>.012)[0];a=a[max(0,k[0]-int(.04*sr)):k[-1]+int(.09*sr)];f=int(.01*sr);a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f)
    a=a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.12;print(round(len(a)/sr,2),best[2],flush=True);out+= [a,np.zeros(int(p*sr))]
a=clear(np.concatenate(out),sr);sf.write('draft.wav',a,sr);print(len(a)/sr)
