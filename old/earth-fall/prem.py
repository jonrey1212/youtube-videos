import numpy as np
# PREM density polynomials (Dziewonski & Anderson 1981), x=r/6371, g/cc
L=[(0,1221.5,(13.0885,0,-8.8381,0)),(1221.5,3480,(12.5815,-1.2638,-3.6426,-5.5281)),(3480,5701,(7.9565,-6.4761,5.5283,-3.0807)),(5701,5771,(5.3197,-1.4836,0,0)),(5771,5971,(11.2494,-8.0298,0,0)),(5971,6151,(7.1089,-3.8045,0,0)),(6151,6346.6,(2.6910,.6924,0,0)),(6346.6,6356,(2.9,0,0,0)),(6356,6368,(2.6,0,0,0)),(6368,6371,(1.02,0,0,0))]
r=np.linspace(0,6371,63711);rho=np.zeros_like(r)
for a,b,c in L:
    m=(r>=a)&(r<=b);x=r[m]/6371;rho[m]=1000*(c[0]+c[1]*x+c[2]*x*x+c[3]*x**3)
R=r*1e3;dr=R[1];M=np.cumsum(4*np.pi*R**2*rho)*dr;g=np.where(R>0,6.674e-11*M/np.maximum(R,1)**2,0)
def a(z):return -np.sign(z)*np.interp(abs(z)/1e3,r,g)
z,v,t,dt=6.371e6,0,0,.05;T=[];lay={}
while True:
    v+=a(z)*dt;z+=v*dt;t+=dt;T.append((t,z,v))
    if v>=0:break
T=np.array(T);i=np.argmin(abs(T[:,1]))
print('mass',M[-1],'g',g[-1],'transit min',t/60,'centre min',T[i,0]/60,'v',T[i,2],'mph',-T[i,2]*2.23694)
for d in(35,2891,5150):
    k=np.argmin(abs((6371-d)*1e3-T[:i,1]));print(d,T[k,0]/60,-T[k,2]*2.23694)
np.save('traj.npy',T[::20])
