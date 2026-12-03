import streamlit as st
import streamlit.components.v1 as components

# =========================================================================
# 등가 원리와 시공간의 휨 형성평가(8문항) — 문제 상황 시뮬레이션 + 펼침식 해설/정답
# =========================================================================

PRE = r"""
const cv=document.getElementById('cv'),c=cv.getContext('2d'),W=cv.width,H=cv.height;
let t=0,run=true,last=performance.now(),SP=1,MUL=1;
const f=(v,d)=>(v<-0.5*Math.pow(10,-d)?'−':'+')+Math.abs(v).toFixed(d);
function line(x0,y0,x1,y1,col,w,d){c.beginPath();c.setLineDash(d||[]);c.strokeStyle=col;c.lineWidth=w||1;c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();c.setLineDash([])}
function arrow(x0,y0,x1,y1,col,w){const L=Math.hypot(x1-x0,y1-y0);if(L<4)return;line(x0,y0,x1,y1,col,w||3);const a=Math.atan2(y1-y0,x1-x0);c.beginPath();c.fillStyle=col;c.moveTo(x1,y1);c.lineTo(x1-10*Math.cos(a-.4),y1-10*Math.sin(a-.4));c.lineTo(x1-10*Math.cos(a+.4),y1-10*Math.sin(a+.4));c.fill()}
function dbl(x0,y0,x1,y1,col){arrow(x0,y0,x1,y1,col,2);arrow(x1,y1,x0,y0,col,2)}
function txt(s,x,y,col,sz,al){c.font='bold '+(sz||13)+'px "Malgun Gothic",sans-serif';c.fillStyle=col||'#0f172a';c.textAlign=al||'center';c.textBaseline='middle';c.fillText(s,x,y)}
function dot(x,y,r,col){c.beginPath();c.fillStyle=col;c.arc(x,y,r,0,7);c.fill()}
function box(x,y,w,h,lab,col){c.fillStyle=col||'#e2e8f0';c.fillRect(x,y,w,h);c.strokeStyle='#1e293b';c.lineWidth=2;c.strokeRect(x,y,w,h);if(lab)txt(lab,x+w/2,y+h/2,'#0f172a',13)}
function person(cx,feetY,col){
 const k=col||'#1e293b';
 line(cx,feetY,cx-10,feetY-20,k,2.5);line(cx,feetY,cx+10,feetY-20,k,2.5);
 line(cx,feetY-20,cx,feetY-48,k,2.5);
 line(cx,feetY-42,cx-14,feetY-28,k,2.5);line(cx,feetY-42,cx+14,feetY-28,k,2.5);
 c.beginPath();c.strokeStyle=k;c.lineWidth=2.5;c.fillStyle='#fff';c.arc(cx,feetY-58,10,0,7);c.fill();c.stroke();
}
const pp=document.getElementById('pp');
pp.onclick=()=>{run=!run;pp.textContent=run?'⏸ 일시정지':'▶ 재생'};
document.getElementById('spd').onchange=e=>{MUL=+e.target.value};
document.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{t=+b.dataset.t;run=false;pp.textContent='▶ 재생'});
function loop(now){const dt=Math.min(.05,(now-last)/1000);last=now;if(run)t+=dt*SP*MUL;c.clearRect(0,0,W,H);draw();requestAnimationFrame(loop)}
"""

STYLE = ('<style>.b{padding:4px 9px;font-size:12px;border:1px solid #94a3b8;border-radius:5px;background:#f8fafc;cursor:pointer;margin-left:3px}'
         '.b.on{background:#dbeafe;border-color:#2563eb;color:#1e3a8a;font-weight:700}</style>')
CTRL = ('<button class="b" id="pp">⏸ 일시정지</button>'
        '<select id="spd" class="b"><option value="0.5">0.5배속</option><option value="1" selected>1배속</option><option value="2">2배속</option></select>')


def sim(title, js, extra=""):
    return (STYLE + '<div style="font-family:sans-serif;border:1px solid #cbd5e1;border-radius:10px;padding:10px;max-width:680px;margin:0 auto;background:#fff">'
            '<div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;margin-bottom:6px">'
            '<b style="font-size:13px">🎬 ' + title + '</b><span>' + extra + CTRL + '</span></div>'
            '<canvas id="cv" width="640" height="270" style="width:100%;border:1px solid #e2e8f0;border-radius:6px;background:#fafafa"></canvas></div>'
            '<script>(function(){' + PRE + js + '\nrequestAnimationFrame(loop);})();</script>')


# ---------------- 1. 엘리베이터 안 저울 (m=50 kg, a=2 m/s^2 위) vs 무중력 우주선 ----------------
JS1 = r"""
SP=1;let mode='elev',gval=9.8;
function draw(){
 const s=t%3.2;
 const dy=(s*s*28)%60;
 // 배경 (엘리베이터 통로 또는 우주 별)
 if(mode==='elev'){
  for(let y=-60;y<=H+60;y+=45){
   const yy=y+dy;
   line(40,yy,290,yy,'#e2e8f0',1);
   txt('▲',52,yy,'#cbd5e1',10);
  }
  c.fillStyle='#f1f5f9';c.fillRect(95,46,140,165);
  c.strokeStyle='#0f172a';c.lineWidth=3;c.strokeRect(95,46,140,165);
  line(165,0,165,46,'#475569',3);
  arrow(258,155,258,95,'#059669',3.5);
  txt('a = 2 m/s²',258,82,'#059669',12);
  txt('(위쪽 가속)',258,170,'#059669',11);
 }else{
  c.fillStyle='#0f172a';c.fillRect(35,34,255,195);
  for(let i=0;i<24;i++){
   const sx=45+(i*53)%235,sy=42+((i*37+s*s*35)%180);
   dot(sx,sy,1.5,'#e2e8f0');
  }
  // 우주선 본체
  c.fillStyle='#f8fafc';c.strokeStyle='#38bdf8';c.lineWidth=2.5;
  c.beginPath();c.moveTo(165,44);c.lineTo(230,78);c.lineTo(230,206);c.lineTo(100,206);c.lineTo(100,78);c.closePath();c.fill();c.stroke();
  // 엔진 불꽃
  const fl=12+6*Math.sin(t*25);
  c.fillStyle='#f97316';c.beginPath();c.moveTo(145,206);c.lineTo(185,206);c.lineTo(165,206+fl);c.closePath();c.fill();
  arrow(258,155,258,82,'#38bdf8',3.5);
  txt('a\' = '+(gval+2).toFixed(1)+' m/s²',258,68,'#38bdf8',11.5);
 }
 // 저울과 사람
 box(132,190,66,18,'저울','#cbd5e1');
 person(165,190,'#1e293b');
 const mg=50*gval,ma=100,N=mg+ma;

 // 오른쪽 힘 분석 패널
 c.fillStyle='#f8fafc';c.fillRect(310,36,315,192);
 c.strokeStyle='#cbd5e1';c.lineWidth=1.5;c.strokeRect(310,36,315,192);
 const fx=385,fy=135;
 dot(fx,fy,6,'#0f172a');
 // 수직항력 N (위)
 arrow(fx,fy,fx,fy-74,'#059669',3.5);
 txt('수직항력 N = '+N.toFixed(0)+' N',fx+12,fy-56,'#059669',12,'left');
 if(mode==='elev'){
  // 중력 mg (아래) + 관성력 ma (아래)
  arrow(fx-10,fy,fx-10,fy+52,'#2563eb',3.2);
  arrow(fx+10,fy,fx+10,fy+24,'#e11d48',3.2);
  txt('중력 mg = '+mg.toFixed(0)+' N (아래)',fx+22,fy+24,'#2563eb',11.5,'left');
  txt('관성력 ma = 100 N (아래)',fx+22,fy+44,'#e11d48',11.5,'left');
  txt('힘의 평형: N = mg + ma',fx+22,fy+66,'#0f172a',12,'left');
 }else{
  // 무중력 우주선: 관성력 ma' 만 아래로
  arrow(fx,fy,fx,fy+74,'#e11d48',3.5);
  txt('중력 = 0 N (무중력 우주)',fx+14,fy+20,'#64748b',11.5,'left');
  txt('관성력 ma\' = '+N.toFixed(0)+' N (아래)',fx+14,fy+42,'#e11d48',11.5,'left');
  txt('a\' = N/m = '+(gval+2).toFixed(1)+' m/s²',fx+14,fy+64,'#0f172a',12,'left');
 }
 txt('질량 m = 50 kg  |  중력가속도 g = '+gval+' m/s²  |  저울 눈금 = '+N.toFixed(0)+' N',320,18,'#0f172a',13);
 txt(mode==='elev'?'엘리베이터 안 관찰자: 중력('+mg.toFixed(0)+' N) + 아래쪽 관성력(100 N) = 수직항력('+N.toFixed(0)+' N)'
                 :'(3) 무중력 우주선이 위쪽으로 '+(gval+2).toFixed(1)+' m/s²로 가속하면 저울 눈금이 '+N.toFixed(0)+' N으로 동일!',320,252,'#1d4ed8',12.2);
}
document.getElementById('q1_e').onclick=()=>{mode='elev'};
document.getElementById('q1_s').onclick=()=>{mode='space'};
document.getElementById('q1_g').onclick=(e)=>{gval=(gval===9.8)?10:9.8;e.target.textContent='g = '+gval};
"""
EX1 = ('<button class="b" id="q1_e">(1)(2) 엘리베이터</button>'
       '<button class="b" id="q1_s">(3) 무중력 우주선</button>'
       '<button class="b" id="q1_g">g = 9.8</button>')

