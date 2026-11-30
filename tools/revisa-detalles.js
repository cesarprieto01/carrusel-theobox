// Revisa la sección TheoBox: texto recortado o que se sale, y piezas que cruzan el borde de su card.
(async()=>{
  const sec=document.getElementById('tbx'); sec.classList.remove('pre');
  const tel=sec.closest('.telefono'); if(tel) tel.scrollTop+=sec.getBoundingClientRect().top-tel.getBoundingClientRect().top-30;
  document.querySelectorAll('#tbx .tbx-card,#tbx .pg').forEach(c=>{c.style.opacity='';c.style.transform=''});
  const out=[];
  const name=e=>(e.className&&e.className.baseVal===undefined?e.className:e.tagName)+' "'+(e.textContent||'').trim().slice(0,28)+'"';
  // 1) texto: se corta (overflow) o se sale de su caja
  sec.querySelectorAll('*').forEach(e=>{
    const cs=getComputedStyle(e); if(cs.display==='none'||cs.visibility==='hidden')return;
    const hasText=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
    if(!hasText)return;
    if(e.scrollWidth>e.clientWidth+1&&cs.overflowX!=='visible') out.push('TEXTO CORTADO (ancho) '+name(e)+' '+e.scrollWidth+'>'+e.clientWidth);
    if(e.scrollHeight>e.clientHeight+1&&cs.overflowY!=='visible') out.push('TEXTO CORTADO (alto) '+name(e)+' '+e.scrollHeight+'>'+e.clientHeight);
    const card=e.closest('.sq,.tbx-card,.pg,.prod'); if(card&&card!==e){ const a=card.getBoundingClientRect(), b=e.getBoundingClientRect();
      if(b.right>a.right+1||b.left<a.left-1||b.bottom>a.bottom+1||b.top<a.top-1) out.push('TEXTO FUERA DE SU CARD '+name(e)); }
  });
  // 2) contenedores que esconden texto (no cuenta imágenes recortadas a propósito con object-fit/scale)
  sec.querySelectorAll('*').forEach(e=>{ const cs=getComputedStyle(e); if(!(cs.overflowY==='hidden'||cs.overflowY==='clip')||cs.display==='-webkit-box')return;
    const a=e.getBoundingClientRect(); e.querySelectorAll('*').forEach(t=>{ if(![...t.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))return; if(getComputedStyle(t).display==='none')return;
      const b=t.getBoundingClientRect(); if(b.bottom>a.bottom+1||b.right>a.right+1||b.top<a.top-1) out.push('TEXTO ESCONDIDO '+name(t)+' dentro de '+(e.className||e.tagName)); }); });
  // 3) figuras: se mide lo que se ve (píxeles no transparentes), no la caja de la imagen
  const caja=await Promise.all([...sec.querySelectorAll('img')].filter(i=>/fig-|theobox-frente/.test(i.getAttribute('src')||'')).map(async i=>{
    const src=i.currentSrc||i.src; window.__alfa=window.__alfa||{}; if(!window.__alfa[src]){ const im=new Image(); im.src=src; await im.decode(); const c=document.createElement('canvas'); c.width=im.naturalWidth; c.height=im.naturalHeight;
      const g=c.getContext('2d'); g.drawImage(im,0,0); const d=g.getImageData(0,0,c.width,c.height).data; let x0=c.width,y0=c.height,x1=0,y1=0;
      for(let y=0;y<c.height;y+=2)for(let x=0;x<c.width;x+=2){ if(d[(y*c.width+x)*4+3]>40){ if(x<x0)x0=x; if(x>x1)x1=x; if(y<y0)y0=y; if(y>y1)y1=y; } }
      window.__alfa[src]=[x0/c.width,y0/c.height,x1/c.width,y1/c.height]; }
    const [fx0,fy0,fx1,fy1]=window.__alfa[src], r=i.getBoundingClientRect(); return {i,v:{left:r.left+fx0*r.width,top:r.top+fy0*r.height,right:r.left+fx1*r.width,bottom:r.top+fy1*r.height}}; }));
  const row=document.getElementById('tbxRow'), rr=row&&row.getBoundingClientRect();
  caja.forEach(({i,v})=>{ if(getComputedStyle(i).opacity==='0'||!i.offsetParent)return; const id=i.closest('[data-id]')?.dataset.id||i.className;
    const cd=i.closest('.tbx-card,.pg'); if(rr&&cd&&row.contains(cd)){ const b=cd.getBoundingClientRect(); if(b.left<rr.left+15||b.right>rr.right-15)return; }  // solo cards que se ven enteras
    // recortada por un contenedor que no deja ver lo que se sale
    let p=i.parentElement; while(p&&p!==sec.parentElement){ const cs=getComputedStyle(p); if(cs.overflowX!=='visible'||cs.overflowY!=='visible'){ const a=p.getBoundingClientRect(); const L=[];
        if(v.top<a.top-1)L.push('arriba '+Math.round(a.top-v.top)); if(v.bottom>a.bottom+1)L.push('abajo '+Math.round(v.bottom-a.bottom));
        const horiz=p.id!=='tbxRow'; if(horiz&&v.left<a.left-1)L.push('izq '+Math.round(a.left-v.left)); if(horiz&&v.right>a.right+1)L.push('der '+Math.round(v.right-a.right));
        if(L.length){ out.push('FIGURA RECORTADA '+(i.getAttribute('src')||'').split('/').pop()+' en '+id+' por '+(p.id||p.className)+': '+L.join(', ')); break; } }
      p=p.parentElement; }
    // se sale por los lados de su card (salir por arriba es a propósito en C1/B3/C3/C4)
    const card=i.closest('.sq,.pg,.prod,.pr'); if(card){ const a=card.getBoundingClientRect(); const L=[]; if(v.left<a.left-1)L.push('izq '+Math.round(a.left-v.left)); if(v.right>a.right+1)L.push('der '+Math.round(v.right-a.right)); if(v.bottom>a.bottom+1)L.push('abajo '+Math.round(v.bottom-a.bottom));
      if(L.length) out.push('FIGURA SE SALE DE SU CARD '+(i.getAttribute('src')||'').split('/').pop()+' en '+id+': '+L.join(', ')); } });
  return out.length?out:['sin problemas'];
})()
