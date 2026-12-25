import {render3d} from '/estilos/tres.js';
const W=1080,H=1920,novo=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const out=novo();document.body.append(out);const O=out.getContext('2d');
const fg=novo(),F=fg.getContext('2d'),bg=novo(),B=bg.getContext('2d');
async function img(svg,css){const i=new Image();i.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(embrulha(svg,css));await i.decode();return i}
const limpa=x=>{x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.filter='none';x.globalCompositeOperation='source-over';x.clearRect(0,0,W,H)};
const camera=(x,p,k=1)=>{const z=1+(p.zoom-1)*k;x.setTransform(z,0,0,z,540-540*z+p.treme*k,1250-1250*z+p.treme*.6*k)};
const guardado={};const fundo=async(id,f)=>guardado[id]??=await f();
// título com entrada letra a letra
function titulo(x,txt,p,{f,tam=120,y=300,cor='#fff',borda,lb=24,sombra,gira=0,passo=.035,larg=940}){
 x.save();x.font=`${tam}px ${f}`;while(x.measureText(txt).width>larg){tam-=4;x.font=`${tam}px ${f}`}
 x.textBaseline='alphabetic';x.lineJoin='round';let X=540-x.measureText(txt).width/2;
 const ls=[...txt].map((c,i)=>{const w=x.measureText(txt.slice(0,i+1)).width-x.measureText(txt.slice(0,i)).width,o={c,x:X+w/2,k:outBack(seg(p.t,.05+i*passo,.3+i*passo)),i};X+=w;return o});x.textAlign='center';
 for(const fase of[sombra&&(l=>{x.fillStyle=sombra;x.fillText(l.c,9,11)}),borda&&(l=>{x.strokeStyle=borda;x.lineWidth=lb;x.strokeText(l.c,0,0)}),l=>{x.fillStyle=typeof cor==='function'?cor(l.i):cor;x.fillText(l.c,0,0)}])if(fase)for(const l of ls){if(l.k<=0)continue;x.save();x.translate(l.x,y-70+4*Math.sin(p.t*4+l.i));x.scale(l.k,l.k);x.rotate(gira*(l.i%2?1:-1));fase(l);x.restore()}
 x.restore()}