# ---------------- 2. 등가 원리: 자유 낙하 엘리베이터 안의 공 & 두 질량의 자유 낙하 ----------------
JS2 = r"""
SP=1;let mode='fall';
function draw(){
 const s=t%2.8;
 if(mode==='fall'){
  // 배경 위로 빠르게 스크롤 (엘리베이터가 아래로 자유 낙하)
  const sc=(s*s*45)%50;
  for(let y=-50;y<=H+50;y+=42){line(45,y-sc,295,y-sc,'#e2e8f0',1)}
  // 끊어진 케이블
  line(170,12,170,32,'#64748b',3);line(164,34,176,40,'#e11d48',2);
  // 엘리베이터
  c.fillStyle='#f8fafc';c.fillRect(100,52,140,165);
  c.strokeStyle='#0f172a';c.lineWidth=3;c.strokeRect(100,52,140,165);
  arrow(262,88,262,162,'#e11d48',3.5);
  txt('자유 낙하',262,74,'#e11d48',11.5);txt('a = g (아래)',262,176,'#e11d48',11.5);
  // 사람과 둥둥 떠 있는 공
  person(145,214,'#334155');
  const bx=198,by=132+3*Math.sin(t*3);
  dot(bx,by,11,'#f59e0b');
  arrow(bx,by+12,bx,by+52,'#2563eb',3);
  arrow(bx,by-12,bx,by-52,'#e11d48',3);
  txt('mg',bx+16,by+38,'#2563eb',11.5,'left');
  txt('F_관성',bx+16,by-38,'#e11d48',11.5,'left');

  // 오른쪽 설명 박스
  c.fillStyle='#f8fafc';c.fillRect(320,44,300,175);
  c.strokeStyle='#cbd5e1';c.lineWidth=1.5;c.strokeRect(320,44,300,175);
  txt('엘리베이터 안 관찰자가 본 공',470,68,'#0f172a',13.5);
  txt('• 중력: mg (아래 방향)',338,104,'#2563eb',12.5,'left');
  txt('• 관성력: ma = mg (위 방향)',338,132,'#e11d48',12.5,'left');
  txt('• 알짜힘: mg − mg = 0 N',338,162,'#059669',13,'left');
  txt('→ 무중력 공간처럼 공이 떠 있음!',338,192,'#7c3aed',12.5,'left');
  txt('(2) 자유 낙하 엘리베이터: 중력과 위쪽 관성력이 상쇄되어 알짜힘 = 0',320,20,'#0f172a',12.8);
  txt('무중력 우주 공간에 정지해 있는 상태와 물리적으로 구별할 수 없다 (등가 원리)',320,250,'#1d4ed8',12.2);
 }else{
  // 두 질량(m, 3m)의 동시 자유 낙하 (중력 질량 = 관성 질량)
  const y0=66,fall=Math.min(135,0.5*75*s*s);
  line(70,212,570,212,'#0f172a',3);
  // 가벼운 공 m
  dot(200,y0+fall,12,'#2563eb');txt('m',200,y0+fall,'#fff',11);
  arrow(200,y0+fall+14,200,y0+fall+36,'#2563eb',2.5);
  txt('중력 F = mg',200,y0+fall-22,'#2563eb',11.5);
  // 무거운 공 3m
  dot(440,y0+fall,20,'#e11d48');txt('3m',440,y0+fall,'#fff',12);
  arrow(440,y0+fall+22,440,y0+fall+66,'#e11d48',3.5);
  txt('중력 F = 3mg (3배)',440,y0+fall-30,'#e11d48',11.5);
  txt('a = (중력 질량 / 관성 질량) · g = g  →  질량이 달라도 항상 동시에 낙하!',320,22,'#0f172a',13);
  txt('(1) ㉠ 중력 질량 = ㉡ 관성 질량  |  좁은 공간에서 중력과 ㉢ 관성력은 구별 불가',320,248,'#059669',12.5);
 }
}
document.getElementById('q2_f').onclick=()=>{mode='fall';t=0};
document.getElementById('q2_m').onclick=()=>{mode='mass';t=0};
"""
EX2 = '<button class="b" id="q2_f">(2) 자유 낙하 엘리베이터</button><button class="b" id="q2_m">(1) 중력 질량 = 관성 질량</button>'

