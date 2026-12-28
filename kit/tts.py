import sherpa_onnx as so,numpy as np,soundfile as sf,os
V=os.path.expanduser('~/vm/')
P=V+'sherpa-onnx-pocket-tts-2026-01-26/';S=V+'sherpa-onnx-supertonic-3-tts-int8-2026-05-11/';A=V+'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
def pocket():
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(pocket=so.OfflineTtsPocketModelConfig(P+'lm_flow.onnx',P+'lm_main.onnx',P+'encoder.onnx',P+'decoder.onnx',P+'text_conditioner.onnx',P+'vocab.json',P+'token_scores.json'),num_threads=2),max_num_sentences=20))
def supert():
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(S+'duration_predictor.int8.onnx',S+'text_encoder.int8.onnx',S+'vector_estimator.int8.onnx',S+'vocoder.int8.onnx',S+'tts.json',S+'unicode_indexer.bin',S+'voice.bin'),num_threads=2),max_num_sentences=20))
def gen(t,text,**k):
    c=so.GenerationConfig()
    for a,b in k.items():setattr(c,a,b)
    r=t.generate(text,c);return np.array(r.samples),r.sample_rate
_r=None
def words(a,sr):
    """[(word,start,end)] heard by a speech recogniser"""
    global _r
    if _r is None:_r=so.OfflineRecognizer.from_transducer(encoder=A+'encoder.int8.onnx',decoder=A+'decoder.int8.onnx',joiner=A+'joiner.int8.onnx',tokens=A+'tokens.txt',model_type='nemo_transducer',num_threads=2)
    s=_r.create_stream();s.accept_waveform(sr,np.concatenate([a,np.zeros(int(.4*sr))]).astype(np.float32));_r.decode_stream(s);R=s.result;W=[]
    for k,t in zip(R.tokens,R.timestamps):
        if k.startswith(' ') or k.startswith('▁') or not W:W.append([k.strip(' ▁'),t,t+.12])
        else:W[-1][0]+=k;W[-1][2]=t+.12
    return W