// ---------- shaders ----------
const glc=novo(),gl=glc.getContext('webgl',{preserveDrawingBuffer:true,premultipliedAlpha:false});
const VS='attribute vec2 a;varying vec2 v;void main(){v=a*.5+.5;gl_Position=vec4(a,0.,1.);}';
const COM=`precision highp float;varying vec2 v;uniform sampler2D F,B;uniform float t,s,q;const vec2 R=vec2(1080.,1920.);
float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*7.13);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,r=0.;for(int i=0;i<5;i++){r+=a*n(p);p=p*2.03+17.;a*=.5;}return r;}
float L(vec3 c){return dot(c,vec3(.3,.59,.11));}
vec3 sat(vec3 c,float k){return clamp(mix(vec3(L(c)),c,k),0.,1.);}
vec4 f(vec2 p){return texture2D(F,p/R);}vec3 b(vec2 p){return texture2D(B,p/R).rgb;}
vec3 cena(vec2 p){vec4 c=f(p);return c.rgb+b(p)*(1.-c.a);}
mat2 rot(float a){return mat2(cos(a),-sin(a),sin(a),cos(a));}
float ponto(vec2 p,float T,float a){vec2 g=fract(rot(a)*p/T)-.5;return length(g);}
`;
const SH={
papel:`void main(){vec2 p=v*R;vec3 c=cena(p);float g=fb(p*.045)-.5,fi=n(vec2(p.x*.5+n(p*.02)*40.,p.y*.05))-.5;c*=1.+.13*g+.07*fi+.05*(h(p)-.5);c*=1.-.35*pow(length(v-.5)*1.25,3.);gl_FragColor=vec4(c,1.);}`,
giz:`void main(){vec2 p=v*R;p+=2.5*vec2(n(p*.03+s*9.)-.5,n(p*.03+50.+s*9.)-.5);float m=fb(p*.004+3.),e=fb(vec2(p.x*.02+p.y*.008,p.y*.003)*2.);vec3 q0=vec3(.105,.2,.165)*(.85+.4*m)+.05*e;
 vec4 A=f(p);vec3 a=texture2D(B,p/R).rgb;vec3 c=A.rgb+a*(1.-A.a);float al=L(abs(c-vec3(.114,.2,.169)))*1.5;float gr=smoothstep(.22,.62,n(p*.55+s*31.)*.6+h(floor(p*.5)+s)*.25+.25*smoothstep(.2,.8,al));
 float hat=.72+.28*smoothstep(.3,.6,n(rot(.8)*p*vec2(.02,.22)));float claro=smoothstep(.55,.85,L(c));gr*=mix(hat,1.,claro);gl_FragColor=vec4(mix(q0,c*1.12+.03,clamp(gr*smoothstep(.02,.12,al),0.,1.)),1.);}`,
manga:`vec3 tom(float l,vec2 p){float d=ponto(p,11.,.785);if(l<.2)return vec3(.05);if(l>.8)return vec3(.98);float r=mix(.62,.12,smoothstep(.2,.8,l));return vec3(smoothstep(r-.06,r+.06,d))*.93+.05;}
 void main(){vec2 p=v*R;vec4 A=f(p);float lf=L(A.rgb/max(A.a,.001));vec3 cf=lf<.13?vec3(.04):tom(clamp(lf*1.08,0.,1.),p);
 float lb=L(b(p));vec3 cb=lb<.14?vec3(.25):tom(clamp(lb*.6+.36,0.,1.),p);
 vec2 d=p-vec2(560.,1010.);float an=atan(d.y,d.x),r=length(d);float k=n(vec2(an*46.,s*77.))*.65+n(vec2(an*130.,s*33.))*.35;float ini=430.+260.*n(vec2(an*20.,s*50.));float li=smoothstep(.5,.54,k+.00016*(r-ini))*smoothstep(ini,ini+60.,r);
 vec3 raio=vec3(1.-li);cb=mix(cb,raio,q);float o=0.;for(int i=0;i<12;i++){float a=float(i)*.5236;o=max(o,f(p+13.*vec2(cos(a),sin(a))).a);}cb=mix(cb,vec3(1.),o);
 vec3 c=cf*A.a+cb*(1.-A.a);c*=.97+.03*h(p);gl_FragColor=vec4(c,1.);}`,
hq:`void main(){vec2 p=v*R;float ab=5.+13.*q;vec4 A=f(p);vec3 A3=vec3(f(p+vec2(ab,0)).r,A.g,f(p-vec2(ab,3.)).b);float aa=max(A.a,max(f(p+vec2(ab,0)).a,f(p-vec2(ab,3.)).a));
 vec3 b0=vec3(b(p+vec2(ab*1.6,0)).r,b(p).g,b(p-vec2(ab*1.6,0)).b);float l=L(b0);vec3 duo=mix(vec3(.11,.03,.34),vec3(.93,.12,.52),smoothstep(.05,.5,l));duo=mix(duo,vec3(.1,.85,.95),smoothstep(.48,.78,l));duo=mix(duo,vec3(1.,.93,.35),smoothstep(.8,.97,l));
 vec3 cb=mix(duo,sat(b0,1.5),.25);float g=ponto(p,19.,.4);float rr=.62*smoothstep(1.1,.0,v.y+.25*n(p*.003));cb=mix(cb,cb*vec3(.3,.12,.75),1.-smoothstep(rr-.05,rr+.05,g));
 float o=0.;for(int i=0;i<14;i++){float a=float(i)*.4488;o=max(o,f(p+15.*vec2(cos(a),sin(a))).a);}float so=f(p+vec2(-34.,26.)).a;vec3 c=mix(cb,vec3(.0,.88,.95),so);c=mix(c,vec3(1.),o);
 vec3 cf=sat(A3/max(aa,.001),1.45);float lf=L(cf);float g2=ponto(p,12.,.785);float r2=.5*(1.-smoothstep(.15,.95,lf-.3*(v.x-.5)));cf=mix(cf,cf*vec3(.72,.25,.55),(1.-smoothstep(r2-.07,r2+.07,g2))*step(.12,lf));c=mix(c,cf,aa);
 c*=.96+.08*n(p*.4);gl_FragColor=vec4(c,1.);}`,
aquarela:`vec3 le(vec2 p,vec2 o){return cena(p+o);}
 void main(){vec2 p=v*R;vec2 w=vec2(fb(p*.012+s*3.)-.5,fb(p*.012+40.+s*3.)-.5)*22.+vec2(n(p*.09)-.5,n(p*.09+9.)-.5)*7.;vec4 A=f(p+w*.35);vec3 bb=vec3(0.);for(int i=0;i<10;i++){float a=float(i)*2.4,r=3.+float(i)*2.6;bb+=b(p+w*1.7+r*vec2(cos(a),sin(a)));}bb/=10.;
 vec3 nit=b(p+w*1.7);float bo=length(bb-nit);bb=mix(bb,vec3(1.,.985,.95),.36+.42*(fb(p*.006+7.)-.35));bb*=1.-.22*smoothstep(.05,.4,bo);
 vec3 cf=A.rgb/max(A.a,.001);float pg=fb(p*.011+90.);vec3 med=vec3(0.);float ma=0.;for(int i=0;i<8;i++){float a=float(i)*.785;vec4 k=f(p+w*.35+11.*vec2(cos(a),sin(a)));med+=k.rgb;ma+=k.a;}med/=max(ma,.001);float bf=length(med-cf);
 cf=mix(cf,vec3(1.,.985,.95),clamp(.1+.62*(pg-.3),0.,.5));cf*=1.-.35*smoothstep(.08,.5,bf);cf*=1.-.12*(1.-ma/8.);vec3 c=mix(bb,cf,A.a);
 vec3 pp=vec3(.985,.968,.93);vec2 e=min(v,1.-v)*R;float bd=min(e.x,e.y)+90.*(fb(p*.01)-.5);float md=smoothstep(48.,72.,bd);float rev=fb(p*.005+2.)+.35*length(v-vec2(.45,.35));float K=smoothstep(rev-.03,rev+.03,q*1.5);float poca=smoothstep(.0,.05,abs(rev-q*1.5));c*=mix(.8,1.,poca);md*=K;md=max(md,0.);
 c=mix(pp,c,md);float gr=fb(p*.16)-.5;c*=1.+.17*gr;gl_FragColor=vec4(c,1.);}`};