# ---------------- 3. 오른쪽으로 가속하는 버스 안 손잡이 (sinθ=0.6, cosθ=0.8) ----------------
JS3 = r"""
SP=1;let decomp=false;
function draw(){
 const s=t%4;
 // 도로 배경 (왼쪽으로 가속 이동)
 line(20,218,620,218,'#0f172a',2.5);
 const sh=(s*s*32)%60;
 for(let x=40;x<620;x+=60){line(x-sh,218,x-sh-16,228,'#94a3b8',2)}
 // 버스 차체
 c.fillStyle='#f8fafc';c.strokeStyle='#1e293b';c.lineWidth=2.5;
 c.fillRect(65,54,280,144);c.strokeRect(65,54,280,144);
 // 창문
 c.fillStyle='#e0f2fe';c.fillRect(85,74,100,56);c.fillRect(210,74,115,56);
 // 바퀴
 for(const wx of [120,290]){
  c.beginPath();c.fillStyle='#334155';c.arc(wx,202,16,0,7);c.fill();
  const ang=s*s*2.5;
  line(wx,202,wx+12*Math.cos(ang),202+12*Math.sin(ang),'#f8fafc',2);
 }
 // 가속도 화살표
 arrow(265,165,330,165,'#059669',3.5);
 txt('a = 7.5 m/s²',298,150,'#059669',12);

 // 천장 손잡이 (연직선과 θ, sinθ=0.6, cosθ=0.8)
 const ox=195,oy=54,L=90;
 const bx=ox-L*0.6,by=oy+L*0.8; // (141, 126)
 line(ox,oy,ox,oy+105,'#94a3b8',1.5,[4,3]);
 line(ox,oy,bx,by,'#0f172a',3);
 c.beginPath();c.strokeStyle='#f59e0b';c.lineWidth=2;c.arc(ox,oy,28,Math.PI/2,Math.PI/2+Math.asin(0.6));c.stroke();
 txt('θ',ox-14,oy+40,'#d97706',12.5);
 dot(bx,by,9,'#2563eb');

 // 오른쪽 힘의 평형 자유물체도 (FBD)
 c.fillStyle='#f8fafc';c.fillRect(375,44,245,172);
 c.strokeStyle='#cbd5e1';c.lineWidth=1.5;c.strokeRect(375,44,245,172);
 const cx=505,cy=135,sc=5.5;
 dot(cx,cy,6,'#0f172a');
 // 중력 mg = 10m (아래)
 arrow(cx,cy,cx,cy+10*sc,'#2563eb',3);
 txt('mg',cx+16,cy+44,'#2563eb',12,'left');
 // 관성력 ma = 7.5m (왼쪽)
 arrow(cx,cy,cx-7.5*sc,cy,'#e11d48',3);
 txt('ma',cx-38,cy+16,'#e11d48',12);
 // 장력 T = 12.5m (오른쪽 위)
 arrow(cx,cy,cx+7.5*sc,cy-10*sc,'#059669',3.2);
 txt('T',cx+34,cy-42,'#059669',12.5);
 if(decomp){
  line(cx,cy-10*sc,cx+7.5*sc,cy-10*sc,'#94a3b8',1.3,[3,3]);
  line(cx+7.5*sc,cy,cx+7.5*sc,cy-10*sc,'#94a3b8',1.3,[3,3]);
  arrow(cx,cy,cx,cy-10*sc,'#10b981',2.2);
  arrow(cx,cy,cx+7.5*sc,cy,'#10b981',2.2);
  txt('Tcosθ',cx-26,cy-46,'#059669',11.5);
  txt('Tsinθ',cx+34,cy+14,'#059669',11.5);
 }
 txt('버스 안 관찰자(가속 좌표계): 손잡이 정지 → 힘의 평형',320,20,'#0f172a',13);
 txt('연직: Tcosθ = mg  |  수평: Tsinθ = ma  →  a = g·tanθ = 7.5 m/s²,  T = 12.5m',320,250,'#1d4ed8',12.3);
}
document.getElementById('q3_v').onclick=()=>{decomp=false};
document.getElementById('q3_d').onclick=()=>{decomp=true};
"""
EX3 = '<button class="b" id="q3_v">(1) 작용하는 세 힘</button><button class="b" id="q3_d">(2) 장력 T 성분 분해</button>'

# ---------------- 4. 가속 우주선 / 지표면 우주선에서의 빛의 경로 (㉠ ㉡ ㉢) ----------------
JS4 = r"""
SP=0.8;let env='accel';
function draw(){
 const u=(t%2.4)/2.4; // 0 -> 1
 // 왼쪽 패널: 우주선 밖(관성계) 또는 지표면(중력)
 c.fillStyle='#0f172a';c.fillRect(25,36,280,192);
 const lx=95,lw=140,lh=100;
 if(env==='accel'){
  const rise=u*u*58;
  const ly=120-rise;
  // 우주선
  c.strokeStyle='#e2e8f0';c.lineWidth=2.5;c.fillStyle='rgba(248,250,252,0.12)';
  c.fillRect(lx,ly,lw,lh);c.strokeRect(lx,ly,lw,lh);
  c.beginPath();c.moveTo(lx,ly);c.lineTo(lx+lw/2,ly-26);c.lineTo(lx+lw,ly);c.stroke();
  // 빛(밖에서 보면 수평 직진!)
  const beamY=145;
  line(40,beamY,lx+lw*u,beamY,'#facc15',3);
  dot(lx+lw*u,beamY,5,'#fef08a');
  arrow(lx+lw+18,ly+70,lx+lw+18,ly+25,'#38bdf8',3);
  txt('a',lx+lw+30,ly+48,'#38bdf8',12);
  txt('우주선 밖 (관성계): 빛은 수평 직진',165,50,'#e2e8f0',11.5);
 }else{
  // 지표면 정지 우주선
  line(25,212,305,212,'#22c55e',4);
  const ly=112;
  c.strokeStyle='#e2e8f0';c.lineWidth=2.5;c.fillStyle='rgba(248,250,252,0.12)';
  c.fillRect(lx,ly,lw,lh);c.strokeRect(lx,ly,lw,lh);
  c.beginPath();c.moveTo(lx,ly);c.lineTo(lx+lw/2,ly-26);c.lineTo(lx+lw,ly);c.stroke();
  // 중력 표시
  arrow(lx+lw+18,ly+25,lx+lw+18,ly+75,'#f43f5e',3);
  txt('중력 g',lx+lw+34,ly+50,'#f43f5e',11.5);
  // 빛 휘어짐
  c.beginPath();c.strokeStyle='#facc15';c.lineWidth=3;
  for(let k=0;k<=u;k+=0.02){
   const px=lx+lw*k,py=ly+30+56*k*k;
   k===0?c.moveTo(px,py):c.lineTo(px,py);
  }c.stroke();
  dot(lx+lw*u,ly+30+56*u*u,5,'#fef08a');
  txt('지표면 정지 우주선 (중력장)',165,50,'#e2e8f0',11.5);
 }

 // 오른쪽 패널: 우주선 안 관찰자 시점 (㉠ ㉡ ㉢ 비교)
 c.fillStyle='#f8fafc';c.fillRect(330,36,285,192);
 c.strokeStyle='#cbd5e1';c.lineWidth=1.5;c.strokeRect(330,36,285,192);
 const rx=385,ry=72,rw=165,rh=128,inY=ry+44;
 c.strokeStyle='#0f172a';c.lineWidth=2.5;c.strokeRect(rx,ry,rw,rh);
 line(345,inY,rx,inY,'#ef4444',2.5);txt('빛',360,inY-12,'#ef4444',12);
 // ㉠ (위로 휨)
 c.beginPath();c.setLineDash([4,4]);c.strokeStyle='#94a3b8';c.lineWidth=1.5;
 c.moveTo(rx,inY);c.quadraticCurveTo(rx+rw*0.5,inY,rx+rw,inY-36);c.stroke();
 txt('㉠',rx+rw+14,inY-36,'#64748b',12);
 // ㉡ (직진)
 line(rx,inY,rx+rw,inY,'#94a3b8',1.5,[4,4]);
 txt('㉡',rx+rw+14,inY,'#64748b',12);
 // ㉢ (아래로 휨 - 정답!)
 c.setLineDash([]);
 c.beginPath();c.strokeStyle='#e11d48';c.lineWidth=3;
 for(let k=0;k<=u;k+=0.02){
  const px=rx+rw*k,py=inY+62*k*k;
  k===0?c.moveTo(px,py):c.lineTo(px,py);
 }c.stroke();
 dot(rx+rw*u,inY+62*u*u,5.5,'#e11d48');
 txt('㉢ (정답)',rx+rw+34,inY+62,'#e11d48',12);
 txt('우주선 안 관찰자 시점',472,52,'#0f172a',12.5);

 txt(env==='accel'?'(1) 위쪽 가속 우주선: 빛이 지나는 동안 우주선이 위로 가속 → 빛은 ㉢(아래)으로 휨'
                  :'(2) 지표면 정지 우주선: 등가 원리에 따라 중력장에서도 빛은 똑같이 ㉢(아래)으로 휨',320,18,'#0f172a',12.3);
 txt('(3) 지표면에서 빛의 휨은 빛이 너무 빠르고(3×10⁸ m/s) 지구 중력이 약해 일상에서 관찰하기 어렵다',320,250,'#1d4ed8',11.8);
}
document.getElementById('q4_a').onclick=()=>{env='accel';t=0};
document.getElementById('q4_g').onclick=()=>{env='grav';t=0};
"""
EX4 = '<button class="b" id="q4_a">(1) 가속 우주선</button><button class="b" id="q4_g">(2) 지표면 정지 (등가 원리)</button>'

