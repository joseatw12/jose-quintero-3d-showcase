// Small 3D-to-SVG drawings: the rugged handheld and the gem shapes.
function view(yaw, pitch) {
  const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
  return p => { const x = p[0]*cy + p[2]*sy, z = -p[0]*sy + p[2]*cy; return [x, p[1]*cp - z*sp, p[1]*sp + z*cp]; };
}
function boxFaces(cx, cyy, cz, sx, sy, sz) {
  const x0=cx-sx/2,x1=cx+sx/2,y0=cyy-sy/2,y1=cyy+sy/2,z0=cz-sz/2,z1=cz+sz/2;
  return [
    ['front',[0,0,1],[[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]]],
    ['back',[0,0,-1],[[x1,y0,z0],[x0,y0,z0],[x0,y1,z0],[x1,y1,z0]]],
    ['left',[-1,0,0],[[x0,y0,z0],[x0,y0,z1],[x0,y1,z1],[x0,y1,z0]]],
    ['right',[1,0,0],[[x1,y0,z1],[x1,y0,z0],[x1,y1,z0],[x1,y1,z1]]],
    ['top',[0,1,0],[[x0,y1,z1],[x1,y1,z1],[x1,y1,z0],[x0,y1,z0]]],
    ['bottom',[0,-1,0],[[x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[x0,y0,z1]]]];
}
function device(el, o) {
  const { yaw=0.55, pitch=0.28, h=300, w=300, pal, tilt=-0.0 } = o;
  const rot = view(yaw, pitch), D = 9, F = h * 3.55;
  const ct=Math.cos(tilt), st=Math.sin(tilt);
  const pr = p => { const q = rot([p[0]*ct-p[1]*st, p[0]*st+p[1]*ct, p[2]]); const s = F/(D-q[2]); return [w/2+q[0]*s, h/2-q[1]*s]; };
  let out = '';
  const poly = (pts, fill, stroke, sw) => { out += `<polygon points="${pts.map(p=>pr(p).map(n=>n.toFixed(1)).join(',')).join(' ')}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}" stroke-linejoin="round"/>`; };
  const box = (part, ...d) => { for (const [side, n, pts] of boxFaces(...d)) {
    const c = rot(n), mid = rot(pts.reduce((a,p)=>[a[0]+p[0]/4,a[1]+p[1]/4,a[2]+p[2]/4],[0,0,0]));
    if (c[0]*-mid[0] + c[1]*-mid[1] + c[2]*(D-mid[2]) <= 0) continue;
    const k = pal[part]; const fill = k[side] || k.side || k.front;
    poly(pts, fill, pal.stroke, pal.sw);
  }};
  const quad = (x0,y0,x1,y1,z,fill,stroke='none',sw=0) => poly([[x0,y0,z],[x1,y0,z],[x1,y1,z],[x0,y1,z]], fill, stroke, sw);
  box('body', 0,0,0, 1.18,2.08,0.28);
  box('rail', 0.61,0,0.01, 0.08,1.72,0.24);
  box('rail', -0.61,0,0.01, 0.08,1.72,0.24);
  box('ptt', -0.67,0.28,0.02, 0.06,0.42,0.14);
  box('hood', 0,1.07,0.01, 0.62,0.14,0.22);
  box('lamp', 0,1.16,0.02, 0.44,0.04,0.12);
  quad(-0.49,-0.70,0.49,0.86,0.166, pal.bezel, pal.stroke, pal.sw);
  quad(-0.42,-0.60,0.42,0.77,0.168, pal.screen, pal.stroke, pal.sw*0.6);
  const bars = pal.bars;
  [[0.60,0.40],[0.42,0.62],[0.20,0.34],[0.02,0.66],[-0.18,0.50],[-0.36,0.58]].forEach((b,i)=>quad(-0.33,b[0],-0.33+b[1],b[0]+0.075,0.17,bars[i%bars.length]));
  for (let i=0;i<5;i++) quad(-0.28+i*0.12,-0.87,-0.22+i*0.12,-0.77,0.146, pal.grille);
  for (const [x,y] of [[-0.56,0.99],[0.56,0.99],[-0.56,-0.99],[0.56,-0.99]]) box('bump', x,y,0, 0.22,0.22,0.33);
  el.innerHTML = `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${out}</svg>`;
  return pr;
}
function gem(el, o) {
  const { w=200, h=200, items, stroke='#14151A', sw=2, links=[], spin=0 } = o;
  const rot = view(0.5 + spin, 0.35);
  const P = (p) => { const q = rot(p); return [w/2+q[0]*h/4.2, h/2-q[1]*h/4.2, q[2]]; };
  let out = '';
  for (const [a,b] of links) { const p=P(items[a].at), q=P(items[b].at); out += `<line x1="${p[0]}" y1="${p[1]}" x2="${q[0]}" y2="${q[1]}" stroke="${stroke}" stroke-width="${sw}"/>`; }
  [...items].sort((a,b)=>P(a.at)[2]-P(b.at)[2]).forEach(it => {
    const [cx,cy,cz]=it.at, r=it.r;
    const v=[[cx,cy+r,cz],[cx,cy-r,cz],[cx+r,cy,cz],[cx-r,cy,cz],[cx,cy,cz+r],[cx,cy,cz-r]];
    const tris=[[0,4,2],[0,2,5],[0,5,3],[0,3,4],[1,2,4],[1,5,2],[1,3,5],[1,4,3]];
    tris.map(t=>({p:t.map(i=>P(v[i]))})).map(f=>({...f,z:f.p.reduce((s,p)=>s+p[2],0)/3})).sort((a,b)=>a.z-b.z).slice(4).forEach((f,i)=>{
      out += `<polygon points="${f.p.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join(' ')}" fill="${it.cols[i%it.cols.length]}" stroke="${stroke}" stroke-width="${sw}" stroke-linejoin="round"/>`;
    });
  });
  el.innerHTML = `<svg width="${w}" height="${h}">${out}</svg>`;
}
const PAL =  { stroke:'#14151A', sw:1.8, bezel:'#14151A', screen:'#FFFFFF', grille:'#FFFFFF', bars:['#2B46D9','#FFB84D','#2B46D9','#3FCB93','#9B82F5','#2B46D9'],
    body:{front:'#2B2E38',side:'#14151A',top:'#4A4F5E'}, rail:{front:'#4A4F5E',side:'#2B2E38',top:'#666C7E'}, ptt:{front:'#FFB84D',side:'#E89A24',top:'#FFD58F'},
    hood:{front:'#3A3E4A',side:'#2B2E38',top:'#5A6072'}, lamp:{front:'#7FE3FF',top:'#C4F2FF'}, bump:{front:'#14151A',side:'#0A0B0E',top:'#383C48'} };