const progs={};function shader(id,p,q=0,s=0){let P=progs[id];if(!P){P=gl.createProgram();for(const[ty,src]of[[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,COM+SH[id]]]){const o=gl.createShader(ty);gl.shaderSource(o,src);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(id+gl.getShaderInfoLog(o));gl.attachShader(P,o)}gl.linkProgram(P);progs[id]=P;
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW)}
 gl.useProgram(P);const a=gl.getAttribLocation(P,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
 gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
 [fg,bg].forEach((c,i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,progs['tx'+i]??=gl.createTexture());gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c);for(const k of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.uniform1i(gl.getUniformLocation(P,'FB'[i]),i)});
 gl.uniform1f(gl.getUniformLocation(P,'t'),p.t);gl.uniform1f(gl.getUniformLocation(P,'s'),s);gl.uniform1f(gl.getUniformLocation(P,'q'),q);gl.viewport(0,0,W,H);gl.drawArrays(gl.TRIANGLES,0,3);limpa(O);O.drawImage(glc,0,0)}
async function camadas(p,{tr=x=>x,trB=tr,css='',id,kb=1,sombra=true}){const fi=await fundo('bg'+id,()=>img(trB(fundoSvg()),css));limpa(B);camera(B,p,.55*kb);B.drawImage(fi,-40,-60,1160,2062);
 const im=await img(tr((sombra?svgSombra(p):'')+svgCae(p)+svgCao(p)+svgFx(p)),css);limpa(F);camera(F,p);F.drawImage(im,0,0);F.setTransform(1,0,0,1,0,0)}