# ---------------- 5. 세 우주선 (가) 지표면 정지 · (나) 가속 g · (다) 자유 낙하 ----------------
JS5 = r"""
SP=1;
function draw(){
 const s=t%2.6;
 const fall=Math.min(82,0.5*45*s*s);
 const ships=[
  {x:115,lab:'(가) 지표면 정지',sub:'중력 mg (아래)',acc:'공 가속도 = g (↓)',drop:true,gnd:true,col:'#2563eb'},
  {x:320,lab:'(나) 무중력·가속 g (↑)',sub:'관성력 mg (아래)',acc:'공 가속도 = g (↓)',drop:true,gnd:false,col:'#059669'},
  {x:525,lab:'(다) 자유 낙하 (↓ g)',sub:'중력(↓) = 관성력(↑)',acc:'공 정지(떠 있음)',drop:false,gnd:false,col:'#e11d48'}
 ];
 ships.forEach((sh,i)=>{
  const sx=sh.x-62,sy=66,sw=124,shh=126;
  // 우주선 외곽
  c.fillStyle='#f8fafc';c.strokeStyle='#1e293b';c.lineWidth=2.2;
  c.fillRect(sx,sy,sw,shh);c.strokeRect(sx,sy,sw,shh);
  c.beginPath();c.moveTo(sx,sy);c.lineTo(sh.x,sy-24);c.lineTo(sx+sw,sy);c.stroke();
  if(sh.gnd){line(sx-18,sy+shh+2,sx+sw+18,sy+shh+2,'#334155',3);txt('지표면',sh.x+42,sy+shh+12,'#475569',10)}
  if(i===1){arrow(sx+sw+12,sy+92,sx+sw+12,sy+38,'#059669',3);txt('g',sx+sw+24,sy+65,'#059669',12)}
  if(i===2){arrow(sx+sw+12,sy+38,sx+sw+12,sy+92,'#e11d48',3);txt('g',sx+sw+24,sy+65,'#e11d48',12)}

  // 내부 공
  const by=sh.drop?(sy+30+fall):(sy+54+2.5*Math.sin(t*3));
  dot(sh.x,by,9,sh.col);
  // 힘 화살표
  if(i===0){arrow(sh.x,by+10,sh.x,by+34,'#2563eb',2.5)}
  if(i===1){arrow(sh.x,by+10,sh.x,by+34,'#059669',2.5)}
  if(i===2){
   arrow(sh.x,by+10,sh.x,by+34,'#2563eb',2.5);
   arrow(sh.x,by-10,sh.x,by-34,'#e11d48',2.5);
  }
  txt(sh.lab,sh.x,22,'#0f172a',12);
  txt(sh.sub,sh.x,216,sh.col,11.5);
  txt(sh.acc,sh.x,234,'#0f172a',12);
 });
 txt('(가)와 (나)의 공은 완전히 똑같이 가속도 g로 낙하 → 등가 원리에 따라 내부 실험만으로 구별 불가!',320,256,'#1d4ed8',12);
}
"""
EX5 = '<button class="b" data-t="0">처음 위치 (t=0)</button><button class="b" data-t="1.8">낙하 완료 시점</button>'

# ---------------- 6. 건물 꼭대기 A와 바닥 B 시계 (가속 로켓 빛 신호와 중력 시간 지연) ----------------
JS6 = r"""
SP=1;let view='rocket';
function draw(){
 const s=t%4.0;
 // 왼쪽: 물리 상황 (가속 로켓 vs 지표면 건물)
 if(view==='rocket'){
  c.fillStyle='#0f172a';c.fillRect(30,36,270,194);
  const rx=120,rw=90,rh=135,ry=66;
  c.strokeStyle='#38bdf8';c.lineWidth=2.5;c.fillStyle='rgba(248,250,252,0.1)';
  c.fillRect(rx,ry,rw,rh);c.strokeRect(rx,ry,rw,rh);
  c.beginPath();c.moveTo(rx,ry);c.lineTo(rx+rw/2,ry-24);c.lineTo(rx+rw,ry);c.stroke();
  arrow(rx+rw+24,ry+105,rx+rw+24,ry+45,'#38bdf8',3);
  txt('위쪽 가속',rx+rw+24,ry+30,'#38bdf8',11);
  // 앞쪽 시계 A, 뒤쪽 시계 B
  dot(rx+45,ry+24,10,'#22c55e');txt('A(앞)',rx+45,ry+24,'#0f172a',9.5);
  dot(rx+45,ry+112,10,'#f43f5e');txt('B(뒤)',rx+45,ry+112,'#fff',9.5);
  // 빛 신호 파면(위→아래, 뒤쪽 시계가 마중 나가므로 간격이 좁아짐!)
  for(let k=0;k<4;k++){
   const p=((t*0.85+k*0.25)%1);
   const py=ry+34+p*72;
   const gap=6+14*p;
   c.beginPath();c.strokeStyle='#facc15';c.lineWidth=2.2;
   c.arc(rx+45,py-6,gap,0.3,Math.PI-0.3);c.stroke();
  }
  txt('뒤쪽 B가 빛을 향해 가속 → 1초보다 짧은 간격으로 수신!',165,216,'#fde047',10.5);
 }else{
  c.fillStyle='#f8fafc';c.fillRect(30,36,270,194);
  c.strokeStyle='#cbd5e1';c.strokeRect(30,36,270,194);
  // 건물
  c.fillStyle='#e2e8f0';c.strokeStyle='#1e293b';c.lineWidth=2;
  c.fillRect(115,64,96,144);c.strokeRect(115,64,96,144);
  line(50,208,280,208,'#334155',3.5);txt('지표면',250,220,'#475569',11);
  dot(163,82,11,'#22c55e');txt('A',163,82,'#fff',11);
  dot(163,190,11,'#f43f5e');txt('B',163,190,'#fff',11);
  dbl(226,82,226,190,'#475569');txt('h',238,136,'#0f172a',12);
  txt('등가 원리: 아래쪽 B가 중력이 더 세므로 느리게 감',165,50,'#0f172a',11);
 }

 // 오른쪽: A와 B의 아날로그 시계 비교 (시간 지연 과장 표시)
 c.fillStyle='#f8fafc';c.fillRect(320,36,295,194);
 c.strokeStyle='#cbd5e1';c.lineWidth=1.5;c.strokeRect(320,36,295,194);
 const clocks=[
  {cx:400,cy:120,rate:1.0,lab:'시계 A (위쪽 · 빠름)',col:'#059669'},
  {cx:540,cy:120,rate:0.72,lab:'시계 B (아래쪽 · 느림)',col:'#e11d48'}
 ];
 clocks.forEach(cl=>{
  c.beginPath();c.fillStyle='#fff';c.strokeStyle=cl.col;c.lineWidth=3;c.arc(cl.cx,cl.cy,42,0,7);c.fill();c.stroke();
  for(let k=0;k<12;k++){
   const a=k*Math.PI/6;
   line(cl.cx+34*Math.cos(a),cl.cy+34*Math.sin(a),cl.cx+40*Math.cos(a),cl.cy+40*Math.sin(a),'#94a3b8',1.5);
  }
  const ang=-Math.PI/2+t*cl.rate*1.8;
  line(cl.cx,cl.cy,cl.cx+32*Math.cos(ang),cl.cy+32*Math.sin(ang),cl.col,3);
  dot(cl.cx,cl.cy,4,'#0f172a');
  txt(cl.lab,cl.cx,cl.cy+58,cl.col,11.5);
  txt((t*cl.rate).toFixed(2)+' s',cl.cx,cl.cy+78,'#0f172a',12);
 });
 txt('시계 속도 비교 (이해를 위해 지연 효과 과장)',468,54,'#0f172a',12);
 txt('(1) 더 느리게 가는 곳: B  |  (2) ㉠ 짧은 간격으로 받으므로  ㉡ 뒤쪽(아래쪽 B) 시계가 느리게 간다',320,18,'#0f172a',12.2);
 txt('중력이 강할수록(지표면에 가까울수록) 시간이 더 느리게 흐른다 (중력 시간 지연)',320,252,'#1d4ed8',12.2);
}
document.getElementById('q6_r').onclick=()=>{view='rocket'};
document.getElementById('q6_b').onclick=()=>{view='bldg'};
"""
EX6 = '<button class="b" id="q6_r">(2) 가속 로켓 빛 신호</button><button class="b" id="q6_b">(1) 지표면 건물 A·B</button>'

