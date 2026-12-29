from tts import *;from clear import clear;import sys,time,parselmouth as pm,difflib,re
K=V+'kokoro-multi-lang-v1_0/'
def koko():
    m=so.OfflineTtsKokoroModelConfig(model=K+'model.onnx',voices=K+'voices.bin',tokens=K+'tokens.txt',data_dir=K+'espeak-ng-data',dict_dir=K+'dict',lexicon="lex_all.txt",lang='en-us')
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=m,num_threads=2),max_num_sentences=1))
if __name__=='__main__':
    s=koko();print(s.num_speakers,s.sample_rate)
    T="What if you went to the prettiest planet? That's Venus. It's eight hundred and seventy degrees. Everywhere. Even at night. You didn't even get the chair open. The sandwich is fine. The sandwich is now a grilled cheese."
    ref,rs=sf.read('/home/claude/youtube-videos/voices/2-venus.wav');ref=ref if ref.ndim==1 else ref.mean(1)
    def st(a,sr):
        S=pm.Sound(a.astype(float),sr);f=S.to_pitch(None,60,400).selected_array['frequency'];f=f[f>0];h=S.to_harmonicity();h=h.values[h.values>-100].mean()
        X=np.abs(np.fft.rfft(a))**2;q=np.fft.rfftfreq(len(a),1/sr);return 'median %.0f Hz spread %.1f st HNR %.1f bright %.3f'%(np.median(f),np.std(12*np.log2(f/np.median(f))),h,X[(q>3000)].sum()/X.sum())
    print('REF',st(ref,rs),len(ref)/rs)
    for i,nm in {11:'am_adam',12:'am_echo',13:'am_eric',14:'am_fenrir',15:'am_liam',16:'am_michael',17:'am_onyx',18:'am_puck',26:'bm_george',27:'bm_lewis'}.items():
        t=time.time();r=s.generate(T,sid=i,speed=1.0);a=np.array(r.samples);W=words(a,r.sample_rate);n=lambda x:re.sub('[^a-z]','',x.lower())
        print(nm,'%.1fs gen %.0fs'%(len(a)/r.sample_rate,time.time()-t),st(a,r.sample_rate),'match %.2f'%difflib.SequenceMatcher(None,[n(x) for x in T.split()],[n(w[0]) for w in W]).ratio())