function balao(x,txt,p,t0,{cx=790,cy=560,r=200,f,cor,fundo:fu,borda='#16161d',tam=130,rot=-.12}){const k=outBack(seg(p.t,t0,t0+.18))*(1-seg(p.t,t0+.75,t0+.9));if(k<=0)return;x.save();x.translate(cx,cy);x.rotate(rot);x.scale(k,k);x.beginPath();for(let i=0;i<28;i++){const a=i/28*6.283,q=i%2?r*.72:r*(1+.16*rnd(i));x[i?'lineTo':'moveTo'](Math.cos(a)*q*1.25,Math.sin(a)*q*.8)}x.closePath();x.fillStyle=fu;x.strokeStyle=borda;x.lineWidth=14;x.lineJoin='round';x.fill();x.stroke();x.font=`${tam}px ${f}`;x.textAlign='center';x.textBaseline='middle';x.lineWidth=20;x.strokeText(txt,0,6);x.fillStyle=cor;x.fillText(txt,0,6);x.restore()}
const PAL=['#16161d','#2a2438','#4a3428','#5b3417','#8a5528','#a8693a','#c98a52','#d99a68','#e8c48a','#f4bf8e','#ffe0b0','#ffffff','#dfe6f2','#a9b8d0','#ff8a1f','#e06d0c','#e8463c','#ff5d73','#ff9fb0','#6e1626','#ffd23f','#fff3a0','#1f3478','#2c4a9e','#3d63c4','#5ad1ff','#7fd0ff','#b0e6ff','#e0f6ff','#1f6b38','#3fae4a','#56c45e','#8be08a'].map(hex);
const quant=(d,dith)=>{for(let i=0;i<d.data.length;i+=4){if(d.data[i+3]<118){d.data[i+3]=0;continue}d.data[i+3]=255;const px=i/4,x=px%135,y=px/135|0,o=dith?[[-7,1],[5,-3]][y%2][x%2]*.9:0;let m=1e9,k;for(const c of PAL){const e=(d.data[i]+o-c[0])**2*.9+(d.data[i+1]+o-c[1])**2*1.2+(d.data[i+2]+o-c[2])**2*.8;if(e<m){m=e;k=c}}d.data.set(k,i)}return d};
const fx3d=(x,c)=>{limpa(x);x.drawImage(c,0,0)};
const ESTILOS={
cartoon:{fps:30,async f(p){await camadas(p,{id:'cartoon'});limpa(O);O.drawImage(bg,0,0);
  const a=seg(p.t,2.3,2.5)*(1-seg(p.t,3.2,3.6));if(a>0){O.save();O.translate(560,960);O.rotate(p.t*.5);O.globalAlpha=a*.92;for(let i=0;i<18;i++){O.fillStyle=i%2?'#ffd23f':'#ff9d2e';O.beginPath();O.moveTo(0,0);O.arc(0,0,1500,i/18*6.283,(i+1)/18*6.283);O.fill()}O.restore()}
  if(p.corre>.2&&p.dx<1300&&p.t>.6){O.strokeStyle='#fff';O.lineCap='round';for(let i=0;i<5;i++){O.lineWidth=10+4*rnd(i);const y=1200+i*80,x=p.dx+240+60*rnd(i+Math.floor(p.t*15));O.beginPath();O.moveTo(x,y);O.lineTo(x+240*p.corre,y);O.stroke()}}
  O.drawImage(fg,0,0);titulo(O,'CARTOON',p,{f:'Erica',tam:190,cor:'#ffd23f',borda:'#16161d',lb:36,gira:.05,y:330})}},
blocos:{fps:30,f(p){fx3d(O,render3d('blocos',p));titulo(O,'3D BLOCOS',p,{f:'Outfit',tam:170,cor:'#fff',sombra:'rgba(10,50,110,.45)',y:320})}},
massinha:{fps:12,f(p){const c=render3d('massinha',p);fx3d(O,c);
  F.setTransform(1,0,0,1,0,0);limpa(F);F.filter='blur(9px)';F.drawImage(c,0,0);F.filter='none';F.globalCompositeOperation='destination-in';const g=F.createLinearGradient(0,0,0,H);[[0,1],[.3,.35],[.42,0],[.84,0],[.96,1]].forEach(([a,b])=>g.addColorStop(a,`rgba(0,0,0,${b})`));F.fillStyle=g;F.fillRect(0,0,W,H);O.drawImage(fg,0,0);
  const v=O.createRadialGradient(540,960,600,540,960,1250);v.addColorStop(0,'rgba(60,25,0,0)');v.addColorStop(1,'rgba(60,25,0,.5)');O.fillStyle=v;O.fillRect(0,0,W,H);O.fillStyle=`rgba(255,240,200,${.05*rnd(p.t*12+3)})`;O.fillRect(0,0,W,H);
  titulo(O,'MASSINHA',p,{f:'Erica',tam:180,cor:i=>['#ff6f61','#ffd23f','#7ed08a','#6bb7ff'][i%4],sombra:'rgba(60,25,0,.5)',borda:'#fff4e0',lb:14,gira:.07,y:320})}},
papel:{fps:10,async f(p){const k=Math.round(p.t*10);p.crot+=(rnd(k)-.5)*2;p.drot+=(rnd(k+99)-.5)*2;
  const tr=s=>recolorir(s,o=>{if(!o.fill||o.fill==='none')return o.sw>15&&o.stroke===K?{stroke:'#f6e6c6'}:{};if(o.stroke&&o.sw>=5)return{stroke:mix(o.fill[0]==='#'?o.fill:'#8fd8ff','#ffffff',.45),'stroke-width':3.5};return{}});
  const sm='filter:drop-shadow(2px 5px 3px rgba(40,20,10,.5))';await camadas(p,{id:'papel',tr,css:`rect[stroke],path[stroke][fill],circle[stroke]{${sm}} rect[width="1080"]{filter:none}`});
  const f2=novo();const x=f2.getContext('2d');x.filter='drop-shadow(16px 26px 14px rgba(40,20,10,.5))';x.drawImage(fg,0,0);limpa(F);F.drawImage(f2,0,0);
  F.filter='drop-shadow(5px 9px 5px rgba(40,20,10,.5))';titulo(F,'PAPEL',p,{f:'Bold1',tam:130,cor:i=>['#e8463c','#2c5ec4','#f2a71b','#2f9a57','#d94f7a'][i],borda:'#fffaf0',lb:26,gira:.08,y:350});shader('papel',p)}},
pixel:{fps:12,async f(p){p.treme=Math.round(p.treme/8)*8;await camadas(p,{id:'pixel',kb:0});limpa(O);O.imageSmoothingEnabled=false;
  for(const[c,d]of[[bg,1],[fg,0]]){const m=novo(270,480),mx=m.getContext('2d');mx.imageSmoothingQuality='high';mx.drawImage(c,0,0,270,480);const q=novo(135,240),x=q.getContext('2d');x.drawImage(m,0,0,135,240);x.putImageData(quant(x.getImageData(0,0,135,240),d),0,0);O.drawImage(q,0,0,W,H)}
  const q=novo(135,240),x=q.getContext('2d');x.font='16px Silk';x.textAlign='center';for(const[a,b,c]of[[-1,0],[1,0],[0,-1],[0,1],[1,1],[2,2],[0,0,'#ffd23f']]){x.fillStyle=c||'#16161d';x.fillText('PIXEL ART',67+a,36+b-Math.round(20*(1-outC(seg(p.t,0,.4)))))}
  x.font='8px Silk';x.textAlign='left';const hud=(s,X,Y)=>{x.fillStyle='#16161d';x.fillText(s,X+1,Y+1);x.fillStyle='#fff';x.fillText(s,X,Y)};hud('CAE  '+String(p.estouro>0?Math.min(16,Math.ceil(p.estouro*16))*100:0).padStart(5,'0'),8,14);x.textAlign='right';hud('1-1',127,14);
  const d=x.getImageData(0,0,135,240);for(let i=3;i<d.data.length;i+=4)d.data[i]=d.data[i]>110?255:0;x.putImageData(d,0,0);O.drawImage(q,0,0,W,H);O.fillStyle='rgba(0,0,0,.07)';for(let y=0;y<H;y+=8)O.fillRect(0,y+6,W,2)}},
giz:{fps:12,async f(p){const bd='#1d332b',lin='#f3efe2';const tr=(a,dur)=>s=>recolorir(s.replace(/<defs>[\s\S]*?<\/defs>/g,m=>m.includes('clipPath')?m:''),o=>{const k=ioS(seg(p.t,a+(o.i%40)*.012,a+dur+(o.i%40)*.012));const r={};
    if(o.fill==='url(#ceu)')return{fill:bd};const esc=o.fill&&o.fill[0]==='#'&&L3(o.fill)<40;
    if(o.fill&&o.fill!=='none'){r.fill=esc?mix(o.fill,bd,.75):mix(o.fill,bd,.2);r['fill-opacity']=k.toFixed(2)}
    if(o.stroke&&o.stroke!=='none'){r.stroke=hex(o.stroke).reduce((a,b)=>a+b)<150?lin:o.stroke;if(k<1){r.pathLength=1;r['stroke-dasharray']=1;r['stroke-dashoffset']=(1-k).toFixed(3)}}return r});
  if(p.t<2)delete guardado.bggiz;await camadas(p,{id:'giz',tr:tr(.05,.45),trB:tr(.15,1.1),kb:.6,sombra:false});
  titulo(F,'Quadro de giz',p,{f:'Mao',tam:150,cor:'#fff6d8',y:330,passo:.05});shader('giz',p,0,rnd(Math.round(p.t*6)))}},
manga:{fps:12,async f(p){await camadas(p,{id:'manga',sombra:false});const q=p.t>1.05&&p.t<1.6||p.t>2.2&&p.t<3.3?1:0;shader('manga',p,q,rnd(Math.round(p.t*12)));
  balao(O,'VUPT!',p,1.05,{cx:790,cy:640,r:200,f:'Erica',cor:'#fff',fundo:'#fff',tam:115});balao(O,'POOOW!',p,2.45,{cx:785,cy:560,r:215,f:'Erica',cor:'#fff',fundo:'#16161d',tam:105,rot:-.1});
  O.strokeStyle='#fff';O.lineWidth=70;O.strokeRect(0,0,W,H);O.strokeStyle='#0c0c10';O.lineWidth=12;O.strokeRect(38,38,W-76,H-76);titulo(O,'MANGÁ',p,{f:'Erica',tam:210,cor:'#0c0c10',borda:'#fff',lb:34,y:330})}},
hq:{fps:12,async f(p){await camadas(p,{id:'hq',sombra:false,trB:s=>s.replaceAll('#ffd23f','#ffffff')});const q=Math.max(1-seg(p.t,0,.3),p.t>2.4?1-seg(p.t,2.4,2.8):0,p.t>1.05?.6*(1-seg(p.t,1.05,1.35)):0);shader('hq',p,q);
  balao(O,'BAM!',p,2.45,{cx:785,cy:560,r:215,f:'Erica',cor:'#ffe93b',fundo:'#ff2e88',tam:140});
  for(const[c,d]of[['#00e5ff',-9-20*q],['#ff2e88',9+20*q]]){O.save();O.translate(d,d*.5);titulo(O,'HQ POP',p,{f:'Erica',tam:220,cor:c,y:340});O.restore()}titulo(O,'HQ POP',p,{f:'Erica',tam:220,cor:'#fff',borda:'#16161d',lb:14,y:340})}},
neon:{fps:30,async f(p){limpa(B);const g=B.createLinearGradient(0,0,0,1330);g.addColorStop(0,'#07021c');g.addColorStop(.7,'#2a0a52');g.addColorStop(1,'#7a1470');B.fillStyle=g;B.fillRect(0,0,W,H);for(let i=0;i<90;i++){B.fillStyle=`rgba(255,255,255,${.3+.6*Math.abs(Math.sin(p.t*2+i))})`;B.fillRect(rnd(i)*W,rnd(i+200)*1000,4,4)}
  B.save();B.beginPath();for(let i=0;i<14;i++){const y=560+i*58;B.rect(0,y,W,58-i*3.4)}B.clip();const s=B.createLinearGradient(0,560,0,1260);s.addColorStop(0,'#ffe14d');s.addColorStop(.5,'#ff5d8f');s.addColorStop(1,'#c22bff');B.fillStyle=s;B.beginPath();B.arc(560,930,380,0,6.3);B.fill();B.restore();
  B.fillStyle='#0a0322';B.fillRect(0,1330,W,H);B.strokeStyle='#ff3fd0';B.lineWidth=5;B.beginPath();for(let i=-14;i<=14;i++){B.moveTo(540+i*60,1330);B.lineTo(540+i*420,H)}for(let i=0;i<14;i++){const z=(i+(p.t*3)%1)/14,y=1330+590*z**2.4;B.moveTo(0,y);B.lineTo(W,y)}B.stroke();
  const viv=c=>{const a=hex(c),mx=Math.max(...a),mn=Math.min(...a);return'#'+a.map(v=>Math.round(clamp((v-mn*.75)/(mx-mn*.75||1))*255).toString(16).padStart(2,'0')).join('')};
  const tr=s=>recolorir(s,o=>{if(!o.fill||o.fill==='none')return{stroke:o.stroke===K?'#bffcff':o.stroke&&viv(o.stroke)};const c=o.fill;if(!o.stroke)return{fill:c==='#fff'||c==='#ffffff'?'#e9fbff':mix(viv(c),'#0a0322',.45)};return{fill:mix(c,'#0d0426',.86),stroke:viv(c),'stroke-width':Math.max(4,o.sw*.85)}});
  const im=await img(tr(svgCae(p)+svgCao(p)+svgFx(p)));limpa(F);camera(F,p);F.drawImage(im,0,0);
  const pis=p.t<.5&&rnd(Math.floor(p.t*20))<.45?.25:1;F.setTransform(1,0,0,1,0,0);F.globalAlpha=pis;F.font='190px Tektur';F.textAlign='center';F.lineWidth=12;F.lineJoin='round';F.strokeStyle='#19f0ff';F.strokeText('NEON',540,300);F.lineWidth=3;F.strokeStyle='#fff';F.strokeText('NEON',540,300);F.globalAlpha=1;
  limpa(O);O.drawImage(bg,0,0);O.globalCompositeOperation='lighter';O.filter='blur(22px)';O.globalAlpha=.35;O.drawImage(bg,0,0);O.filter='none';O.globalCompositeOperation='source-over';O.globalAlpha=.45;O.save();O.translate(0,2*(CHAO+30));O.scale(1,-1);O.filter='blur(5px)';O.drawImage(fg,0,0);O.restore();O.filter='none';O.globalAlpha=1;O.drawImage(fg,0,0);O.globalCompositeOperation='lighter';for(const[b,a]of[[8,.75],[34,.8]]){O.filter=`blur(${b}px)`;O.globalAlpha=a;O.drawImage(fg,0,0)}O.filter='none';O.globalCompositeOperation='source-over';O.globalAlpha=1}},
aquarela:{fps:10,async f(p){const tr=s=>recolorir(s,o=>o.stroke===K?{stroke:'#4a3040','stroke-width':Math.max(2,o.sw*(o.fill&&o.fill!=='none'?.42:.7))}:{});await camadas(p,{id:'aquarela',tr,trB:s=>recolorir(s,o=>o.stroke!==K?{}:o.fill&&o.fill!=='none'?{stroke:mix(o.fill,'#3a2a50',.28),'stroke-width':5}:{stroke:'#8a6a60','stroke-width':6})});
  titulo(F,'Aquarela',p,{f:'Serifa',tam:180,cor:'#3b5fa8',y:340});shader('aquarela',p,outC(seg(p.t,-.15,1.1)),rnd(Math.round(p.t*5)))}}};
const L3=c=>{const a=hex(c);return a[0]*.3+a[1]*.59+a[2]*.11};
await Promise.all([...document.fonts].map(f=>f.load()));
window.quadro=async(id,f)=>{const e=ESTILOS[id],t=Math.floor(f/30*e.fps+1e-6)/e.fps;await e.f(pose(t));return out.toDataURL('image/jpeg',.93)};
window.estilos=Object.fromEntries(Object.entries(ESTILOS).map(([k,e])=>[k,e.fps]));window.pronto=true;
