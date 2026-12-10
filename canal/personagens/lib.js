const K='#16161d',W=7,SK='#f4bf8e',SKD='#d99a68',HR='#5b3417',HRL='#8a5528',HD='#3d220e';
const star=(cx,cy,r)=>{let p='';for(let i=0;i<10;i++){const a=Math.PI/5*i-Math.PI/2,rr=i%2?r*.45:r;p+=(i?'L':'M')+(cx+rr*Math.cos(a)).toFixed(1)+' '+(cy+rr*Math.sin(a)).toFixed(1)}return p+'Z'};
function eye(x,y,o={}){const h=o.big?70:60,w=56,py=o.look||0;
 if(o.closed)return `<path d="M${x-30} ${y+38} Q${x} ${y+6} ${x+30} ${y+38}" fill="none" stroke="${K}" stroke-width="10" stroke-linecap="round"/>`;
 if(o.sad)return `<path d="M${x-30} ${y+30} Q${x} ${y+48} ${x+30} ${y+30}" fill="none" stroke="${K}" stroke-width="9" stroke-linecap="round"/>`;
 let s=`<rect x="${x-w/2}" y="${y}" width="${w}" height="${h}" rx="18" fill="#fff" stroke="${K}" stroke-width="${W}"/>
 <path d="M${x-w/2+4} ${y+h-16} Q${x} ${y+h-2} ${x+w/2-4} ${y+h-16} L${x+w/2-4} ${y+h-8} Q${x} ${y+h+2} ${x-w/2+4} ${y+h-8}Z" fill="#dfe6f2"/>`;
 if(o.star)return s+`<path d="${star(x,y+h/2+2,24)}" fill="#ffd23f" stroke="${K}" stroke-width="4" stroke-linejoin="round"/><circle cx="${x-6}" cy="${y+h/2-6}" r="4" fill="#fff"/>`;
 const ir=o.small?12:19;
 s+=`<circle cx="${x+(o.side||0)}" cy="${y+h/2+4+py}" r="${ir}" fill="#3f8f3a" stroke="${K}" stroke-width="3"/><circle cx="${x+(o.side||0)}" cy="${y+h/2+4+py}" r="${ir*.55}" fill="${K}"/>
 <circle cx="${x+(o.side||0)-ir*.4}" cy="${y+h/2-ir*.3+py}" r="${ir*.38}" fill="#fff"/><circle cx="${x+(o.side||0)+ir*.45}" cy="${y+h/2+ir*.55+py}" r="${ir*.18}" fill="#fff"/>`;
 if(o.half)s+=`<rect x="${x-w/2-4}" y="${y-4}" width="${w+8}" height="${h*0.5}" rx="14" fill="#f4bf8e" stroke="${K}" stroke-width="${W}"/>`;
 return s}
function brow(x,y,rot,col=HD){return `<rect x="${x-30}" y="${y}" width="60" height="15" rx="7" fill="${col}" stroke="${K}" stroke-width="4" transform="rotate(${rot} ${x} ${y+7})"/>`}
const E={
 normal:{eye:{},b:[-4,4,0],m:'smile',arm:[6,-6]},
 choque:{eye:{big:1,small:1},b:[-12,12,-14],m:'o',arm:[140,-140],sweat:1},
 risada:{eye:{closed:1},b:[-6,6,-4],m:'laugh',arm:[20,-20],blush:1},
 choro:{eye:{sad:1},b:[18,-18,0],m:'cry',arm:[-40,40],tears:1},
 raiva:{eye:{look:4},b:[22,-22,6],m:'grr',arm:[30,-30],angry:1},
 estrela:{eye:{star:1},b:[-10,10,-10],m:'laugh',arm:[140,-140],sparkle:1},
 duvida:{eye:{side:-8,look:-4},b:[-22,10,-8],m:'hmm',arm:[12,-70]},
 medo:{eye:{big:1,small:1,look:2},b:[22,-22,-14],m:'onda',arm:[-25,25],sweat:1},
 pensando:{eye:{side:10,look:-14},b:[-4,16,-6],m:'hmm',arm:[10,-150]},
 convencido:{eye:{half:1,side:6},b:[10,-10,6],m:'smirk',arm:[35,-35]}};
function mouth(m){switch(m){
 case'smile':return `<path d="M150 252 Q180 278 212 252" fill="none" stroke="${K}" stroke-width="9" stroke-linecap="round"/><path d="M146 248 l-6 -4 M216 248 l6 -4" stroke="${K}" stroke-width="6" stroke-linecap="round"/>`;
 case'o':return `<rect x="158" y="236" width="46" height="58" rx="22" fill="#6e1626" stroke="${K}" stroke-width="${W}"/><rect x="166" y="270" width="30" height="18" rx="9" fill="#ff6f86"/><rect x="168" y="243" width="26" height="8" rx="4" fill="#fff"/>`;
 case'laugh':return `<path d="M134 236 L228 236 Q224 304 181 304 Q138 304 134 236Z" fill="#6e1626" stroke="${K}" stroke-width="${W}" stroke-linejoin="round"/><path d="M140 239 L222 239 L220 252 L142 252Z" fill="#fff"/><path d="M156 292 Q181 270 206 292 Q194 302 181 302 Q168 302 156 292Z" fill="#ff6f86"/>`;
 case'cry':return `<path d="M140 290 Q148 244 181 244 Q214 244 222 290 Q181 274 140 290Z" fill="#6e1626" stroke="${K}" stroke-width="${W}" stroke-linejoin="round"/><path d="M160 282 Q181 266 202 282" fill="#ff6f86"/>`;
 case'media':return `<rect x="164" y="244" width="34" height="40" rx="16" fill="#6e1626" stroke="${K}" stroke-width="${W}"/><rect x="170" y="266" width="22" height="12" rx="6" fill="#ff6f86"/>`;
 case'hmm':return `<path d="M158 266 Q182 260 208 252" fill="none" stroke="${K}" stroke-width="9" stroke-linecap="round"/>`;
 case'onda':return `<path d="M146 266 q9 -12 18 0 t18 0 t18 0 t18 0" fill="none" stroke="${K}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>`;
 case'smirk':return `<path d="M150 260 Q190 276 216 244" fill="none" stroke="${K}" stroke-width="9" stroke-linecap="round"/><path d="M212 240 l8 -2" stroke="${K}" stroke-width="6" stroke-linecap="round"/>`;
 case'grr':return `<rect x="140" y="244" width="82" height="36" rx="10" fill="#fff" stroke="${K}" stroke-width="${W}"/><path d="M160 244v36M181 244v36M202 244v36M140 262h82" stroke="${K}" stroke-width="3"/>`}}
