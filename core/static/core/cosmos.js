(function(){const c=document.getElementById('cosmos'),x=c.getContext('2d'),R=Math.random;let W,H,mx=0,my=0,sh=null,raf;
function rs(){W=c.width=c.offsetWidth;H=c.height=c.offsetHeight}rs();addEventListener('resize',rs);
c.parentNode.addEventListener('mousemove',e=>{mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5});
const st=Array.from({length:220},()=>({x:R(),y:R(),r:R()*1.5+.3,s:R()*2+.5,p:R()*6})),
lv=Array.from({length:18},()=>({x:R(),y:R(),s:R()*.04+.02,a:R()*6,z:R()*9+5})),
P=[{d:.1,r:6,v:.9,c:'#ffb74d'},{d:.16,r:10,v:.6,c:'#ef6c6c'},{d:.23,r:9,v:.42,c:'#4fc3f7',earth:1},{d:.31,r:15,v:.27,c:'#c9a26b',ring:1},{d:.39,r:10,v:.16,c:'#9fa8da'}];
function draw(ms){const t=ms/1000,cx=W*(W<800?.5:.72)-mx*30,cy=H*.52-my*20;x.clearRect(0,0,W,H);
let g=x.createRadialGradient(cx,cy,10,cx,cy,W*.6);g.addColorStop(0,'#1b3a5c');g.addColorStop(.5,'#0a1330');g.addColorStop(1,'#03060f');x.fillStyle=g;x.fillRect(0,0,W,H);
st.forEach(s=>{x.globalAlpha=.4+.6*Math.abs(Math.sin(t*s.s+s.p));x.fillStyle='#fff';x.beginPath();x.arc(s.x*W-mx*14*s.r,s.y*H-my*10*s.r,s.r,0,7);x.fill()});x.globalAlpha=1;
g=x.createRadialGradient(cx,cy,2,cx,cy,60);g.addColorStop(0,'#fff6c2');g.addColorStop(.35,'#ffb300');g.addColorStop(1,'#ff6f0000');x.fillStyle=g;x.beginPath();x.arc(cx,cy,60,0,7);x.fill();
P.forEach(p=>{const rx=p.d*W*1.2,ry=rx*.3,q=-.2;x.strokeStyle='#ffffff18';x.beginPath();x.ellipse(cx,cy,rx,ry,q,0,7);x.stroke();
const a=t*p.v,px=cx+Math.cos(a)*rx*Math.cos(q)-Math.sin(a)*ry*Math.sin(q),py=cy+Math.cos(a)*rx*Math.sin(q)+Math.sin(a)*ry*Math.cos(q);
if(p.ring){x.strokeStyle='#e8d3a0aa';x.lineWidth=2;x.beginPath();x.ellipse(px,py,p.r*1.9,p.r*.5,-.3,0,7);x.stroke();x.lineWidth=1}
x.fillStyle=p.c;x.shadowColor=p.c;x.shadowBlur=12;x.beginPath();x.arc(px,py,p.r,0,7);x.fill();x.shadowBlur=0;
if(p.earth){x.fillStyle='#43a047';x.beginPath();x.arc(px-2,py-1,p.r*.45,0,7);x.fill();x.fillStyle='#ddd';x.beginPath();x.arc(px+Math.cos(t*3)*(p.r+8),py+Math.sin(t*3)*(p.r+8)*.6,2.5,0,7);x.fill()}});
lv.forEach(l=>{l.y+=l.s/60;l.x+=Math.sin(t+l.a)*.0006;if(l.y>1.05){l.y=-.05;l.x=R()}x.save();x.translate(l.x*W,l.y*H);x.rotate(Math.sin(t*1.3+l.a));x.fillStyle='#43d17a99';x.beginPath();x.ellipse(0,0,l.z,l.z/2.4,0,0,7);x.fill();x.restore()});
if(!sh&&R()<.008)sh={x:R()*W*.6,y:R()*H*.4,l:0};if(sh){sh.l+=9;sh.x+=7;sh.y+=3.5;x.strokeStyle='#fff';x.beginPath();x.moveTo(sh.x,sh.y);x.lineTo(sh.x-45,sh.y-22);x.stroke();if(sh.l>260)sh=null}
raf=requestAnimationFrame(draw)}
if(matchMedia('(prefers-reduced-motion: reduce)').matches){draw(0);cancelAnimationFrame(raf)}else raf=requestAnimationFrame(draw)})();
