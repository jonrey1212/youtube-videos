import re,glob,sys,espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path());EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer.backend import EspeakBackend
B=EspeakBackend('en-us',with_stress=True,tie='^');import os
d=os.path.expanduser('~/vm/kokoro-multi-lang-v1_0/');have={l.split(' ',1)[0] for l in open(d+'lexicon-us-en.txt')};tok={l.rsplit(' ',1)[0] for l in open(d+'tokens.txt',encoding='utf8')}
M=[('ʔˌn̩','tn'),('a^ɪ','I'),('a^ʊ','W'),('d^ʒ','ʤ'),('e^ɪ','A'),('t^ʃ','ʧ'),('ɔ^ɪ','Y'),('o^ʊ','O'),('ə^l','ᵊl'),('ɜːɹ','ɜɹ'),('ɜː','ɜɹ'),('ɚ','əɹ'),('ɪə','iə'),('ː',''),('^',''),('r','ɹ'),('x','k'),('ç','k'),('ɐ','ə'),('ɬ','l'),('̩','')]
ws=sorted({w.lower() for f in glob.glob(sys.argv[1]) for w in re.findall(r"[A-Za-z']+",open(f).read())});out=[]
for w in ws:
    if w in have:continue
    p=B.phonemize([w],strip=True)[0]
    for a,b in M:p=p.replace(a,b)
    bad=[c for c in p if c not in tok];p=[c for c in p if c in tok];out.append(w+' '+' '.join(p));print(w,''.join(p),bad)
open('extra.txt','w').write('\n'.join(out)+'\n')
