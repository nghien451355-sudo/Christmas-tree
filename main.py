import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Cây thông Noel 3D", page_icon="🎄", layout="wide")
st.markdown("<h1 style='text-align:center;color:#eafffb'>🎄 Cây thông Noel</h1><p style='text-align:center;color:#a8c9c5'>Kéo chuột để xoay · Cuộn để phóng to/thu nhỏ · Nhấn R để bắt đầu lại</p>", unsafe_allow_html=True)

html = r'''<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<style>
*{box-sizing:border-box}html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#020609;font-family:Arial,sans-serif}canvas{display:block;width:100%;height:760px;cursor:grab}canvas.drag{cursor:grabbing}.hint{position:absolute;right:14px;top:12px;color:#b9d8d5;font-size:12px;background:#061319bb;padding:7px 10px;border:1px solid #23434a;border-radius:10px;pointer-events:none}
</style></head><body><div class="hint">Kéo để xoay · Cuộn để zoom · R: đặt lại</div><canvas id="c"></canvas>
<script>
(()=>{
const canvas=document.getElementById('c'),ctx=canvas.getContext('2d');
const BASE_W=1200,BASE_H=760,TR_H=420,TR_R=172,TURNS=5.4,STRANDS=3,STRAND_DOTS=640,TIERS=7,FUZZ_DOTS=4000,GROUND_DOTS=2200,RING_COUNT=16;
const WHITE=[[255,255,255],[238,252,255],[206,244,252],[176,232,247],[146,212,240]];
const TEAL=[[188,255,246],[140,256,236],[96,226,216],[60,196,192],[36,152,156]];
const BG='#020609';let W=1200,H=760,cx=600,cy=380,K=1,yaw=0,pitch=-.32,zoom=1,t=0,last=0,drag=false,lx=0,ly=0;
let points=[],stars=[],sky=[],starShape=[];
const rand=(a,b)=>a+Math.random()*(b-a),choice=(a)=>a[Math.floor(Math.random()*a.length)],weighted=(arr,weights)=>{let x=Math.random()*weights.reduce((a,b)=>a+b,0);for(let i=0;i<arr.length;i++){x-=weights[i];if(x<=0)return arr[i]}return arr[arr.length-1]};
function add(x,y,z,size,color,app,dur){points.push({x,y,z,size,color,app,dur,r:Math.hypot(x,z),th:Math.atan2(z,x)})}
function build(){points=[];
 for(let sd=0;sd<STRANDS;sd++){let ao=sd*2*Math.PI/STRANDS;for(let i=0;i<STRAND_DOTS;i++){let f=i/(STRAND_DOTS-1),br=TR_R*Math.pow(1-f,1.05),r=br*(1+.14*Math.sin(f*TURNS*TIERS*.9)),th=f*TURNS*2*Math.PI+ao,app=.45+rand(0,.55),dur=1.75*rand(.85,1.15);add(Math.cos(th)*r*.9,f*TR_H,Math.sin(th)*r,2.1,weighted(WHITE.slice(0,3),[.42,.34,.24]),app,dur);add(Math.cos(th)*r*.9,f*TR_H,Math.sin(th)*r*.9,1.7,weighted(WHITE.slice(1,4),[.4,.36,.24]),app,dur)}}
 for(let i=0;i<FUZZ_DOTS;i++){let f=Math.pow(Math.random(),.8),br=TR_R*Math.pow(1-f,1.05),r=br*rand(.55,1.02),a=rand(0,Math.PI*2);add(Math.cos(a)*r,f*TR_H,Math.sin(a)*r,choice([1.2,1.6]),weighted(WHITE.slice(1,4),[.4,.38,.22]),.45+rand(0,.7),1.75*rand(.85,1.2))}
 for(let i=0;i<GROUND_DOTS;i++){let a=rand(0,Math.PI*2),r=Math.pow(Math.random(),.45)*TR_R*3.6;add(Math.cos(a)*r,-2,Math.sin(a)*r,choice([1.2,1.6]),weighted(TEAL,[.3,.3,.2,.12,.08]),.15+r/(TR_R*3.6)*.65,1)}
 for(let ring=0;ring<RING_COUNT;ring++){let r=TR_R*(.55+ring*.21),n=Math.floor(110+ring*34),app=.18+r/(TR_R*3.6)*.7;for(let i=0;i<n;i++){let a=i/n*Math.PI*2+ring*.42,j=rand(-1.5,1.5);add(Math.cos(a)*(r+j),-2,Math.sin(a)*(r+j),choice([1.2,1.6]),weighted(TEAL.slice(0,4),[.32,.3,.24,.14]),app+rand(-.06,.06),1.15)}}
 stars=Array.from({length:210},()=>({x:Math.random(),y:Math.random()*.92,r:Math.random()<.14?choice([2,3]):choice([1,1,2]),a:rand(60,255)}));
 let poly=[];for(let i=0;i<10;i++){let a=-Math.PI/2+i*Math.PI/5,r=i%2?0.42:1;poly.push([Math.cos(a)*r,-Math.sin(a)*r])}starShape=[];for(let i=0;i<10;i++){let a=poly[i],b=poly[(i+1)%10];for(let k=0;k<9;k++){let q=k/9;starShape.push([a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q])}}for(let n=0;n<260;){let x=rand(-.95,.95),y=rand(-.95,.95),hit=0;for(let j=0;j<10;j++){let a=poly[j],b=poly[(j+1)%10];if((a[1]>y)!=(b[1]>y)&&x<a[0]+(y-a[1])/(b[1]-a[1]+1e-9)*(b[0]-a[0]))hit++}if(hit%2) {starShape.push([x,y]);n++}}
}
function resize(){let dpr=Math.min(devicePixelRatio||1,1.6),rect=canvas.getBoundingClientRect();W=rect.width;H=rect.height;canvas.width=Math.round(W*dpr);canvas.height=Math.round(H*dpr);ctx.setTransform(dpr,0,0,dpr,0,0);cx=W/2;cy=H*.5;K=(H*.60)/TR_H}window.addEventListener('resize',resize);resize();build();
function proj(x,y,z){let cyw=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch),x1=x*cyw+z*sy,z1=-x*sy+z*cyw,y2=y*cp-z1*sp,z2=y*sp+z1*cp,cam=2.6*TR_H+z2;if(cam<40)return null;let s=2.6*TR_H/cam,dep=Math.max(0,Math.min(1,.5-z2/(2.7*TR_R)));return [cx+x1*K*zoom*s,cy-(y2-TR_H*.42)*K*zoom*s,s,dep]}
function draw(now){let dt=Math.min((now-last)/1000||0,.05);last=now;t+=dt;yaw+=dt*Math.min(1,t/2);if(t<3)pitch=-.32+.20*(t/3);
 ctx.fillStyle=BG;ctx.fillRect(0,0,W,H);
 for(let s of stars){ctx.globalAlpha=(s.a/255)*Math.min(1,t/.9);ctx.fillStyle='#fff';ctx.fillRect(s.x*W,s.y*H,s.r,s.r)}ctx.globalAlpha=1;
 let buckets=Array.from({length:40},()=>[]);
 for(let p of points){if(t<p.app)continue;let u=(t-p.app)/p.dur,qx,qy,qz,fresh;if(u>=1){qx=p.x;qy=p.y;qz=p.z;fresh=1-Math.min(1,(t-p.app-p.dur)/.35)}else{let e=1-Math.pow(1-u,2.4),r=20+(p.r-20)*e,th=p.th-(1-e)*2;qx=Math.cos(th)*r;qy=-4+(p.y+4)*e;qz=Math.sin(th)*r;fresh=1}let pp=proj(qx,qy,qz);if(!pp)continue;let [px,py,sc,dep]=pp,pulse=0;if(t>3.5&&t<5) pulse=1.3*Math.exp(-Math.pow((t-3.5)*620-(TR_H-p.y),2)/(2*68*68));let br=(.42+.85*dep)*(1+pulse),c=p.color.map(v=>Math.min(255,Math.floor((v+255*fresh*.6)*br))),size=Math.max(1,p.size*(.6+.8*dep)*sc),bi=Math.max(0,Math.min(39,Math.floor((1-dep)*39)));buckets[bi].push([px,py,size,c])}
 for(let b of buckets){for(let p of b){ctx.fillStyle=`rgb(${p[3][0]},${p[3][1]},${p[3][2]})`;ctx.fillRect(p[0],p[1],p[2],p[2])}}
 let tipY=TR_H+24,tipX=cx,tipP=proj(0,tipY,0),tipSy=tipP?tipP[1]:cy-TR_H*K;
 // meteor streak
 if(t>2.3&&t<3.5){let pr=(t-2.3)/1.2,e=Math.pow(pr,1.35),sx=cx-.58*W,sy=tipSy-.10*H;for(let j=0;j<48;j++){let ep=Math.max(0,e-j*.011),x=sx+(tipX-sx)*ep,y=sy+(tipSy-sy)*ep,k=1-j/48,d=Math.max(1,4.2*k*(.6+.4*pr));ctx.fillStyle=`rgb(${Math.floor(236*k)},${Math.floor(246*k)},255)`;ctx.fillRect(x,y,d,d)}}
 if(t>3.5&&t<4.75){let k=(t-3.5)/1.25,r=60+k*TR_R*6.2,fade=Math.pow(1-k,1.8);ctx.fillStyle=`rgba(206,176,255,${fade})`;for(let i=0;i<200;i++){let a=i/200*Math.PI*2,p=proj(Math.cos(a)*r,-2,Math.sin(a)*r);if(p)ctx.fillRect(p[0],p[1],2,2)}}
 if(t>=3.5){let prog=Math.min(1,(t-3.5)/.45),e=1-Math.pow(1-prog,3),tw=40*(.65+.35*e)*(1+.05*Math.sin(t*1.8));ctx.fillStyle='#fff';for(let [x,y] of starShape)ctx.fillRect(tipX+x*tw,tipSy-y*tw,2,2);let gr=ctx.createRadialGradient(tipX,tipSy,1,tipX,tipSy,tw*2.8);gr.addColorStop(0,'rgba(255,255,255,.9)');gr.addColorStop(1,'rgba(130,235,255,0)');ctx.fillStyle=gr;ctx.beginPath();ctx.arc(tipX,tipSy,tw*2.8,0,Math.PI*2);ctx.fill();if(t<3.82){ctx.fillStyle=`rgba(255,250,255,${.16*Math.pow(1-(t-3.5)/.32,2.6)})`;ctx.fillRect(0,0,W,H)}
 ctx.globalAlpha=Math.min(1,(t-3.2)/.9);ctx.fillStyle='#e8fffc';ctx.font='italic 34px cursive';ctx.fillText('Merry Christmas',24,48);ctx.globalAlpha=1}
 requestAnimationFrame(draw)}requestAnimationFrame(draw);
canvas.addEventListener('pointerdown',e=>{drag=true;lx=e.clientX;ly=e.clientY;canvas.classList.add('drag');canvas.setPointerCapture(e.pointerId)});canvas.addEventListener('pointerup',()=>{drag=false;canvas.classList.remove('drag')});canvas.addEventListener('pointermove',e=>{if(!drag)return;yaw+=(e.clientX-lx)*.009;pitch=Math.max(-.8,Math.min(.8,pitch+(e.clientY-ly)*.008));lx=e.clientX;ly=e.clientY});canvas.addEventListener('wheel',e=>{e.preventDefault();zoom=Math.max(.6,Math.min(1.9,zoom+(e.deltaY<0?.08:-.08)))},{passive:false});window.addEventListener('keydown',e=>{if(e.key.toLowerCase()==='r'){t=0;yaw=0;pitch=-.32;zoom=1}});
})();
</script></body></html>'''

components.html(html, height=780, scrolling=False)
st.caption("Phiên bản web: phần hoạt ảnh được vẽ trong trình duyệt; Streamlit phục vụ giao diện và triển khai ứng dụng.")
