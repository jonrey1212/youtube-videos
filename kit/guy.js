// The stick figure, drawn on a canvas so he can stand inside 3D rooms
const INK='#15121f',P=Math.PI*2;export const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k,ease=(x,a=0,b=1)=>{x=cl((x-a)/(b-a));return x*x*x*(x*(6*x-15)+10)},spring=(q,f=13,d=6.5)=>q<=0?0:1-Math.exp(-d*q)*Math.cos(f*q);
function ik(a,b,l1,l2,s){let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1,m=Math.min(d,(l1+l2)*.999),k=(l1*l1-l2*l2+m*m)/(2*m),q=Math.sqrt(Math.max(0,l1*l1-k*k));dx/=d;dy/=d;return[[a[0]+dx*k-dy*q*s,a[1]+dy*k+dx*q*s],[a[0]+dx*m,a[1]+dy*m]]}
export function drawGuy(c,o={}){
 const p=Object.assign({lh:[-52,-10],rh:[52,-10],lf:[-26,122],rf:[26,122],look:[0,0],tilt:0,lean:0,sq:1,lid:0,wide:0,brow:[0,0],mouth:[0,1,.6],hair:0,legs:true,tired:0,hood:['#19b7ae','#0d8a88','#4fdcd2'],prop:null,rot:0,hat:null,hairOff:0,pants:null},o);
 c.save();c.rotate(p.rot);c.scale(1/Math.sqrt(p.sq),p.sq);c.lineCap=c.lineJoin='round';
 const sh=[p.lean*46,-92],hd=[p.lean*74+p.tilt*26,-182+p.tired*7],E=(x,y,a,b,f,s,w)=>{c.beginPath();c.ellipse(x,y,Math.max(a,.1),Math.max(b,.1),0,0,P);if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=w;c.stroke()}};
 const limb=(a,b,l1,l2,s,sl)=>{const[j,e]=ik(a,b,l1,l2,s);const L=(w,col,q)=>{c.beginPath();c.moveTo(...a);if(q){c.lineTo(lerp(a[0],j[0],.92),lerp(a[1],j[1],.92));c.lineTo(lerp(j[0],e[0],.62),lerp(j[1],e[1],.62))}else c.bezierCurveTo(lerp(a[0],j[0],.75),lerp(a[1],j[1],.75),lerp(e[0],j[0],.75),lerp(e[1],j[1],.75),...e);c.lineWidth=w;c.strokeStyle=col;c.stroke()};
  if(sl){L(40,INK,1);L(25,sl[0],1);c.save();c.translate(-4,-3);L(6,sl[2],1);c.restore()}else{L(35,INK);L(20,p.pants||'#2d3350');c.save();c.translate(-3,0);L(5,p.pants?'rgba(255,255,255,.18)':'#4a5480');c.restore()}return e};
 if(p.legs)for(const[f,h,s]of[[p.lf,[-15,2],1],[p.rf,[15,2],-1]]){const e=limb(h,f,64,66,s),d=s>0?-1:1;c.beginPath();c.moveTo(e[0]-d*17,e[1]+13);c.bezierCurveTo(e[0]-d*20,e[1]-17,e[0]+d*12,e[1]-17,e[0]+d*20,e[1]-5);c.bezierCurveTo(e[0]+d*42,e[1]-3,e[0]+d*43,e[1]+13,e[0]+d*39,e[1]+13);c.closePath();c.fillStyle='#f4efe6';c.fill();c.strokeStyle=INK;c.lineWidth=8;c.stroke()}
 const hand=(q)=>E(q[0],q[1],17,16,'#fff4e6',INK,8);
 const le=limb([sh[0]-29,sh[1]+16],p.lh,56,56,1,[p.hood[1],0,p.hood[0]]);
 c.beginPath();c.moveTo(sh[0]-33,sh[1]);c.bezierCurveTo(sh[0]-49,-40,-41,-10,-39,14);c.bezierCurveTo(-14,23,14,23,39,14);c.bezierCurveTo(41,-10,sh[0]+49,-40,sh[0]+33,sh[1]);c.bezierCurveTo(sh[0]+16,sh[1]-17,sh[0]-16,sh[1]-17,sh[0]-33,sh[1]);c.closePath();const g=c.createLinearGradient(-45,0,45,0);g.addColorStop(0,p.hood[2]);g.addColorStop(.3,p.hood[0]);g.addColorStop(1,p.hood[1]);c.fillStyle=g;c.fill();c.strokeStyle=INK;c.lineWidth=9;c.stroke();
 c.beginPath();c.moveTo(-22,-22);c.bezierCurveTo(-8,-32,8,-32,22,-22);c.lineTo(27,4);c.lineTo(-27,4);c.closePath();c.fillStyle=p.hood[1];c.fill();
 E(sh[0],sh[1]-2,39,19,p.hood[1],INK,9);for(const q of[-1,1]){c.beginPath();c.moveTo(sh[0]+q*11,sh[1]+14);c.lineTo(sh[0]+q*12,sh[1]+42);c.strokeStyle='#eafffd';c.lineWidth=5;c.stroke()}
 c.save();c.translate(...hd);c.rotate(p.tilt*.32+p.lean*.1);
 if(p.back)p.back(c);if(!p.hairOff)[[-.6,30,-26],[-.25,44,-12],[.08,48,2],[.42,40,15],[.75,28,28]].forEach(([a,l,x])=>{a+=p.hair*.5;c.beginPath();c.moveTo(x-9,-58);c.quadraticCurveTo(x+l*Math.sin(a)*.5-6,-62-l*.5,x+l*Math.sin(a)*1.25,-60-l*Math.cos(a));c.quadraticCurveTo(x+l*Math.sin(a)*.5+10,-62-l*.4,x+11,-56);c.closePath();c.fillStyle='#2a1d33';c.fill();c.strokeStyle=INK;c.lineWidth=6;c.stroke()});
 const hg=c.createRadialGradient(-22,-26,10,0,0,84);hg.addColorStop(0,'#ffffff');hg.addColorStop(.6,'#fff3e2');hg.addColorStop(1,'#d9bfc4');E(0,0,73,69,hg,INK,9);
 const lx=p.look[0]*21,ly=p.look[1]*15;
 for(const q of[-1,1]){const ex=q*25*(1-.12*Math.abs(p.look[0]))+lx,ey=-4+ly,R=15+8*p.wide;
  if(p.tired>.05){c.globalAlpha=p.tired*.55;E(ex,ey+R*.9+3,R+3,8,'#8c6a9c');c.globalAlpha=1;c.beginPath();c.moveTo(ex-12,ey+R+9);c.quadraticCurveTo(ex,ey+R+16,ex+12,ey+R+9);c.strokeStyle=`rgba(90,60,110,${p.tired*.8})`;c.lineWidth=4;c.stroke()}
  if(p.wide>.3){E(ex,ey,R,R*1.12,'#fff',INK,7);if(p.tired>.4)for(const a of[.4,2.6,3.5]){c.beginPath();c.moveTo(ex+R*.88*Math.cos(a),ey+R*Math.sin(a));c.lineTo(ex+R*.5*Math.cos(a+.2),ey+R*.55*Math.sin(a+.2));c.strokeStyle='#e2506a';c.lineWidth=2.6;c.stroke()}const pr=lerp(8.5,5,cl((p.wide-.7)/.3));E(ex+p.look[0]*6,ey+p.look[1]*6,pr,pr*1.1,INK);E(ex+p.look[0]*6+2.5,ey+p.look[1]*6-3,2.4,2.4,'#fff')}
  else{E(ex,ey,10.5,15.5,INK);E(ex+3.6,ey-5.5,3.7,4,'#fff')}
  if(p.lid>.02){const T=p.wide>.3?R:16,hh=(p.wide>.3?R*1.12:17)+4;c.save();c.beginPath();c.rect(ex-T-6,ey-hh-1,2*T+12,2*hh*p.lid);c.clip();E(ex,ey,T+2,hh,'#e9d0cf');c.restore();const y=ey-hh+2*hh*p.lid,xw=(T+3)*Math.sqrt(Math.max(.05,1-((y-ey)/hh)**2));c.beginPath();c.moveTo(ex-xw,y);c.lineTo(ex+xw,y);c.strokeStyle=INK;c.lineWidth=7;c.stroke()}
  const by=ey-29-8*p.wide-p.brow[0];c.beginPath();c.moveTo(ex-q*14,by+p.brow[1]*6);c.quadraticCurveTo(ex,by-6,ex+q*15,by-p.brow[1]*7+2);c.strokeStyle='#2a1d33';c.lineWidth=9;c.stroke()}
 let[mo,wd,cv]=p.mouth,mx=lx*1.05,my=31+ly*.9;wd*=17;c.strokeStyle=INK;
 if(mo<.08){c.beginPath();c.moveTo(mx-wd,my-cv*3);c.quadraticCurveTo(mx,my+cv*13,mx+wd,my-cv*3);c.lineWidth=7;c.stroke()}
 else{const t=my-4-cv*3,path=()=>{c.beginPath();c.moveTo(mx-wd,t);c.quadraticCurveTo(mx,t+cv*6,mx+wd,t);c.bezierCurveTo(mx+wd,t+30*mo+cv*4,mx-wd,t+30*mo+cv*4,mx-wd,t);c.closePath()};path();c.fillStyle='#5c1230';c.fill();c.save();path();c.clip();E(mx,t+30*mo+2,wd*.75,12*mo+3,'#ff7a86');if(p.teeth){c.fillStyle='#fff';c.fillRect(mx-wd,t-2,2*wd,9)}c.restore();path();c.lineWidth=6.5;c.stroke()}
 if(p.hat)p.hat(c);c.restore();
 if(p.prop&&p.propBehind)p.prop(c,le,null);
 const re=limb([sh[0]+29,sh[1]+16],p.rh,56,56,-1,p.hood);if(p.prop&&!p.propBehind)p.prop(c,le,re);hand(le);hand(re);c.restore()}