# ---------------- 7. 지구 주위 위성 P(저궤도), Q(GPS), R(정지) 시간 지연 비교 ----------------
JS7 = r"""
SP=1;let sel=1;
const sats=[
 {id:'P',name:'P (저궤도 · 400 km)',r:48,w:2.4,sr:-28,gr:4,tot:-24,col:'#e11d48'},
 {id:'Q',name:'Q (GPS · 20200 km)',r:74,w:1.1,sr:-7,gr:46,tot:39,col:'#2563eb'},
 {id:'R',name:'R (정지 · 35800 km)',r:98,w:0.5,sr:-5,gr:51,tot:46,col:'#059669'}
];
function draw(){
 // 왼쪽: 지구와 3개 궤도
 const ex=145,ey=132;
 c.fillStyle='#0f172a';c.fillRect(25,34,240,196);
 // 지구
 c.beginPath();c.fillStyle='#3b82f6';c.arc(ex,ey,24,0,7);c.fill();
 txt('지구',ex,ey,'#fff',11);
 sats.forEach((st,i)=>{
  c.beginPath();c.strokeStyle=i===sel?'rgba(250,204,21,0.9)':'rgba(148,163,184,0.35)';
  c.lineWidth=i===sel?2:1;c.arc(ex,ey,st.r,0,7);c.stroke();
  const ang=t*st.w+i*2.1;
  const sx=ex+st.r*Math.cos(ang),sy=ey+st.r*Math.sin(ang);
  dot(sx,sy,i===sel?7:5,st.col);
  txt(st.id,sx,sy-12,'#f8fafc',11);
 });

 // 오른쪽: 하루 시간 변화 막대그래프 (단위: μs)
 c.fillStyle='#f8fafc';c.fillRect(280,34,340,196);
 c.strokeStyle='#cbd5e1';c.strokeRect(280,34,340,196);
 const zx=440; // 0 μs 기준선
 line(zx,58,zx,208,'#0f172a',1.5);
 txt('0 μs',zx,220,'#475569',10.5);
 txt('느려짐(−)',zx-75,50,'#e11d48',11);
 txt('빨라짐(+)',zx+75,50,'#059669',11);

 const sc=2.2; // 1 μs = 2.2 px
 sats.forEach((st,i)=>{
  const y0=74+i*46;
  if(i===sel){c.fillStyle='#eff6ff';c.fillRect(286,y0-14,328,40)}
  txt(st.id,298,y0+6,st.col,13);
  // 특수 상대론 (음수)
  c.fillStyle='#60a5fa';c.fillRect(zx+st.sr*sc,y0-10,-st.sr*sc,10);
  // 일반 상대론 (양수)
  c.fillStyle='#f59e0b';c.fillRect(zx,y0-10,st.gr*sc,10);
  // 합계
  c.fillStyle=st.tot<0?'#e11d48':'#059669';
  if(st.tot<0)c.fillRect(zx+st.tot*sc,y0+4,-st.tot*sc,12);
  else c.fillRect(zx,y0+4,st.tot*sc,12);
  const lab=(st.tot>0?'+':'')+st.tot+' μs';
  txt('합: '+lab,st.tot<0?zx+st.tot*sc-32:zx+st.tot*sc+34,y0+10,st.tot<0?'#e11d48':'#059669',11.5);
 });
 // 범례
 c.fillStyle='#60a5fa';c.fillRect(294,215,10,8);txt('특수',318,219,'#334155',10);
 c.fillStyle='#f59e0b';c.fillRect(342,215,10,8);txt('일반',366,219,'#334155',10);

 const cur=sats[sel];
 const errKm=(Math.abs(cur.tot)*1e-6*3e8/1000).toFixed(1);
 txt('선택: '+cur.name+'  |  특수 '+cur.sr+' μs + 일반 +'+cur.gr+' μs = 합 '+(cur.tot>0?'+':'')+cur.tot+' μs/일',320,17,'#0f172a',12.5);
 txt('하루 오차 보정 안 하면 빛 이동 거리(위치 오차) ≈ '+errKm+' km  |  느리게 가는 위성: P (−24 μs)',320,252,'#1d4ed8',12);
}
document.getElementById('s_p').onclick=()=>{sel=0};
document.getElementById('s_q').onclick=()=>{sel=1};
document.getElementById('s_r').onclick=()=>{sel=2};
"""
EX7 = '<button class="b" id="s_p">P (저궤도)</button><button class="b" id="s_q">Q (GPS)</button><button class="b" id="s_r">R (정지)</button>'

