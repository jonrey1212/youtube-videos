"""Clears the muffle off the voice: less boxiness, more consonant detail, softened S sounds, even level. No pitch processing."""
import numpy as np
from scipy.signal import sosfiltfilt,butter
from scipy.ndimage import minimum_filter1d
def _pk(f,g,q,sr):
    A=10**(g/80);w=2*np.pi*f/sr;al=np.sin(w)/(2*q);c=np.cos(w);b=np.array([1+al*A,-2*c,1-al*A]);a=np.array([1+al/A,-2*c,1-al/A]);return np.r_[b/a[0],1,a[1:]/a[0]][None]
def _hs(f,g,sr):
    A=10**(g/80);w=2*np.pi*f/sr;c=np.cos(w);s=np.sin(w)/2*np.sqrt(2)*2*np.sqrt(A);b=A*np.array([(A+1)+(A-1)*c+s,-2*((A-1)+(A+1)*c),(A+1)+(A-1)*c-s]);a=np.array([(A+1)-(A-1)*c+s,2*((A-1)-(A+1)*c),(A+1)-(A-1)*c-s]);return np.r_[b/a[0],1,a[1:]/a[0]][None]
def _env(x,sr,ms):
    k=max(1,int(sr*ms/1000));w=np.hanning(k+2)[1:-1];return np.sqrt(np.maximum(1e-12,np.convolve(x**2,w/w.sum(),'same')))
def clear(a,sr):
    # gains are halved inside because sosfiltfilt runs each filter twice (and leaves the phase untouched)
    y=sosfiltfilt(butter(2,75,'high',fs=sr,output='sos'),a)
    for s in(_pk(330,-3.5,.9,sr),_pk(3200,2.5,.8,sr),_hs(5500,5.5,sr)):y=sosfiltfilt(s,y)
    y/=np.sqrt(np.mean(y[abs(y)>.02]**2))*1.0;y*=.15
    h=sosfiltfilt(butter(4,[5000,10500],'band',fs=sr,output='sos'),y);e=_env(h,sr,12);th=np.percentile(e,93);y=y-h*(1-np.minimum(1,(th/e)**.6))
    e=_env(y,sr,60);r=np.sqrt(np.mean(y[abs(y)>.02]**2));g=np.where(e>r,(r/e)**.35,1);g*=np.clip(e/(r*.06),.35,1);y=y*np.convolve(g,np.ones(int(sr*.02))/int(sr*.02),'same')
    # look-ahead limiter: turns loud syllables down smoothly instead of clipping them
    for _ in range(2):
        r=np.sqrt(np.mean(y[abs(y)>.02]**2));k=int(sr*.006)|1;g=minimum_filter1d(np.minimum(1,r*2.9/np.maximum(1e-9,abs(y))),k);w=np.hanning(k+2)[1:-1];y=y*np.convolve(np.pad(g,k//2,'edge'),w/w.sum(),'valid')
    return y/np.max(np.abs(y))*.9