# ---------------- 8. 탈출 속도와 블랙홀 (슈바르츠실트 반지름 & 시공간 곡률) ----------------
JS8 = r"""
SP=1;let stMode='bh1';
function draw(){
 c.fillStyle='#0f172a';c.fillRect(15,34,610,198);
 const cx=320,cy=136;
 const massMul=(stMode==='bh2')?2.0:1.0;
 const rs=(stMode==='star')?18:(stMode==='bh1'?38:62);
 const starR=(stMode==='star')?42:rs;

 // 휘어진 시공간 격자 (일반 상대성 이론 모델)
 c.strokeStyle='rgba(56,189,248,0.28)';c.lineWidth=1;
 for(let gy=48;gy<=224;gy+=22){
  c.beginPath();
  for(let gx=25;gx<=615;gx+=8){
   const dx=gx-cx,dy=gy-cy,d=Math.hypot(dx,dy);
   const pull=Math.min(26,(massMul*420)/(d+24));
   const px=gx-(dx/(d+1))*pull,py=gy-(dy/(d+1))*pull;
   gx===25?c.moveTo(px,py):c.lineTo(px,py);
  }c.stroke();
 }
 for(let gx=40;gx<=600;gx+=35){
  c.beginPath();
  for(let gy=40;gy<=228;gy+=8){
   const dx=gx-cx,dy=gy-cy,d=Math.hypot(dx,dy);
   const pull=Math.min(26,(massMul*420)/(d+24));
   const px=gx-(dx/(d+1))*pull,py=gy-(dy/(d+1))*pull;
   gy===40?c.moveTo(px,py):c.lineTo(px,py);
  }c.stroke();
 }

 // 천체 또는 블랙홀 (사건의 지평선)
 if(stMode==='star'){
  c.beginPath();c.fillStyle='#f59e0b';c.arc(cx,cy,starR,0,7);c.fill();
  txt('일반 별 (R > R_s)',cx,cy,'#0f172a',10.5);
 }else{
  // 강착원반 글로우
  c.beginPath();c.strokeStyle='rgba(251,146,60,0.7)';c.lineWidth=4;c.arc(cx,cy,rs+4,0,7);c.stroke();
  c.beginPath();c.fillStyle='#020617';c.arc(cx,cy,rs,0,7);c.fill();
  txt('블랙홀',cx,cy-6,'#f8fafc',11.5);
  txt('R_s = 2GM/c²',cx,cy+10,'#38bdf8',10);
 }

 // 빛 2줄기: (1) 바깥을 스쳐 지나며 휘어지는 빛 (2) 사건의 지평선으로 빨려드는 빛
 const p=(t*0.55)%1;
 // 바깥 빛 (휘어짐)
 c.beginPath();c.strokeStyle='#facc15';c.lineWidth=2.5;
 for(let k=0;k<=1;k+=0.02){
  const px=40+560*k;
  const b=cy-rs-30;
  const bend=(massMul*28)*Math.exp(-Math.pow((px-cx)/95,2));
  const py=b+bend;
  k===0?c.moveTo(px,py):c.lineTo(px,py);
 }c.stroke();
 const bx=40+560*p,by=(cy-rs-30)+(massMul*28)*Math.exp(-Math.pow((bx-cx)/95,2));
 dot(bx,by,5,'#fef08a');
 txt('시공간 곡률을 따라 휘는 빛',135,52,'#fde047',11.5);

 // 안쪽 빛 (블랙홀이면 탈출 불가!)
 if(stMode!=='star'){
  const ang=p*3.5;
  const rad=rs+55*(1-p);
  const ix=cx-rad*Math.cos(ang*0.5),iy=cy+rad*Math.sin(ang*0.5)*0.6+18*(1-p);
  dot(ix,iy,4.5,'#f43f5e');
  txt('v_탈출 > c : 빛도 탈출 불가!',495,214,'#fda4af',11.5);
 }else{
  const lx=cx+starR+p*140,ly=cy+30;
  line(cx+starR,ly,lx,ly,'#34d399',2.5);dot(lx,ly,4.5,'#6ee7b7');
  txt('v_탈출 < c : 표면에서 빛 탈출 가능',495,214,'#6ee7b7',11.5);
 }

 txt(stMode==='star'?'일반 별 (R > R_s): 탈출 속도 v < c 이므로 빛이 표면에서 탈출 가능'
    :(stMode==='bh1'?'블랙홀 (질량 M): R ≤ 2GM/c² 일 때 탈출 속도 > c → 빛도 탈출 불가'
                    :'(3) 질량 2M 블랙홀: R_s = 2GM/c² 이므로 질량이 2배면 블랙홀 반지름도 2배로 커짐!'),320,17,'#0f172a',12.2);
 txt('(4) 빛의 휨은 뉴턴 중력만으로 정확히 설명 불가 → 일반 상대성 이론의 시공간 곡률 모델 필요',320,252,'#1d4ed8',12);
}
document.getElementById('q8_s').onclick=()=>{stMode='star'};
document.getElementById('q8_1').onclick=()=>{stMode='bh1'};
document.getElementById('q8_2').onclick=()=>{stMode='bh2'};
"""
EX8 = '<button class="b" id="q8_s">일반 별 (v < c)</button><button class="b" id="q8_1">블랙홀 (질량 M)</button><button class="b" id="q8_2">(3) 질량 2배 (2M)</button>'

SIMS = {
    1: ("엘리베이터 안 저울(a = 2 m/s²)과 무중력 우주선의 힘 비교", JS1, EX1),
    2: ("등가 원리: 자유 낙하 엘리베이터 안의 공과 중력·관성 질량", JS2, EX2),
    3: ("오른쪽으로 가속하는 버스 안 손잡이의 힘의 평형", JS3, EX3),
    4: ("위쪽으로 가속하는 우주선과 지표면 우주선에서의 빛의 경로", JS4, EX4),
    5: ("세 우주선 (가) 지표면 · (나) 가속 g · (다) 자유 낙하 비교", JS5, EX5),
    6: ("가속 로켓의 빛 신호와 건물 꼭대기 A·바닥 B의 중력 시간 지연", JS6, EX6),
    7: ("지구 주위 위성 P·Q·R의 특수·일반 상대성 이론 시간 지연", JS7, EX7),
    8: ("탈출 속도와 블랙홀 (슈바르츠실트 반지름 R = 2GM/c²)", JS8, EX8),
}


def problem(n, badge, level, text, subs, answer_md):
    st.markdown(
        f'<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;padding:14px 18px;margin-bottom:8px">'
        f'<span style="background:{badge};padding:3px 9px;border-radius:6px;font-weight:bold;font-size:.8rem">문제 {n} · {level}</span>'
        f'<p style="margin:8px 0 4px">{text}</p>'
        + "".join(f'<div style="font-size:.93rem;margin-left:4px">{s}</div>' for s in subs) + '</div>',
        unsafe_allow_html=True)
    title, js, extra = SIMS[n]
    components.html(sim(title, js, extra), height=360)
    with st.expander(f"💡 문제 {n} 해설 및 정답 펼치기", expanded=False):
        st.markdown(answer_md)
    st.divider()


def run_sim():
    st.title("📝 등가 원리와 시공간의 휨 형성평가 문제 풀이")
    st.caption("Ⅰ. 시공간과 운동 · 06 등가 원리와 시공간의 휨 [12역학01-06]")
    st.markdown("각 문항의 문제 상황을 시뮬레이션으로 확인하고, 직접 풀어 본 뒤 **해설 및 정답을 펼쳐** 확인하세요.")
    st.markdown("---")

    B1, B2, B3 = "#eff6ff", "#ecfdf5", "#faf5ff"

    problem(1, B1, "기본",
            "그림과 같이 질량이 50 kg인 사람이 엘리베이터 안의 저울 위에 서 있다. 엘리베이터는 연직 위 방향으로 크기가 2 m/s²인 가속도로 운동하고 있다.",
            ["(1) 엘리베이터 안의 관찰자가 볼 때, 사람에게 작용하는 관성력의 크기와 방향을 쓰시오.",
             "(2) 저울의 눈금은 몇 N인지 풀이 과정과 함께 구하시오.",
             "(3) 중력이 없는 우주 공간에서 같은 사람이 같은 저울 위에 서 있다. 우주선이 위쪽으로 몇 m/s²의 가속도로 운동하면 저울의 눈금이 (2)와 같아지는지 구하시오."],
            r"""
- **(1)** 관성력의 크기는 $F_{\text{관성}} = ma = 50 \times 2 =$ **100 N**, 방향은 가속도의 반대 방향인 **연직 아래 방향**이다.
- **(2)** 엘리베이터 안의 관찰자가 볼 때 사람은 정지해 있으므로 수직항력(저울의 눈금) $N$은 중력($mg$)과 관성력($ma$)의 합과 같다.
  - $g = 9.8\text{ m/s}^2$ 기준: $N = mg + ma = 50 \times 9.8 + 50 \times 2 = 490 + 100 =$ **590 N**
  - $g = 10\text{ m/s}^2$ 기준: $N = mg + ma = 50 \times 10 + 50 \times 2 = 500 + 100 =$ **600 N**
- **(3)** 중력이 없는 우주 공간에서는 수직항력이 오직 관성력 $ma'$과 같으므로 $ma' = m(g + a) \Rightarrow a' = g + a$이다.
  - $g = 9.8\text{ m/s}^2$ 기준: $9.8 + 2 =$ **11.8 m/s²**
  - $g = 10\text{ m/s}^2$ 기준: $10 + 2 =$ **12 m/s²**

*채점 포인트: (1) 관성력의 방향이 엘리베이터의 가속도 방향과 반대(연직 아래)임을 명시하는가. (3) 무중력 상태에서 같은 저울 눈금을 얻으려면 $a' = g + a$가 되어야 함을 이해하는가.*
""")

    problem(2, B1, "기본",
            "다음은 등가 원리에 대한 설명이다. \"물체가 중력을 얼마나 크게 받는지를 정하는 질량을 ( ㉠ ) 질량, 운동 상태의 변화에 저항하는 정도를 나타내는 질량을 ( ㉡ ) 질량이라고 한다. 질량이 서로 다른 물체도 모두 같은 가속도로 자유 낙하하므로 두 질량은 같고, 좁은 공간 안에서는 중력의 효과와 가속 좌표계에서 나타나는 ( ㉢ )의 효과를 구별할 수 없다.\"",
            ["(1) ㉠~㉢에 알맞은 말을 쓰시오.",
             "(2) 케이블이 끊어져 자유 낙하하는 엘리베이터 안에서 손에 든 공을 가만히 놓으면, 엘리베이터 안의 관찰자에게 공은 떠 있는 것처럼 보인다. 그 까닭을 중력과 관성력을 이용하여 설명하시오."],
            r"""
- **(1)** ㉠ **중력**, ㉡ **관성**, ㉢ **관성력**
- **(2)** 케이블이 끊어진 엘리베이터는 아래 방향으로 가속도 $g$로 자유 낙하하므로, 엘리베이터 안의 관찰자가 볼 때 공에는 **아래 방향의 중력($mg$)**과 **위 방향의 관성력($ma = mg$)**이 크기가 같고 방향이 반대로 작용한다. 두 힘이 상쇄되어 **알짜힘이 0**이 되므로 공은 무중력 상태처럼 떠 있는 것으로 보인다.

*채점 포인트: (2) '중력($mg$, 아래)'과 '관성력($mg$, 위)'이 서로 상쇄되어 알짜힘이 0이 된다는 논리를 명확히 쓰는가.*
""")

    problem(3, B2, "보통",
            "그림은 수평면에서 오른쪽으로 크기가 a인 일정한 가속도로 운동하는 버스 안에서, 천장에 매달린 손잡이가 연직선과 θ의 각을 이룬 채 버스에 대해 정지해 있는 모습을 나타낸 것이다.",
            ["(1) 버스 안의 관찰자가 볼 때, 손잡이에 작용하는 힘을 모두 쓰고 각 힘의 방향을 쓰시오.",
             "(2) 버스 안의 관찰자가 볼 때 손잡이는 정지해 있다. 연직 방향과 수평 방향의 힘의 평형 식을 T, m, g, a, sinθ, cosθ를 이용하여 각각 쓰시오.",
             "(3) sinθ = 0.6, cosθ = 0.8일 때, 버스의 가속도의 크기 a와 장력의 크기 T를 구하시오. (단, g = 10 m/s²이고, T는 m을 이용하여 나타낸다.)"],
            r"""
- **(1)**
  - **중력($mg$)**: 연직 아래 방향
  - **관성력($ma$)**: 왼쪽 방향 (버스 가속도의 반대 방향)
  - **장력($T$)**: 실을 따라 비스듬히 오른쪽 위 방향 (연직선과 $\theta$ 각도)
- **(2)**
  - 연직 방향 힘의 평형: **$T\cos\theta = mg$**
  - 수평 방향 힘의 평형: **$T\sin\theta = ma$**
- **(3)** 두 식을 나누면 $\tan\theta = \dfrac{\sin\theta}{\cos\theta} = \dfrac{a}{g}$이므로,
  - $a = g \cdot \dfrac{\sin\theta}{\cos\theta} = 10 \times \dfrac{0.6}{0.8} =$ **7.5 m/s²**
  - $T = \dfrac{mg}{\cos\theta} = \dfrac{m \times 10}{0.8} =$ **12.5m** $\left(= \dfrac{25}{2}m\right)$

*채점 포인트: (2) 장력 $T$의 연직 성분이 $T\cos\theta$, 수평 성분이 $T\sin\theta$임을 정확히 분해하여 식을 세우는가.*
""")

    problem(4, B2, "보통",
            "그림과 같이 우주선이 중력이 없는 우주 공간에서 위쪽으로 크기가 a인 일정한 가속도로 운동하고 있다. 우주선 밖의 관성 좌표계에서 볼 때, 빛은 수평으로 직진하여 우주선 왼쪽 벽의 구멍으로 들어온다. (경로 ㉠: 위로 휨, ㉡: 수평 직진, ㉢: 아래로 휨)",
            ["(1) 우주선 안의 관찰자가 볼 때, 빛의 경로를 그림의 ㉠~㉢ 중에서 고르고, 그 까닭을 설명하시오.",
             "(2) 이 우주선이 지표면에 정지해 있을 때, 우주선 안의 관찰자가 본 빛의 경로를 ㉠~㉢ 중에서 고르고, 그렇게 판단한 근거를 쓰시오.",
             "(3) 지표면에서 빛이 휘어지는 현상을 일상생활에서 관찰하기 어려운 까닭을 쓰시오."],
            r"""
- **(1)** **㉢**. 빛이 우주선 내부를 가로질러 진행하는 동안 우주선이 위쪽으로 점점 빠르게 가속하여 올라가므로, 우주선 안의 관찰자가 볼 때 빛은 아래쪽으로 휘어져(포물선 경로로) 오른쪽 벽의 더 낮은 곳에 도달한다.
- **(2)** **㉢**. **등가 원리**에 따르면 가속 좌표계에서의 물리 현상과 중력장(지표면)에서의 물리 현상은 구별할 수 없으므로, 지표면에 정지한 우주선 안에서도 빛은 중력 방향(아래쪽)으로 휘어진다.
- **(3)** **빛의 속력($c \approx 3 \times 10^8\text{ m/s}$)이 매우 빠르고 지구의 중력이 상대적으로 매우 약해서**, 빛이 짧은 거리를 지나는 동안 휘어지는 정도가 극히 미세하기 때문이다.

*채점 포인트: (2) '등가 원리'를 근거로 제시하는가. (3) 빛의 속력이 매우 빠르거나 지구 중력이 약해 휘어짐이 매우 작음을 언급하는가.*
""")

    problem(5, B3, "심화",
            "그림 (가)는 지표면에 정지해 있는 우주선을, (나)는 중력이 없는 우주 공간에서 위쪽으로 크기가 g인 가속도로 운동하는 우주선을, (다)는 지표면 근처에서 자유 낙하하는 우주선을 나타낸 것이다. 각 우주선 안의 관찰자가 공을 가만히 놓았다.",
            ["(1) (가)와 (나)에서 우주선 안의 관찰자가 본 공의 가속도의 크기를 비교하고, 그 까닭을 쓰시오.",
             "(2) (다)의 우주선 안의 관찰자에게 공은 어떻게 운동하는 것으로 보이는지 쓰고, 그 까닭을 중력과 관성력을 이용하여 쓰시오.",
             "(3) (나)의 관찰자가 우주선 안에서 공이 떨어지는 모습만 보고 자신이 (가)와 같이 지표면에 있는지 구별할 수 있는지 쓰고, 그 근거를 '등가 원리'라는 말을 넣어 쓰시오."],
            r"""
- **(1)** **같다 (둘 다 $g$이다).** (가)에서는 공에 아래 방향의 중력 $mg$가 작용해 가속도가 $g$이고, (나)에서는 위쪽 가속 $g$에 의해 공에 아래 방향의 관성력 $mg$가 작용해 가속도가 $g$이기 때문이다.
- **(2)** **제자리에 정지해(공중에 떠) 있는 것으로 보인다.** 자유 낙하하는 (다)에서는 공에 작용하는 **아래 방향의 중력($mg$)**과 **위 방향의 관성력($mg$)**이 크기가 같고 방향이 반대여서 알짜힘이 0이기 때문이다.
- **(3)** **구별할 수 없다.** **등가 원리**에 따라 좁은 공간 안에서는 중력의 효과와 가속 좌표계에서 나타나는 관성력의 효과를 물리적으로 구별할 수 없기 때문이다.

*채점 포인트: (1)~(3) 모두 중력과 관성력의 크기·방향, 그리고 등가 원리의 의미를 연결하여 서술하는가.*
""")

    problem(6, B3, "심화",
            "그림은 지표면에 정지해 있는 건물의 꼭대기 A와 바닥 B에 똑같은 시계가 놓여 있는 모습을 나타낸 것이다.",
            ["(1) A와 B 중 시계가 더 느리게 가는 곳을 쓰시오.",
             "(2) 다음은 (1)의 근거를 정리한 것이다. ( ) 안에 알맞은 말을 쓰시오.<br>\"위쪽으로 가속하는 로켓에서 뒤쪽 시계는 앞쪽에서 보낸 빛 신호를 1초보다 ( ㉠ ) 간격으로 받으므로, 뒤쪽 시계가 ( ㉡ ) 간다. 등가 원리에 따라 지표면에서도 아래쪽(B)의 시계가 ( ㉡ ) 간다.\""],
            r"""
- **(1)** **B** (지표면에 가까워 중력이 더 센 아래쪽 B에서 시간이 더 느리게 흐른다.)
- **(2)** ㉠ **짧은**, ㉡ **느리게**
  - 위쪽으로 가속하는 로켓에서 앞쪽 시계(A)가 1초 간격으로 빛 신호를 보내면, 빛이 이동하는 동안 뒤쪽 시계(B)가 빛을 향해 가속하여 다가오므로 빛을 1초보다 **짧은** 간격으로 받는다. 즉 뒤쪽 시계(B)가 앞쪽 시계(A)보다 **느리게** 가는 것이다.

*채점 포인트: 가속 로켓에서 빛 신호 수신 간격이 짧아짐 → 뒤쪽 시계가 느리게 감 → 등가 원리에 따라 중력이 센 아래쪽(B) 시계가 느리게 감의 흐름을 이해하는가.*
""")

    problem(7, B3, "심화",
            "표는 지구 주위를 도는 위성 P, Q, R의 시계가 지표면의 시계에 비해 하루 동안 빠르거나(+) 느려지는(−) 정도를 특수 상대성 이론과 일반 상대성 이론의 효과로 나누어 나타낸 것이다. (단위: μs, 1 μs = 10⁻⁶ s)<br>"
            "• <b>P (저궤도 위성, 약 400 km)</b>: 특수 −28, 일반 +4 &nbsp;|&nbsp; "
            "<b>Q (GPS 위성, 약 20200 km)</b>: 특수 −7, 일반 +46 &nbsp;|&nbsp; "
            "<b>R (정지 위성, 약 35800 km)</b>: 특수 −5, 일반 +51",
            ["(1) 표의 '합' 칸을 채우시오.",
             "(2) P, Q, R 중 시계가 지표면의 시계보다 느리게 가는 위성을 고르시오.",
             "(3) 다음 ( ) 안에서 알맞은 말을 고르시오: 고도가 높을수록 중력이 ( 강해지므로 / 약해지므로 ) 시간이 ( 느리게 / 빠르게 ) 흐른다. 따라서 일반 상대성 이론의 효과가 커진다. (참고: GPS 위성 Q의 하루 시간 차이와 빛이 진행하는 거리(위치 오차)도 확인해 보시오.)"],
            r"""
- **(1)** 표의 '합' 칸:
  - **P (저궤도 위성)**: $-28 + 4 =$ **−24 μs**
  - **Q (GPS 위성)**: $-7 + 46 =$ **+39 μs**
  - **R (정지 위성)**: $-5 + 51 =$ **+46 μs**
- **(2)** **P (저궤도 위성)**. 합이 음수(−24 μs)이므로 지표면의 시계보다 하루에 24 μs 느리게 간다. (저궤도에서는 공전 속력이 매우 빨라 특수 상대론에 의한 시간 지연 효과가 일반 상대론 효과보다 크다.)
- **(3)** 고도가 높을수록 중력이 **약해지므로** 시간이 **빠르게** 흐른다.
  - *(보충 확인)* GPS 위성(Q)의 하루 시간 차이는 **$+39\ \mu\text{s}$** ($= 3.9 \times 10^{-5}\text{ s}$)이며, 이 시간 동안 빛이 진행하는 거리(위치 오차)는 $d = c \Delta t = (3 \times 10^8\text{ m/s}) \times (39 \times 10^{-6}\text{ s}) = 11{,}700\text{ m} =$ **11.7 km**이다.

*채점 포인트: (2) 두 상대론 효과의 합(부호)을 보고 느리게 가는 위성 P를 정확히 찾는가. (3) 고도 증가 → 중력 약화 → 시간 빨라짐의 인과관계를 바르게 고르는가.*
""")

    problem(8, B3, "심화",
            "질량이 M, 반지름이 R인 천체 표면에서의 탈출 속도는 v = √(2GM/R)이다.",
            ["(1) 탈출 속도가 빛의 속력 c와 같아지는 반지름 R을 G, M, c로 나타내시오.",
             "(2) 질량이 일정한 천체의 반지름이 줄어들면 표면에서의 탈출 속도는 (커진다 / 작아진다). 탈출 속도가 빛의 속력보다 커지면, 천체 표면에서 나온 빛은 어떻게 되는지 쓰시오.",
             "(3) (1)의 식에서 천체의 질량이 클수록 블랙홀이 되는 반지름은 (커진다 / 작아진다).",
             "(4) 블랙홀 주변에서 빛이 휘는 현상을 탈출 속도 식(뉴턴의 중력)만으로 정확히 설명할 수 있는지 쓰고, 어떤 모델이 필요한지 쓰시오."],
            r"""
- **(1)** $c = \sqrt{\dfrac{2GM}{R}}$ 의 양변을 제곱하여 $R$에 대해 정리하면 **$R = \dfrac{2GM}{c^2}$** (슈바르츠실트 반지름)
- **(2)** 탈출 속도는 **커진다**. 탈출 속도가 빛의 속력보다 커지면, 천체 표면에서 나온 빛은 **천체의 중력을 벗어나지 못하고 밖으로 빠져나올 수 없다**(블랙홀이 된다).
- **(3)** $R = \dfrac{2GM}{c^2}$에서 $R \propto M$이므로 질량이 클수록 블랙홀이 되는 반지름은 **커진다**.
- **(4)** **정확히 설명할 수 없다.** 뉴턴의 중력 모델은 질량이 없는 빛에 작용하는 중력과 실제 휘어짐 각도를 정확히 설명하지 못한다. 이를 정확히 설명하려면 질량이 시공간을 휘게 하고 빛은 휘어진 시공간을 따라 진행한다는 **일반 상대성 이론의 시공간 곡률(시공간의 휨) 모델**이 필요하다.

*채점 포인트: (1) 식 변형을 정확히 수행하는가. (4) 뉴턴 중력의 한계와 일반 상대성 이론의 '시공간의 휨(시공간 곡률) 모델' 필요성을 명시하는가.*
""")


run_sim()
