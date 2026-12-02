"""Opción C de la sección TheoBox: contexto del parlante + galería de Theolings (feedback de César, 30 nov 2026).
C1 · A con galería grande: la cabecera de A tal cual (qué es + Shop now) y cards altas donde la figura sale de la card.
C2 · Páginas: carrusel paginado — qué es TheoBox → cómo funciona → los 9 Theolings → llévala a casa.
C3 · Card de producto + estante: la TheoBox con su Theoling, qué es y Shop now; debajo, el estante de figuras.
C4 · Theoling + TheoBox = historia: la mecánica en una línea y la galería debajo.
D1 · Colección: cards de producto altas (foto o figura + nombre + su historia + CTA), a partir del borrador de McFly Product Lab.
La usa tools/build.py; reutiliza piezas de opcion_b (muelles, aviso del navegador, analytics)."""
import json
import opcion_b as B

VARIANTES = ["c2", "c3", "c4", "d1"]          # C1 se arma desde la sección A en build.py
ALTOS = {"c1": 400, "c1b": 305, "d1": 400, "e": 416}                      # C1 es 60 pt más alta que A; el resto mide lo mismo que A (340)
FIGS, MET, CORTO, LARGO, EXT = B.FIGS, B.MET, B.CORTO, B.LARGO, B.EXT
BOX = "assets/theobox/theobox-frente.webp"
fig = lambda f: f"assets/theobox/fig-{f}.webp"
q = lambda d: json.dumps(d, ensure_ascii=False)


def coloca(f, h, cx, pies):
    """estilo para una figura de alto h con los pies en (cx, pies), corrigiendo el margen de cada imagen"""
    k, pie = MET[f]
    H = round(h * k, 1)
    return f"left:{round(cx - H / 2, 1)}px;top:{round(pies - H * pie, 1)}px;width:{H}px;height:{H}px"


def tile(f, pos, h, abajo=6):
    k, pie = MET[f]
    return (f'<button class="tbx-card fig" data-id="{f}" data-pos="{pos}" data-dest="theobox_web" aria-label="{LARGO[f]}, Theoling figure. Opens in your browser">'
            f'<span class="sq"><span class="bg"><span class="cv"></span></span><img class="fg" data-k="{k}" style="height:{h}px;bottom:{round(abajo - (1 - pie) * h)}px;transform-origin:50% {round(pie * 100)}%" src="{fig(f)}" alt="" draggable="false"></span></button>')


# ======================= C1 · A con galería grande =======================
# en C1 San Miguel se mide con las alas; se agranda para que el cuerpo se vea del tamaño de los demás
MET_C1 = {f: (round(k * (1.16 if f == "archangel_michael" else 1), 3), pie) for f, (k, pie) in MET.items()}


def c1_ordena(html):
    """Mismo orden que A: How it works, los 9 Theolings y Bring TheoBox home al final.
    How it works muestra la mecánica (Theoling que baja al aro del parlante); la final, el parlante con Jesus para vender la TheoBox."""
    import re
    fin = ('<button class="tbx-card dbl home" data-id="complete_box" data-pos="11" data-dest="theobox_web" aria-label="Bring TheoBox home: the speaker and its Theolings. Choose yours. Opens in your browser">'
           '<span class="sq"><span class="tx"><b>Bring<br>TheoBox home</b><span class="p">The Bible story speaker</span><span class="btn">Choose yours' + EXT + '</span></span>'
           '<span class="halo2"></span><img class="hb" src="' + BOX + '" alt=""><span class="hr"></span>'
           f'<img class="hf1" src="{fig("jesus")}" alt="" style="{coloca("jesus", 60, 202, 80)}"></span>'
           '<span class="lb">Shop TheoBox' + EXT + '</span></button>')
    # How it works: sin foto recortada. El parlante en el suelo de la card y un Theoling que sale por arriba,
    # como las figuras; al verse la card, la figura baja al aro y este se enciende (así se explica cómo funciona)
    # How it works: sin parlante (ya está en la cabecera) ni Jesus (es la card de al lado). Theodore, la mascota,
    # sale por arriba como las figuras y, al verse la card, le salen sus notas: la figura "cuenta" su historia.
    N8 = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 3.2v11.1a3.4 3.4 0 1 0 2 3.1V8c2.1.5 3.9 1.8 4.6 4 .9-3.6-1.8-6.7-4.6-7.6V3.2z"/></svg>'
    N2 = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 6.2 19 3.4v12.1a3.1 3.1 0 1 1-2-2.9V7.7l-7 1.8v8.1a3.1 3.1 0 1 1-2-2.9z"/></svg>'
    ini = ('<button class="tbx-card dbl how" data-id="lifestyle" data-pos="1" data-dest="theobox_web" aria-label="How it works: place a Theoling on TheoBox and hear its Bible story. Opens in your browser">'
           '<span class="sq"><span class="tx"><b>How it<br>works</b><span class="p">Place a Theoling on TheoBox and hear its Bible story.</span></span>'
           f'<img class="hwf" src="{fig("theodore")}" alt="" style="{coloca("theodore", 196, 192, 130)}">'
           f'<span class="nt1">{N8}</span><span class="nt2">{N2}</span><span class="nt3">{N8}</span></span>'
           '<span class="lb">Learn more' + EXT + '</span></button>')
    html = re.sub(r'<button class="tbx-card dbl" data-id="lifestyle".*?</button>', lambda m: ini, html, count=1, flags=re.S)
    html = re.sub(r'<button class="tbx-card dbl buy".*?</button>', lambda m: fin, html, count=1, flags=re.S)
    return html


def c1b_ordena(html):
    """C1B: C1 sin cabecera arriba. La primera pieza del carrusel presenta el producto:
    título fijo (New · Meet TheoBox) sobre el carrusel y debajo una card con qué hace + Shop now y el parlante
    a la derecha, con Theodore encima saliendo por arriba de la card. Al verse, Theodore baja al aro, el aro se enciende
    y le salen sus notas: producto + cómo funciona en un vistazo. El parlante de la cabecera de A queda oculto para
    que su script siga funcionando."""
    import re
    i = html.index('<div class="tbx-h">'); j = html.index('</div></div>', html.index('id="heroFig"')) + len('</div></div>')
    cab = html[i:j]
    k = cab.index('<div class="hero-box"'); heroe = cab[k:cab.index('</div>', cab.index('id="heroFig"')) + 6]
    nuevo = cab[cab.index('<span class="tbx-new">'):cab.index('</span>', cab.index('class="s2"')) + 7]
    html = html[:i] + '<div class="tbx-h" hidden>' + heroe + '</div>' + html[j:]
    html = html.replace('padding-top: 31px; ', 'padding-top: 0; ', 1)
    html = re.sub(r'<button class="tbx-card dbl how" data-id="lifestyle".*?</button>', '', html, count=1, flags=re.S)
    N8 = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 3.2v11.1a3.4 3.4 0 1 0 2 3.1V8c2.1.5 3.9 1.8 4.6 4 .9-3.6-1.8-6.7-4.6-7.6V3.2z"/></svg>'
    N2 = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 6.2 19 3.4v12.1a3.1 3.1 0 1 1-2-2.9V7.7l-7 1.8v8.1a3.1 3.1 0 1 1-2-2.9z"/></svg>'
    arriba = ('<div class="tbx-top">' + nuevo + '<h2>Meet TheoBox</h2>'
              '<button class="tbx-sticky" id="tbxSticky" type="button" tabindex="-1" aria-hidden="true" aria-label="Shop TheoBox. Opens in your browser">Shop TheoBox<svg class="fr" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg></button></div>')      # siempre visible: no se mueve con el carrusel
    intro = ('<div class="tbx-intro">'
             '<div class="ic" role="group" aria-label="TheoBox, the speaker that tells Bible stories">'
             '<div class="tx"><p>Place a Theoling on top and its Bible story begins.</p>'
             '<button class="tbx-shop" id="tbxShop" type="button" aria-label="Shop now. Opens in your browser">Shop now'
             '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg></button></div>'
             '<span class="ih"></span><img class="ib" src="' + BOX + '" alt=""><span class="ir"></span>'
             '<img class="if" src="' + fig("theodore") + '" alt="" style="left:35.5px;top:-59.2px;width:100px;height:100px">'
             '</div><button class="lb" id="tbxLearn" type="button" aria-label="Learn more about TheoBox. Opens in your browser">Learn more' + EXT + '</button></div>')
    fin = ('<button class="tbx-card dbl home" data-id="complete_box" data-pos="11" data-dest="theobox_web" aria-label="Bring TheoBox home: the speaker that tells Bible stories. Choose yours. Opens in your browser">'
           '<span class="sq"><span class="hh"></span><img class="hb2" src="' + BOX + '" alt=""><span class="hr2"></span>'
           '<img class="hf3" src="' + fig("jesus") + '" alt="" style="left:27.8px;top:-64px;width:112.4px;height:112.4px">'
           '<span class="tx"><b>Bring<br>TheoBox home</b><span class="p">The Bible story speaker</span><span class="btn">Choose yours' + EXT + '</span></span></span>'
           '<span class="lb">Shop TheoBox' + EXT + '</span></button>')
    html = re.sub(r'<button class="tbx-card dbl home" data-id="complete_box".*?</button>', lambda m: fin, html, count=1, flags=re.S)
    return html.replace('<div class="tbx-row" id="tbxRow">', arriba + '<div class="tbx-row" id="tbxRow">' + intro, 1)


def estilos_c1b(c):
    return "<style>" + B._pinta('''
.v-c1b .tbx-h[hidden]{display:none}
.v-c1b .tbx-top{position:relative;z-index:2;height:44px;padding:6px 16px 0 18px;box-sizing:border-box}
.v-c1b .tbx-top .tbx-new{margin-bottom:2px}
#tbx.v-c1b .tbx-row{padding-top:65px}   /* deja sitio a Theodore antes de bajar al aro */
.v-c1b .tbx-intro{flex:0 0 320px;scroll-snap-align:start;align-self:flex-start;position:relative;z-index:1}
.v-c1b .tbx-top h2{margin:0;font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:26px;line-height:28px;letter-spacing:-.5px;color:«titulo»}
.v-c1b .ic{position:relative;height:136px;border-radius:22px;background:«tile»;box-shadow:«sombra»;cursor:pointer}
.v-c1b .ic::before{content:"";position:absolute;inset:0;border-radius:inherit;background:radial-gradient(ellipse 60% 40% at 29% 112%,«curva» 64%,transparent 65%);pointer-events:none}
.v-c1b .ic .tx{position:absolute;left:178px;top:12px;bottom:12px;width:128px;display:flex;flex-direction:column;justify-content:center;z-index:4}
.v-c1b .ic p{margin:0;font-size:14px;line-height:19px;font-weight:600;color:«titulo»}
#tbx.v-c1b .ic .tbx-shop{margin-top:14px;align-self:flex-start;height:38px;border-radius:19px;padding:0 13px 0 16px;gap:8px;justify-content:center;white-space:nowrap}
#tbx.v-c1b .ic .tbx-shop svg.ar{margin-left:0}
.v-c1b .ic .ih{position:absolute;left:-6px;top:-60px;width:182px;height:182px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,206,110,.45),rgba(255,236,180,0));pointer-events:none}
.v-c1b .ic img{position:absolute;pointer-events:none}
.v-c1b .ic .ib{left:6px;top:-31px;width:159px;height:159px;filter:drop-shadow(0 10px 12px rgba(2,37,79,.2))}
.v-c1b .ic .ir{position:absolute;left:59px;top:4.9px;width:53px;height:28px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,206,64,0) 48%,rgba(255,200,48,.95) 74%,rgba(255,206,64,0) 100%);box-shadow:0 0 14px 4px rgba(255,196,40,.45);filter:blur(1px);opacity:0;transition:opacity 260ms ease-out 360ms;z-index:2}
.v-c1b .ic .if{z-index:3;transform:translateY(-8px);transition:transform 620ms cubic-bezier(.34,1.45,.6,1);filter:drop-shadow(0 6px 6px rgba(2,37,79,.22))}
.v-c1b .ic.go .if{transform:none}
.v-c1b .ic.go .ir{opacity:1}
@media (prefers-reduced-motion: reduce){.v-c1b .ic .if,.v-c1b .ic .ir{transition:none}}
.v-c1b .nota{position:absolute;z-index:5;display:block;pointer-events:none;filter:drop-shadow(0 1px 1px rgba(2,37,79,.2))}
.v-c1b .nota svg{display:block;width:100%;height:100%;fill:currentColor}
.v-c1b .tbx-card.home{flex-basis:310px}
.v-c1b .tbx-card.dbl.home .sq{overflow:visible}
.v-c1b .home .sq::after{content:"";position:absolute;inset:0;border-radius:inherit;background:radial-gradient(ellipse 56% 40% at 27% 112%,#EADFC6 64%,transparent 65%);pointer-events:none}
.v-c1b .home .tx{left:168px;width:132px;justify-content:center}
.v-c1b .home .btn{margin-top:12px}
.v-c1b .home .hh{position:absolute;left:4px;top:-50px;width:160px;height:160px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,206,110,.5),rgba(255,236,180,0));pointer-events:none}
.v-c1b .home .hb2{left:9px;top:-22px;width:150px;height:150px;z-index:1;filter:drop-shadow(0 10px 12px rgba(2,37,79,.2))}
.v-c1b .home .hr2{position:absolute;left:59px;top:11.6px;width:50px;height:27px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,206,64,0) 48%,rgba(255,200,48,.95) 74%,rgba(255,206,64,0) 100%);box-shadow:0 0 12px 3px rgba(255,196,40,.45);filter:blur(1px);z-index:2}
.v-c1b .home .hf3{z-index:3}
#tbx.v-c1b .tbx-intro .lb{display:inline-flex;align-self:flex-start;align-items:center;margin-top:8px;height:16px;padding:0 2px;font-family:'Neue Montreal',Mulish,sans-serif;font-weight:500;font-size:14px;line-height:16px;color:«titulo»}
#tbx.v-c1b .tbx-intro .lb svg.ext{width:12px;height:12px;margin-left:4px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
#tbx.v-c1b .tbx-intro .lb:active{opacity:.6}
#tbx.v-c1b .tbx-intro .lb:focus-visible,.v-c1b .ic:focus-visible{outline:2px solid «acento»;outline-offset:3px;border-radius:8px}
#tbx.v-c1b .tbx-sticky{position:absolute;right:16px;bottom:-10px;display:inline-flex;align-items:center;height:32px;padding:0 12px 0 14px;border-radius:16px;box-sizing:border-box;border:1.5px solid color-mix(in srgb,«acento» 45%,transparent);background:color-mix(in srgb,«tile» 70%,transparent);color:«titulo»;font:700 13px/1 'Neue Montreal',Mulish,sans-serif;white-space:nowrap;opacity:0;transform:translateY(6px);pointer-events:none;transition:opacity 220ms ease-out,transform 260ms cubic-bezier(.2,.7,.2,1)}
#tbx.v-c1b .tbx-sticky::after{content:"";position:absolute;inset:-7px -4px}
#tbx.v-c1b .tbx-sticky svg.fr{width:13px;height:13px;margin-left:6px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
#tbx.v-c1b .tbx-sticky.on{opacity:1;transform:none;pointer-events:auto}
#tbx.v-c1b .tbx-sticky:active{transform:scale(.97)}
#tbx.v-c1b .tbx-sticky:focus-visible{outline:2px solid «acento»;outline-offset:3px}
@media (prefers-reduced-motion: reduce){#tbx.v-c1b .tbx-sticky{transition:none}}
#tbx.v-c1b.pre .tbx-intro,#tbx.v-c1b.pre .tbx-top{opacity:0;transform:translateY(14px)}
#tbx.v-c1b.go .tbx-intro,#tbx.v-c1b.go .tbx-top{animation:tbxUp 460ms cubic-bezier(.2,.7,.2,1) backwards}
#tbx.v-c1b.done .tbx-intro,#tbx.v-c1b.done .tbx-top{animation:none}
''', c) + "</style>"


# C1B: al verse la card del producto, Theodore baja al aro, el aro se enciende y salen sus notas (una vez).
# Tocar la card (fuera del botón) hace lo mismo que Shop now.
JS_C1B = '''<script>
(()=>{ const ic=document.querySelector('.v-c1b .ic'); if(!ic)return; const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(RM) ic.classList.add('go'); else { let tw=null; const ob=new IntersectionObserver(es=>es.forEach(e=>{ if(e.intersectionRatio>=.6){ if(!tw) tw=setTimeout(()=>{ ic.classList.add('go'); ob.disconnect(); },500); } else { clearTimeout(tw); tw=null; } }),{threshold:[0,.6,1]}); ob.observe(ic); }
  const placement=new URLSearchParams(location.search).get('placement')||'today';
  const p={placement,carousel_id:'theobox_shop',card_id:'lifestyle',card_position:1,creative_id:'tbx_lifestyle',creative_version:'b',destination_id:'theobox_web',app_language:'en'};
  const web=document.getElementById('tbxWeb'); let tw=null;
  function abrir(){ clearTimeout(tw); web.classList.add('open');
    setTimeout(()=>{ if(window.ReactNativeWebView) window.ReactNativeWebView.postMessage('open:https://box.theopray.com/'); else window.open('https://box.theopray.com/','_blank','noopener'); },900);
    tw=setTimeout(()=>web.classList.remove('open'),2600); }
  const toca=()=>{ console.info('eng_theobox_carousel_lifestyle_click',p); abrir(); };
  ic.addEventListener('click',e=>{ if(!e.target.closest('#tbxShop')) toca(); });
  document.getElementById('tbxLearn').addEventListener('click',toca);
  // Shop TheoBox junto al título: aparece solo cuando la card del parlante (con su Shop now) sale del carrusel
  const st=document.getElementById('tbxSticky'), filaR=document.getElementById('tbxRow');
  const pon=on=>{ st.classList.toggle('on',on); st.setAttribute('aria-hidden',on?'false':'true'); st.tabIndex=on?0:-1; };
  new IntersectionObserver(es=>es.forEach(e=>pon(e.intersectionRatio<.35)),{root:filaR,threshold:[0,.35,.6,1]}).observe(ic);
  st.addEventListener('click',()=>{ console.info('eng_theobox_section_shop_now_click',{placement,section_id:'theobox_shop',cta_id:'shop_sticky',destination_id:'theobox_web',app_language:'en',creative_version:'b'}); abrir(); });
  let visto=false, tv=null; new IntersectionObserver(es=>es.forEach(e=>{ if(e.intersectionRatio>=.5&&document.visibilityState==='visible'){ if(!visto&&!tv) tv=setTimeout(()=>{ visto=true; console.info('eng_theobox_carousel_card_view',p); },1000); } else { clearTimeout(tv); tv=null; } }),{threshold:[0,.5,1]}).observe(ic);
  // notas que suben desde cada parlante mientras su card se ve (sin sonido); Theodore en turquesa, Jesus en dorado
  if(RM) return;
  const N8='M10 3.2v11.1a3.4 3.4 0 1 0 2 3.1V8c2.1.5 3.9 1.8 4.6 4 .9-3.6-1.8-6.7-4.6-7.6V3.2z', N2='M8 6.2 19 3.4v12.1a3.1 3.1 0 1 1-2-2.9V7.7l-7 1.8v8.1a3.1 3.1 0 1 1-2-2.9z';
  // un flujo suave: una nota cada 0,6 s, alternando lados, que sale del aro y sube con un vaivén
  function nota(host,ox,oy,cols,i){ const n=document.createElement('span'), lado=i%2?1:-1, t=18+(i%3)*3;
    n.className='nota'; n.setAttribute('aria-hidden','true'); n.innerHTML='<svg viewBox="0 0 24 24"><path d="'+(i%3===1?N2:N8)+'"/></svg>';
    n.style.cssText='left:'+(ox+lado*(22+(i%4)*4)-t/2)+'px;top:'+(oy-t/2)+'px;width:'+t+'px;height:'+t+'px;color:'+cols[i%cols.length];
    host.appendChild(n); const dx=lado*(10+(i%3)*5), up=58+(i%4)*6;
    n.animate([{transform:'translate(0,6px) scale(.5) rotate(0deg)',opacity:0},{offset:.18,opacity:1,transform:'translate('+dx*.25+'px,'+(-up*.2)+'px) scale(1) rotate('+lado*10+'deg)'},
      {offset:.55,transform:'translate('+(-dx*.3)+'px,'+(-up*.55)+'px) scale(1) rotate('+(-lado*8)+'deg)'},{offset:.8,opacity:.85,transform:'translate('+dx*.6+'px,'+(-up*.8)+'px) scale(.95) rotate('+lado*6+'deg)'},
      {transform:'translate('+dx+'px,'+(-up)+'px) scale(.85)',opacity:0}],{duration:2300,easing:'cubic-bezier(.25,.6,.3,1)'}).onfinish=()=>n.remove(); }
  function canta(host,ox,oy,cols,espera){ let iv=null, t0=null, i=0;
    new IntersectionObserver(es=>es.forEach(e=>{ if(e.intersectionRatio>=.6){ if(!iv&&!t0) t0=setTimeout(()=>{ t0=null; nota(host,ox,oy,cols,i++); iv=setInterval(()=>nota(host,ox,oy,cols,i++),620); },espera); }
      else { clearTimeout(t0); t0=null; clearInterval(iv); iv=null; } }),{threshold:[0,.6,1]}).observe(host); }
  canta(ic,85.5,14,['#1E8DA5','#0E7A93','#3AA6BE'],1000);
  const fin=document.querySelector('.v-c1b .home .sq'); if(fin) canta(fin,84,20,['#C9971F','#E0A82E','#B8860B'],300);
})();
</script>'''


def estilos_c1(c):
    return "<style>" + B._pinta('''
.v-c1 .notas{position:absolute;left:0;top:0;width:0;height:0;overflow:visible;pointer-events:none;z-index:6}
.v-c1 .nt{position:absolute;left:0;top:0;display:block;will-change:transform,opacity;filter:drop-shadow(0 1px 1px rgba(2,37,79,.25))}
.v-c1 .nt svg{display:block;width:100%;height:100%;fill:currentColor}
.v-c1 .tbx-row{padding:62px 16px 6px;gap:10px}
.v-c1 .tbx-card{flex-basis:128px;gap:8px}
.v-c1 .tbx-card.dbl{flex-basis:266px}
.v-c1 .tbx-card .sq{height:136px;border-radius:22px;overflow:visible;background:«tile»}
.v-c1 .tbx-card .sq::before{content:"";position:absolute;inset:0;border-radius:inherit;background:radial-gradient(ellipse 120% 58% at 50% 112%,«curva» 64%,transparent 65%);pointer-events:none}
.v-c1 .tbx-card.dbl .sq{overflow:hidden}
.v-c1 .tbx-card.dbl .sq::before{display:none}
.v-c1 .tbx-card .cv{display:none}
.v-c1 .tbx-card .sq::after{display:none}
.v-c1 .tbx-card .fg{height:196px;bottom:8px;transform-origin:50% 100%;will-change:transform}
.v-c1 .tbx-card .lb{font-size:14px;line-height:16px;text-align:center;transition:color 160ms ease-out}
.v-c1 .tbx-card.act .lb{color:«acento»;font-weight:700}
.v-c1 .tbx-card.dbl .lb{text-align:left}
.v-c1 .home .sq{overflow:visible;background:#F5F1E8}
.v-c1 .home .tx{position:absolute;left:14px;top:14px;bottom:14px;width:130px;display:flex;flex-direction:column;z-index:3}
.v-c1 .home .tx b{font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:17px;line-height:20px;white-space:nowrap;letter-spacing:-.2px;color:#02254F}
.v-c1 .home .tx .p{margin-top:4px;font-size:12px;line-height:16px;color:#4A6786;white-space:nowrap}
.v-c1 .home .btn{margin-top:auto;align-self:flex-start;display:inline-flex;align-items:center;height:32px;padding:0 13px;border-radius:16px;background:#02254F;color:#FFFFFF;font:700 13px 'Neue Montreal',Mulish,sans-serif;white-space:nowrap}
.v-c1 .home .halo2{position:absolute;left:146px;top:14px;width:112px;height:112px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,206,110,.5),rgba(255,236,180,0))}
.v-c1 .home img{position:absolute;filter:drop-shadow(0 4px 4px rgba(2,37,79,.22))}
.v-c1 .home .hb{left:158px;top:40px;width:88px;height:88px;filter:drop-shadow(0 8px 10px rgba(2,37,79,.2))}
.v-c1 .home .hr{position:absolute;left:187px;top:61px;width:30px;height:14px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,206,64,0) 48%,rgba(255,200,48,.95) 74%,rgba(255,206,64,0) 100%);box-shadow:0 0 12px 3px rgba(255,196,40,.45);filter:blur(1px);z-index:1}
.v-c1 .home .hf1{z-index:2}
.v-c1 .tbx-card.dbl.how .sq{overflow:visible}
.v-c1 .tbx-card.dbl.how .sq::before{display:block;background:radial-gradient(ellipse 66% 42% at 71% 110%,«curva» 64%,transparent 65%)}   /* suelo solo bajo el parlante, sin tapar el texto */
.v-c1 .how .tx{position:absolute;left:18px;top:22px;width:116px;display:flex;flex-direction:column;z-index:3}
.v-c1 .how .tx b{font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:22px;line-height:25px;letter-spacing:-.4px;color:«titulo»}
.v-c1 .how .tx .p{margin-top:8px;font-size:12.5px;line-height:16px;color:«texto»}
.v-c1 .how img{position:absolute;pointer-events:none}
.v-c1 .how .hwf{z-index:2;filter:drop-shadow(0 6px 6px rgba(2,37,79,.22))}
.v-c1 .how [class^="nt"]{position:absolute;z-index:3;display:block;opacity:0;transform:translateY(10px) rotate(-8deg);transition:opacity 260ms ease-out,transform 520ms cubic-bezier(.34,1.45,.6,1);filter:drop-shadow(0 1px 1px rgba(2,37,79,.2))}
.v-c1 .how [class^="nt"] svg{display:block;width:100%;height:100%;fill:currentColor}
.v-c1 .how .nt1{left:128px;top:-30px;width:24px;height:24px;color:#1E8DA5}
.v-c1 .how .nt2{left:236px;top:-40px;width:20px;height:20px;color:#5FB8CC;transition-delay:120ms}
.v-c1 .how .nt3{left:246px;top:4px;width:15px;height:15px;color:#1E8DA5;transition-delay:240ms}
.v-c1 .how.go [class^="nt"]{opacity:1;transform:none}
@media (prefers-reduced-motion: reduce){.v-c1 .how .hwf,.v-c1 .home .hf2{z-index:3}
.v-c1 .hero-box .hf.in{animation-name:tbxJumpC1}
@keyframes tbxJumpC1{0%{transform:translate(50%,-30px);opacity:0}55%{transform:translate(50%,3px);opacity:1}100%{transform:translate(50%,0)}}
''', c) + "</style>"


# todas las figuras del mismo tamaño; la que está sobre la caja de la cabecera da un saltito al detenerse el carrusel;
# el resto (clic, analytics, la figura sobre la caja de la cabecera) lo hace el script de la opción A
JS_C1 = '''<script>
(()=>{ const D=document.getElementById('tbx').dataset, MET=Object.assign(''' + q(MET_C1) + ''',JSON.parse(D.met||'{}')), FH=+(D.fh||196), FB=+(D.fb||8), RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
function spring(from,to,v0,o,on){ const k=Math.pow(2*Math.PI/o.response,2), c=4*Math.PI*o.damping/o.response; let x=from,v=v0||0,last=performance.now(),id=0;
  const step=t=>{ const dt=Math.min(.034,(t-last)/1000); last=t; for(let i=0;i<6;i++){ const h=dt/6, a=-k*(x-to)-c*v; v+=a*h; x+=v*h; }
    if(Math.abs(v)<.02&&Math.abs(x-to)<.002){ on(to); return; } on(x); id=requestAnimationFrame(step); };
  id=requestAnimationFrame(step); return { stop(){ cancelAnimationFrame(id); } }; }
const sec=document.getElementById('tbx'), row=document.getElementById('tbxRow'), L=16, R=374;
const cards=[...row.querySelectorAll('.tbx-card')].filter(c=>MET[c.dataset.id]), hops=new Map(); let ultimoSalto=null;
cards.forEach(c=>{ const fg=c.querySelector('.fg'), m=MET[c.dataset.id]; fg._k=m[0]; fg.style.bottom=Math.round(FB-(1-m[1])*FH)+'px'; fg.style.transformOrigin='50% '+Math.round(m[1]*100)+'%'; });
function render(){ cards.forEach(c=>{ const fg=c.querySelector('.fg'), h=(hops.get(c)||{v:0}).v;
  fg.style.transform='translateX(-50%) translateY('+h+'px) scale('+fg._k+')'; }); }
function salta(c,v0){ const o=hops.get(c); if(o&&o.a)o.a.stop(); const st={v:0}; hops.set(c,st); if(RM)return; st.a=spring(0,0,v0,{damping:.5,response:.38},x=>{st.v=x;render();}); }
const quieto=()=>{ const act=row.querySelector('.tbx-card.act'); if(act&&act!==ultimoSalto&&MET[act.dataset.id]){ ultimoSalto=act; salta(act,-240); } };
let raf=0; row.addEventListener('scroll',()=>{ if(!raf)raf=requestAnimationFrame(()=>{raf=0;render();}); },{passive:true});
let tq=null; if('onscrollend' in window) row.addEventListener('scrollend',quieto); else row.addEventListener('scroll',()=>{ clearTimeout(tq); tq=setTimeout(quieto,140); },{passive:true});
render();
// ===== notas musicales: al llegar un Theoling a la TheoBox, la caja "suena" a su manera (solo visual, sin audio) =====
const G={ n8:'<path d="M10 3.2v11.1a3.4 3.4 0 1 0 2 3.1V8c2.1.5 3.9 1.8 4.6 4 .9-3.6-1.8-6.7-4.6-7.6V3.2z"/>',
  n4:'<path d="M12.2 3h2v13.4a3.6 3.6 0 1 1-2-3.2z"/>',
  n2:'<path d="M8 6.2 19 3.4v12.1a3.1 3.1 0 1 1-2-2.9V7.7l-7 1.8v8.1a3.1 3.1 0 1 1-2-2.9z"/>',
  st:'<path d="M12 2.5l2.1 6.4 6.4 2.1-6.4 2.1L12 19.5l-2.1-6.4L3.5 11l6.4-2.1z"/>' };
// cada figura: colores, figuras musicales, cuántas, cada cuánto (ms), duración, subida, vaivén, giro y un rasgo propio
const TEMA={ jesus:{c:['#E8B23A','#F5C95A'],g:['n8','n2'],n:6,cada:260,dur:2200,sube:62,vaiven:10,giro:10},
  theodore:{c:['#1E8DA5','#5FB8CC'],g:['n4','n8'],n:7,cada:190,dur:1700,sube:52,vaiven:16,giro:24,brinca:true},
  david:{c:['#D1A32C','#E8B23A'],g:['n8'],n:8,cada:130,dur:1800,sube:70,vaiven:4,giro:6,arpa:true},
  noah:{c:['#3F7FC4','#5FB8CC'],g:['n2','n8'],n:6,cada:280,dur:2400,sube:58,vaiven:22,giro:8,ola:true},
  good_shepherd:{c:['#4E9E6E','#7FC198'],g:['n8','n4'],n:5,cada:320,dur:2500,sube:60,vaiven:12,giro:8},
  mary:{c:['#D9708A','#3F7FC4'],g:['n8','st'],n:6,cada:300,dur:2500,sube:62,vaiven:10,giro:6},
  joseph:{c:['#A8743E','#C99A5B'],g:['n4'],n:6,cada:300,dur:2000,sube:52,vaiven:3,giro:0},
  baby_jesus:{c:['#E8B23A','#F5DB78'],g:['st','n8'],n:6,cada:380,dur:2800,sube:50,vaiven:14,giro:12,cuna:true},
  archangel_michael:{c:['#E8B23A','#D85A30'],g:['n2','n8'],n:9,cada:105,dur:1500,sube:84,vaiven:6,giro:18,fanfarria:true} };
const hb=document.getElementById('heroBox'), hf=document.getElementById('heroFig');
// How it works: a Theodore le salen sus notas la primera vez que la card se ve
const how=row.querySelector('.how'); if(how){ if(RM) how.classList.add('go'); else { let tw=null; const ob=new IntersectionObserver(es=>es.forEach(e=>{ if(e.intersectionRatio>=.6){ if(!tw) tw=setTimeout(()=>{ how.classList.add('go'); ob.disconnect(); },500); } else { clearTimeout(tw); tw=null; } }),{threshold:[0,.6,1]}); ob.observe(how); } }
const capa=document.createElement('span'); capa.className='notas'; capa.setAttribute('aria-hidden','true'); hb.appendChild(capa);
let pend=[];
function nota(cont,t,i,x0,y0,lado,esc){ const el=document.createElement('span'); el.className='nt';
  const sz=Math.round((16+((i*5)%7))*esc); el.style.cssText='width:'+sz+'px;height:'+sz+'px;color:'+t.c[i%t.c.length];
  el.innerHTML='<svg viewBox="0 0 24 24">'+G[t.g[i%t.g.length]]+'</svg>'; cont.appendChild(el);
  let dx=lado*(8+(i*7)%16)*esc, sube=t.sube*esc*(.8+((i*3)%5)/10), sw=t.vaiven*esc;
  if(t.arpa){ dx=(i-3.5)*9*esc; sube=(40+i*6)*esc; }                     // arpa: escalera de notas
  if(t.fanfarria){ dx=lado*(4+(i%3)*10)*esc; }                            // trompeta: ráfaga hacia arriba
  const g=t.giro*lado, k=[
    {transform:'translate('+x0+'px,'+y0+'px) scale(.3) rotate(0deg)',opacity:0},
    {offset:.14,opacity:1,transform:'translate('+(x0+dx*.2)+'px,'+(y0-sube*.22)+'px) scale(1) rotate('+(g/3)+'deg)'},
    {offset:.5,transform:'translate('+(x0+dx*.55+(t.ola||t.cuna?sw:sw*.5))+'px,'+(y0-sube*.55+(t.brinca?-10*esc:0))+'px) scale(1) rotate('+(-g/2)+'deg)'},
    {offset:.75,opacity:.9,transform:'translate('+(x0+dx*.8-(t.ola||t.cuna?sw:0))+'px,'+(y0-sube*.78)+'px) scale(.95) rotate('+(g/2)+'deg)'},
    {transform:'translate('+(x0+dx)+'px,'+(y0-sube)+'px) scale(.8) rotate('+g+'deg)',opacity:0}];
  const a=el.animate(k,{duration:t.dur,easing:'cubic-bezier(.2,.7,.2,1)',fill:'forwards'}); a.onfinish=()=>el.remove(); }
function calla(){ pend.forEach(clearTimeout); pend=[]; sec.querySelectorAll('.nt').forEach(el=>{ el.getAnimations().forEach(a=>a.pause()); el.animate([{opacity:getComputedStyle(el).opacity},{opacity:0}],{duration:160,fill:'forwards'}).onfinish=()=>el.remove(); }); }
function canta(id){ const t=TEMA[id]; if(!t||RM)return; calla();
  for(let i=0;i<t.n;i++) pend.push(setTimeout(()=>{ const lado=i%2?1:-1; nota(capa,t,i,lado>0?112:34,64,lado,1); },i*t.cada));
  const card=row.querySelector('.tbx-card.act .sq');                       // y un par de notas pequeñas desde su card
  if(card){ let cc=card.querySelector('.notas'); if(!cc){ cc=document.createElement('span'); cc.className='notas'; cc.setAttribute('aria-hidden','true'); card.appendChild(cc); }
    for(let i=0;i<3;i++) pend.push(setTimeout(()=>nota(cc,t,i+1,i%2?84:44,-20,i%2?1:-1,.7),120+i*t.cada)); } }
let tc=null, ultimo=null;
new MutationObserver(()=>{ const id=(hf.getAttribute('src')||'').replace(/^.*fig-|\.webp$/g,''); if(id===ultimo)return; ultimo=id; clearTimeout(tc); tc=setTimeout(()=>canta(id),300); }).observe(hf,{attributes:true,attributeFilter:['src']});
hb.addEventListener('click',()=>{ if(ultimo)canta(ultimo); });            // tocar la caja la hace sonar otra vez
const espera=setInterval(()=>{ if(!sec.classList.contains('pre')){ clearInterval(espera); setTimeout(quieto,RM?0:420); } },150);
})();
</script>'''


# ======================= piezas comunes de C2–C4 =======================
ESTILOS_FILA = '''
.fila{position:absolute;left:0;width:390px;display:flex;overflow-x:auto;box-sizing:border-box;scroll-snap-type:x mandatory;scroll-padding-inline:16px;scrollbar-width:none;overscroll-behavior-x:contain}
.fila::-webkit-scrollbar{display:none}
.fila.dragging{scroll-snap-type:none;cursor:grabbing}
.fila .tbx-card{flex:0 0 auto;scroll-snap-align:start;display:block;transition:transform 100ms ease-out}
.fila .tbx-card:active{transform:scale(.97)}
.fila .tbx-card img{pointer-events:none}
.fila .sq{position:relative;display:block;border-radius:20px}
.fila .bg{position:absolute;inset:0;border-radius:inherit;overflow:hidden;background:«tile»;box-shadow:«sombra»}
.fila .cv{position:absolute;left:-14px;right:-14px;bottom:-60%;height:100%;border-radius:50%;background:«curva»}
.fila .fg{position:absolute;left:50%;width:auto;transform:translateX(-50%) scale(.86);will-change:transform;filter:drop-shadow(0 5px 5px rgba(2,37,79,.22))}
.hl{position:absolute;pointer-events:none;opacity:0;will-change:transform,opacity;filter:drop-shadow(0 6px 6px rgba(2,37,79,.22))}
.anillo{position:absolute;border-radius:50%;pointer-events:none;background:radial-gradient(closest-side,rgba(255,206,64,0) 50%,rgba(255,200,48,.95) 74%,rgba(255,206,64,0) 100%);box-shadow:0 0 16px 4px rgba(255,196,40,.45);filter:blur(1.1px);opacity:0;transition:opacity 220ms ease-out}
.anillo.lit{opacity:1}
.halo{position:absolute;border-radius:50%;pointer-events:none;background:radial-gradient(closest-side,rgba(255,206,110,.45),rgba(255,236,180,0))}
.cap{position:absolute;pointer-events:none}
#tbx.pre .fila .tbx-card,#tbx.pre .pg{opacity:0}
'''

# fila de figuras: tamaño fijo, saltan al detenerse, analytics, arrastre con ratón, toque → web.
# onQuieto(id) avisa qué Theoling quedó primero para ponerlo sobre la caja.
JS_FILA = r'''
function fila(row,onQuieto){ const L=16,R=374, cards=[...row.querySelectorAll('.tbx-card,.pg')], figCards=cards.filter(c=>c.querySelector('.fg'));
  const hops=new Map(), lleno=new Set();
  function render(){ figCards.forEach(c=>{ const x=c.offsetLeft-row.scrollLeft, w=c.offsetWidth, vis=Math.max(0,Math.min(x+w,R)-Math.max(x,L))/w;
      const fg=c.querySelector('.fg'), p=vis*vis, h=(hops.get(c)||{v:0}).v;
      fg.style.transform='translateX(-50%) translateY('+(-4*p+h)+'px) scale('+fg.dataset.k+')'; c._vis=vis; }); }
  function salta(c,v0){ const o=hops.get(c); if(o&&o.a)o.a.stop(); const st={v:0}; hops.set(c,st); if(RM)return; st.a=spring(0,0,v0,{damping:.5,response:.38},x=>{st.v=x;render();}); }
  let raf=0; row.addEventListener('scroll',()=>{ if(!raf)raf=requestAnimationFrame(()=>{raf=0;render();}); },{passive:true});
  const quieto=()=>{ render(); figCards.forEach(c=>{ if(c._vis>.98){ if(!lleno.has(c)){ lleno.add(c); salta(c,-220); } } else if(c._vis<.5) lleno.delete(c); });
    const pri=figCards.find(c=>c._vis>.98); if(pri&&onQuieto) onQuieto(pri.dataset.id); };
  let tq=null; if('onscrollend' in window) row.addEventListener('scrollend',quieto); else row.addEventListener('scroll',()=>{ clearTimeout(tq); tq=setTimeout(quieto,140); },{passive:true});
  const seen=new Set(), tim=new Map();
  const io=new IntersectionObserver(es=>es.forEach(e=>{const c=e.target,id=c.dataset.id;
    if(e.intersectionRatio>=.5&&document.visibilityState==='visible'){ if(seen.has(id)||tim.has(id))return; tim.set(id,setTimeout(()=>{tim.delete(id);seen.add(id);console.info('eng_theobox_carousel_card_view',props(id,+c.dataset.pos))},1000)); }
    else { clearTimeout(tim.get(id)); tim.delete(id); }}),{root:row,threshold:[0,.5,1]});
  cards.forEach(c=>io.observe(c));
  let d=null,moved=false;
  row.addEventListener('pointerdown',e=>{moved=false; if(e.pointerType==='mouse')d={x:e.clientX,s:row.scrollLeft,h:[{x:e.clientX,t:e.timeStamp}]}});
  row.addEventListener('pointermove',e=>{ if(!d)return; const dx=e.clientX-d.x; if(Math.abs(dx)>8){moved=true;row.classList.add('dragging');row.scrollLeft=d.s-dx;d.h.push({x:e.clientX,t:e.timeStamp});if(d.h.length>6)d.h.shift()} });
  const up=()=>{ if(!d)return; if(row.classList.contains('dragging')){ const a=d.h[0],b=d.h[d.h.length-1],v=(b.x-a.x)/Math.max(1,b.t-a.t)*1000;
      const target=row.scrollLeft-project(v,.995); let best=cards[0]; cards.forEach(c=>{ if(Math.abs(c.offsetLeft-L-target)<Math.abs(best.offsetLeft-L-target))best=c });
      const to=Math.max(0,Math.min(best.offsetLeft-L,row.scrollWidth-row.clientWidth));
      spring(row.scrollLeft,to,-v,{damping:1,response:.45},x=>{row.scrollLeft=x},()=>{row.classList.remove('dragging');quieto()}); } d=null };
  row.addEventListener('pointerup',up); row.addEventListener('pointerleave',up); row.addEventListener('pointercancel',up);
  row.addEventListener('click',e=>{ const c=e.target.closest('[data-id]'); if(!c||!row.contains(c))return; if(moved){moved=false;return}
    const p=props(c.dataset.id,+c.dataset.pos); console.info('eng_theobox_carousel_'+p.card_id+'_click',p); abrir(); });
  render();
  return { render, quieto, entra(){ if(RM){ quieto(); return; }
    cards.forEach((c,i)=>{ c.style.opacity=0; setTimeout(()=>{ spring(24,0,0,{damping:1,response:.5},y=>{c.style.transform='translateY('+y+'px)';c.style.opacity=Math.min(1,1-y/24+.15)},()=>{c.style.transform='';c.style.opacity=''}); },i*50); });
    setTimeout(quieto,260+cards.length*20); } }; }
// figura sobre la caja: la que sale sube y se desvanece; la nueva cae y rebota, y el aro se enciende al tocar
function heroe(capaA,capaB,anillo,FS,CX,FEET,MET,alAterrizar){ const capas=[capaA,capaB]; let cur=0, actual=null;
  const pinta=l=>{ l.style.transform='translateY('+l._y+'px) scale('+l._k+')'; l.style.opacity=l._o; };
  return function(id){ if(id===actual)return; actual=id; const sale=capas[cur], entra=capas[1-cur]; cur=1-cur; const k=MET[id][0], pie=MET[id][1];
    anillo&&anillo.classList.remove('lit');
    if(sale._a)sale._a.stop(); if(sale.src){ const y0=sale._y||0, o0=sale._o==null?1:sale._o; sale._a=spring(0,1,0,{damping:1,response:.22},t=>{ sale._y=y0-14*t; sale._o=o0*(1-t); pinta(sale); }); }
    if(entra._a)entra._a.stop(); entra.src='assets/theobox/fig-'+id+'.webp'; entra._k=k;
    Object.assign(entra.style,{width:FS+'px',height:FS+'px',left:(CX-FS/2)+'px',top:(FEET-FS*pie)+'px',transformOrigin:'50% '+(pie*100)+'%',zIndex:2}); sale.style.zIndex=1;
    let tocado=false; const toca=()=>{ if(tocado)return; tocado=true; anillo&&anillo.classList.add('lit'); alAterrizar&&alAterrizar(); };
    if(RM){ entra._y=0; entra._o=1; pinta(entra); toca(); return; }
    entra._a=spring(-40,0,0,{damping:.55,response:.42},y=>{ entra._y=y; entra._o=Math.min(1,1+y/28); pinta(entra); if(y>-3)toca(); }); }; }
'''


def estilos(variante, c):
    return "<style>" + B._pinta(B.ESTILOS_COMUNES + ESTILOS_FILA + {"c2": ESTILOS_C2, "c3": ESTILOS_C3, "c4": ESTILOS_C4, "d1": ESTILOS_D1}[variante], c) + "</style>"


def script(variante):
    cuerpo = {"c2": JS_C2, "c3": JS_C3, "c4": JS_C4, "d1": JS_D1}[variante].replace("__MET__", q(MET))
    return B.TOAST + "<script>\n(()=>{" + B.JS_COMUN + JS_FILA + cuerpo + "})();\n</script>"


def seccion(variante, c, top, alto):
    abre = f'<section id="tbx" class="v-{variante}" aria-label="TheoBox" style="position: absolute; left: 0; top: {top}px; width: 390px; height: {alto}px; z-index: 2; box-sizing: border-box">'
    cuerpo = {"c2": _c2, "c3": _c3, "c4": _c4, "d1": _d1}[variante]()
    cab = "" if variante == "c3" else B._cabecera()
    return abre + B._onda(c, alto) + cab + cuerpo + "</section>"


# ======================= C2 · Páginas =======================
def _c2():
    p1 = ('<button class="pg what" data-id="what_is_theobox" data-pos="1" aria-label="What is TheoBox: Bible stories, no screens. Opens in your browser">'
          '<span class="tx"><b>Bible stories, no screens</b><span class="p">TheoBox is a speaker for kids. Place a Theoling on top and its story and songs begin.</span></span>'
          '<span class="chips"><i>Screen-free</i><i>9 Theolings</i></span>'
          '<span class="art"><span class="halo" style="left:-24px;top:40px;width:200px;height:200px"></span><img class="bx" src="' + BOX + '" alt="" style="left:4px;top:74px;width:136px;height:136px">'
          '<span class="anillo lit" style="left:48px;top:107px;width:48px;height:22px"></span><img class="cap" src="' + fig("jesus") + '" alt="" style="' + coloca("jesus", 108, 72, 121) + '"></span></button>')
    paso = lambda n, arte, txt: f'<span class="st"><span class="im">{arte}</span><span class="n">{n}</span><span class="c">{txt}</span></span>'
    caja = lambda f=None, luz=False: ('<img class="cap" src="' + BOX + '" alt="" style="left:7px;top:44px;width:78px;height:78px">'
                                      + ('<span class="anillo lit" style="left:32px;top:62px;width:28px;height:13px"></span>' if luz else '')
                                      + (f'<img class="cap" src="{fig(f)}" alt="" style="{coloca(f, 62, 46, 72)}">' if f else ''))
    ondas = '<svg class="ondas" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 10v4"/><path d="M7 7v10"/><path d="M11 4v16"/><path d="M15 8v8"/><path d="M19 11v2"/></svg><svg class="nota" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>'
    p2 = ('<button class="pg how" data-id="lifestyle" data-pos="2" aria-label="How TheoBox works: pick a Theoling, place it on TheoBox, hear its Bible story. Opens in your browser">'
          '<b class="t">How it works</b><span class="steps">'
          + paso(1, f'<img class="cap" src="{fig("david")}" alt="" style="{coloca("david", 96, 46, 120)}">', "Pick a Theoling")
          + paso(2, caja("david", True), "Place it on TheoBox")
          + paso(3, caja(None, True) + ondas, "Hear its Bible story") + '</span></button>')
    celdas = ""
    for i, f in enumerate(FIGS):
        fila, col = (0, i) if i < 5 else (1, i - 5)
        cx = 18 + 29.4 + col * 58.8 + (29.4 if fila else 0)
        pies = 128 if fila == 0 else 212
        celdas += (f'<span class="ped" style="left:{round(cx - 22)}px;top:{pies - 6}px"></span>'
                   f'<button class="gf" data-id="{f}" data-pos="3" aria-label="{LARGO[f]}, Theoling figure. Opens in your browser" style="left:{round(cx - 29)}px;top:{pies - 86}px">'
                   f'<img src="{fig(f)}" alt="" style="{coloca(f, 80, 29, 86)}"></button>')
    p3 = '<div class="pg gal" data-id="theolings" data-pos="3"><b class="t">Meet the 9 Theolings</b>' + celdas + '</div>'
    p4 = ('<button class="pg buy" data-id="complete_box" data-pos="4" aria-label="Bring TheoBox home. Choose yours. Opens in your browser">'
          '<span class="tx"><b>Bring TheoBox home</b><span class="p">Choose the speaker and the Theolings your family will love.</span></span><span class="btn">Choose yours' + EXT + '</span>'
          '<span class="art"><span class="halo" style="left:160px;top:50px;width:180px;height:180px"></span><img class="bx" src="' + BOX + '" alt="" style="left:178px;top:72px;width:140px;height:140px">'
          '<span class="anillo lit" style="left:224px;top:106px;width:48px;height:22px"></span>'
          f'<img class="cap" src="{fig("jesus")}" alt="" style="{coloca("jesus", 100, 248, 120)}"></span></button>')
    return ('<div class="fila pager" id="tbxRow">' + p1 + p2 + p3 + p4 + '</div>'
            '<div class="dots" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i></div>')


ESTILOS_C2 = '''
.v-c2 .pager{top:82px;height:232px;gap:10px;padding:0 16px 6px}
.v-c2 .pg{flex:0 0 330px;height:226px;position:relative;border-radius:24px;background:«tile»;box-shadow:«sombra»;overflow:hidden;scroll-snap-align:start;display:block;transition:transform 100ms ease-out}
.v-c2 button.pg:active{transform:scale(.98)}
.v-c2 .pg img{pointer-events:none}
.v-c2 .pg .t{position:absolute;left:18px;top:16px;font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:18px;line-height:22px;color:«titulo»}
.v-c2 .what .tx,.v-c2 .buy .tx{position:absolute;left:18px;top:20px;width:170px;display:flex;flex-direction:column;gap:6px}
.v-c2 .pg .tx b{font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:20px;line-height:24px;letter-spacing:-.2px;color:«titulo»}
.v-c2 .pg .tx .p{font-size:13px;line-height:18px;color:«texto»}
.v-c2 .chips{position:absolute;left:18px;bottom:18px;display:flex;gap:6px}
.v-c2 .chips i{font-style:normal;display:flex;align-items:center;height:26px;padding:0 10px;border-radius:13px;background:«curva»;color:«titulo»;font:700 12px/1 'Neue Montreal',Mulish,sans-serif}
.v-c2 .what .art{position:absolute;right:0;top:0;width:150px;height:226px}
.v-c2 .what .art .bx,.v-c2 .buy .art .bx{position:absolute;filter:drop-shadow(0 10px 12px rgba(2,37,79,.2))}
.v-c2 .what .art .cap,.v-c2 .buy .art .cap{filter:drop-shadow(0 5px 5px rgba(2,37,79,.22))}
.v-c2 .steps{position:absolute;left:18px;right:18px;top:44px;display:flex;justify-content:space-between}
.v-c2 .st{position:relative;width:92px;display:flex;flex-direction:column;align-items:center}
.v-c2 .st .im{position:relative;width:92px;height:108px;margin-top:-14px}
.v-c2 .st .n{display:grid;place-items:center;width:22px;height:22px;border-radius:11px;background:«acento»;color:«tile»;font:700 12px/1 'Neue Montreal',Mulish,sans-serif;margin-top:4px}
.v-c2 .st .c{margin-top:6px;font-size:13px;line-height:17px;color:«titulo»;text-align:center;font-weight:600}
.v-c2 .ondas{position:absolute;right:-4px;top:58px;width:22px;height:22px;fill:none;stroke:«acento»;stroke-width:2.2;stroke-linecap:round}
.v-c2 .nota{position:absolute;left:30px;top:6px;width:30px;height:30px;fill:none;stroke:«acento»;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.v-c2 .gal .ped{position:absolute;width:44px;height:12px;border-radius:50%;background:«curva»}
.v-c2 .gal .gf{position:absolute;width:58px;height:92px;border-radius:14px;transition:transform 100ms ease-out}
.v-c2 .gal .gf:active{transform:scale(.94)}
.v-c2 .gal .gf img{position:absolute;filter:drop-shadow(0 4px 4px rgba(2,37,79,.22))}
.v-c2 .buy{background:#F5F1E8}
.v-c2 .buy .tx b{color:#02254F}
.v-c2 .buy .tx .p{color:#4A6786}
.v-c2 .buy .btn{position:absolute;left:18px;bottom:18px;display:inline-flex;align-items:center;height:36px;padding:0 16px;border-radius:18px;background:#02254F;color:#FFFFFF;font:700 14px 'Neue Montreal',Mulish,sans-serif}
.v-c2 .buy .art{position:absolute;inset:0;pointer-events:none}
.v-c2 .dots{position:absolute;left:0;right:0;top:322px;display:flex;justify-content:center;gap:6px}
.v-c2 .dots i{width:6px;height:6px;border-radius:3px;background:«texto»;opacity:.3;transition:width 220ms ease-out,opacity 220ms ease-out,background 220ms}
.v-c2 .dots i.on{width:18px;opacity:1;background:«acento»}
'''

JS_C2 = r'''
const row=document.getElementById('tbxRow'), dots=[...sec.querySelectorAll('.dots i')], pages=[...row.querySelectorAll('.pg')];
const f=fila(row,null);
const pon=()=>{ const i=Math.round(row.scrollLeft/340); dots.forEach((d,j)=>d.classList.toggle('on',j===i)); };
row.addEventListener('scroll',()=>requestAnimationFrame(pon),{passive:true});
if(!RM){ sec.classList.add('pre'); alVer(()=>{ sec.classList.remove('pre'); f.entra(); }); }
'''


# ======================= C3 · Card de producto + estante =======================
def _c3():
    tiles = "".join(tile(f, i, 96) for i, f in enumerate(FIGS, start=2))
    return ('<div class="prod"><button class="hit" id="tbxProd" data-id="what_is_theobox" data-pos="1" type="button" aria-label="TheoBox: screen-free Bible stories. Opens in your browser"></button>'
            '<span class="blob"></span><span class="halo" style="left:6px;top:24px;width:190px;height:190px"></span>'
            '<img class="bx" src="' + BOX + '" alt="" style="left:24px;top:50px;width:120px;height:120px"><span class="anillo lit" id="tbxRing" style="left:62px;top:77px;width:44px;height:20px"></span>'
            '<img class="hl" id="hfA" alt=""><img class="hl" id="hfB" alt="">'
            '<div class="tx"><span class="tbx-new">' + B.ESTRELLA + 'New</span><b>TheoBox</b><span class="p">Screen-free Bible stories. Place a Theoling on top and its story begins.</span>'
            '<button class="tbx-shop" id="tbxShop" type="button" aria-label="Shop now. Opens in your browser">Shop now<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg></button></div></div>'
            '<div class="sh"><b>Meet the Theolings</b><span>9 figures</span></div>'
            '<div class="fila" id="tbxRow">' + tiles + '</div>')


ESTILOS_C3 = '''
.v-c3 .prod{position:absolute;left:16px;top:14px;width:358px;height:184px;border-radius:24px;background:«tile»;box-shadow:«sombra»;overflow:visible}
.v-c3 .prod .hit{position:absolute;inset:0;border-radius:inherit;z-index:1;transition:background 100ms}
.v-c3 .prod .hit:active{background:rgba(2,37,79,.04)}
.v-c3 .prod .blob{position:absolute;left:0;bottom:0;width:190px;height:96px;border-radius:0 0 0 24px;background:radial-gradient(ellipse 100% 100% at 30% 100%,«curva» 55%,transparent 56%);pointer-events:none}
.v-c3 .prod .bx{position:absolute;pointer-events:none;filter:drop-shadow(0 10px 12px rgba(2,37,79,.2))}
.v-c3 .prod .tx{position:absolute;left:170px;top:16px;width:172px;pointer-events:none;z-index:2}
.v-c3 .prod .tx .tbx-new{margin-bottom:2px}
.v-c3 .prod .tx b{display:block;font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:28px;line-height:32px;letter-spacing:-.5px;color:«titulo»}
.v-c3 .prod .tx .p{display:block;margin-top:4px;font-size:13px;line-height:18px;color:«texto»}
#tbx.v-c3 .tbx-shop{margin-top:12px;pointer-events:auto}
.v-c3 .sh{position:absolute;left:16px;right:16px;top:208px;display:flex;justify-content:space-between;align-items:baseline;pointer-events:none;z-index:3}
.v-c3 .sh b{font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:15px;color:«titulo»}
.v-c3 .sh span{font-size:13px;color:«texto»}
.v-c3 .fila{top:200px;gap:8px;padding:48px 16px 6px}
.v-c3 .fila .tbx-card{width:84px}
.v-c3 .fila .sq{height:80px;border-radius:18px}
'''

JS_C3 = r'''
const MET=__MET__, row=document.getElementById('tbxRow');
const pon=heroe(document.getElementById('hfA'),document.getElementById('hfB'),document.getElementById('tbxRing'),100,84,91,MET);
const f=fila(row,id=>pon(id));
document.getElementById('tbxProd').addEventListener('click',()=>{ const p=props('what_is_theobox',1); console.info('eng_theobox_carousel_what_is_theobox_click',p); abrir(); });
if(RM){ pon('jesus'); } else { sec.classList.add('pre'); alVer(()=>{ sec.classList.remove('pre'); pon('jesus'); f.entra(); }); }
'''


# ======================= C4 · Theoling + TheoBox = historia =======================
def _c4():
    tiles = "".join(tile(f, i, 116) for i, f in enumerate(FIGS, start=1))
    return ('<div class="eq" aria-label="Pick a Theoling, place it on TheoBox, hear its Bible story" role="img">'
            '<span class="halo" style="left:6px;top:-6px;width:92px;height:92px"></span><img class="hl" id="hfA" alt=""><img class="hl" id="hfB" alt="">'
            '<span class="op" style="left:96px">+</span>'
            '<img class="bx" src="' + BOX + '" alt="" style="left:122px;top:8px;width:90px;height:90px"><span class="anillo" id="tbxRing" style="left:150px;top:28px;width:34px;height:16px"></span>'
            '<span class="op" style="left:218px">=</span>'
            '<span class="res" id="tbxRes"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 6.5C10.2 5 7.6 4.5 4 4.8v12.6c3.6-.3 6.2.2 8 1.7 1.8-1.5 4.4-2 8-1.7V4.8c-3.6-.3-6.2.2-8 1.7Z"/><path d="M12 6.5v12.6"/></svg></span>'
            '<span class="lbl" style="left:2px">Pick a Theoling</span><span class="lbl" style="left:117px">Place it on TheoBox</span><span class="lbl" style="left:244px">Hear its Bible story</span></div>'
            '<div class="fila" id="tbxRow">' + tiles + '</div>')


ESTILOS_C4 = '''
.v-c4 .eq{position:absolute;left:16px;top:80px;width:358px;height:128px}
.v-c4 .eq .op{position:absolute;top:34px;width:24px;text-align:center;font:700 26px/30px 'Neue Montreal',Mulish,sans-serif;color:«acento»}
.v-c4 .eq .bx{position:absolute;filter:drop-shadow(0 8px 10px rgba(2,37,79,.2))}
.v-c4 .eq .res{position:absolute;left:254px;top:12px;width:80px;height:80px;border-radius:50%;background:«curva»;display:grid;place-items:center;transition:transform 200ms cubic-bezier(.2,.7,.2,1)}
.v-c4 .eq .res.pulse{transform:scale(1.08)}
.v-c4 .eq .res svg{width:36px;height:36px;fill:none;stroke:«titulo»;stroke-width:1.8;stroke-linejoin:round}
.v-c4 .eq .lbl{position:absolute;top:104px;width:100px;text-align:center;font-size:12px;line-height:15px;font-weight:600;color:«titulo»}
.v-c4 .fila{top:204px;gap:10px;padding:30px 16px 6px}
.v-c4 .fila .tbx-card{width:104px}
.v-c4 .fila .sq{height:96px}
'''

JS_C4 = r'''
const MET=__MET__, row=document.getElementById('tbxRow'), res=document.getElementById('tbxRes');
const pon=heroe(document.getElementById('hfA'),document.getElementById('hfB'),document.getElementById('tbxRing'),84,52,96,MET,()=>{ res.classList.add('pulse'); setTimeout(()=>res.classList.remove('pulse'),220); });
const f=fila(row,id=>pon(id));
if(RM){ pon('jesus'); } else { sec.classList.add('pre'); alVer(()=>{ sec.classList.remove('pre'); pon('jesus'); f.entra(); }); }
'''


# ======================= D1 · Colección (propuesta McFly, rediagramada) =======================
# 11 cards con los mismos card_id y posiciones que A: cómo funciona → los 9 Theolings → llévala a casa.
# Cada Theoling dice quién es en su historia, para que se lea "figura + parlante = historia" y no "muñeco suelto".
# Jerarquía de botones: un solo botón principal (azul oscuro) en la card final; el resto son botones suaves teñidos.
NOMBRE_D1 = dict(CORTO, theodore="Theodore", archangel_michael="St. Michael")
# una línea por figura (borrador para Contenido)
LINEA_D1 = {"jesus": "Welcomes the little children", "theodore": "Theo's faithful donkey friend",
            "david": "Trusts God and faces Goliath", "noah": "Builds the ark and trusts God",
            "good_shepherd": "Seeks the one lost sheep", "mary": "Says yes to God",
            "joseph": "Keeps the Holy Family safe", "baby_jesus": "Born for us in Bethlehem",
            "archangel_michael": "Defends God's people"}
FLECHA = '<svg class="fl" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg>'


def _d1():
    H = 140                                              # alto visible de cada figura (igual para las 9)
    cards = ['<button class="tbx-card dc wide ctx" data-id="lifestyle" data-pos="1" data-dest="theobox_web" aria-label="How TheoBox works: place a figure and its Bible story begins. Opens in your browser">'
             '<span class="ph"><img src="assets/theobox/theobox-paso2-coloca.webp" alt=""><span class="eb">How it works</span></span>'
             '<span class="tx"><b class="nm">Place a figure.<br>The story begins.</b><span class="hs">Screen-free Bible stories, prayers and songs.</span>'
             '<span class="sb">See how it works' + FLECHA + '</span></span></button>']
    for i, f in enumerate(FIGS, start=2):
        k, pie = MET_C1[f]
        cards.append(f'<button class="tbx-card fig dc" data-id="{f}" data-pos="{i}" data-dest="theobox_web" aria-label="{LARGO[f]}, Theoling figure: {LINEA_D1[f]}. Opens in your browser">'
                     f'<span class="sq"><span class="bg"><span class="cv"></span></span>'
                     f'<img class="fg" data-k="{k}" style="height:{H}px;bottom:{round(12 - (1 - pie) * H)}px;transform-origin:50% {round(pie * 100)}%" src="{fig(f)}" alt="" draggable="false"></span>'
                     f'<span class="tx"><b class="nm">{NOMBRE_D1[f]}</b><span class="hs">{LINEA_D1[f]}</span><span class="sb">See figure{FLECHA}</span></span></button>')
    cx, base = 112, 142
    top_caja = base - 112
    cards.append('<button class="tbx-card dc wide home" data-id="complete_box" data-pos="11" data-dest="theobox_web" aria-label="Bring TheoBox home. Choose your TheoBox. Opens in your browser">'
                 '<span class="pr"><span class="halo" style="left:22px;top:-6px;width:180px;height:156px"></span>'
                 f'<img class="bxh" src="{BOX}" alt="" style="left:{cx - 56}px;top:{top_caja}px;width:112px;height:112px">'
                 f'<span class="anillo" style="opacity:1;left:{cx - 19}px;top:{top_caja + 27}px;width:38px;height:17px"></span>'
                 f'<img class="fh" src="{fig("jesus")}" alt="" style="{coloca("jesus", 66, cx, top_caja + 39)}">'
                 f'<img class="fh" src="{fig("theodore")}" alt="" style="{coloca("theodore", 76, 38, base + 2)}">'
                 f'<img class="fh" src="{fig("noah")}" alt="" style="{coloca("noah", 76, 188, base + 2)}"></span>'
                 '<span class="tx"><b class="nm">Bring TheoBox home</b><span class="hs">Start your family\'s collection.</span>'
                 '<span class="btn">Choose your TheoBox' + FLECHA + '</span></span></button>')
    return '<div class="fila" id="tbxRow">' + "".join(cards) + '</div>'


ESTILOS_D1 = '''
.v-d1 .fila{top:84px;gap:10px;padding:6px 16px 20px}
#tbx.v-d1 .fila .tbx-card.dc{display:flex;flex-direction:column;width:148px;height:288px;border-radius:22px;background:«tile»;box-shadow:«sombra»;text-align:left;overflow:visible;padding:0;border:0;font:inherit;touch-action:manipulation}
#tbx.v-d1 .fila .tbx-card.dc:focus-visible{outline:2px solid «acento»;outline-offset:3px}
#tbx.v-d1 .fila .tbx-card.wide{width:236px}
.v-d1 .dc .sq{flex:none;height:150px;margin:6px 6px 0;border-radius:17px}
.v-d1 .dc .bg{background:«onda»;box-shadow:none}
.v-d1 .dc .cv{left:-20px;right:-20px;bottom:-66px;height:106px}
.v-d1 .dc .fg{filter:drop-shadow(0 5px 5px rgba(2,37,79,.2))}
.v-d1 .dc .tx{flex:1;display:flex;flex-direction:column;padding:12px 12px 14px 14px}
.v-d1 .dc .nm{font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:17px;line-height:20px;letter-spacing:-.2px;color:«titulo»;white-space:nowrap}
.v-d1 .dc .hs{margin-top:4px;font-size:13px;line-height:17px;color:«texto»;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.v-d1 .dc .sb{margin-top:auto;align-self:flex-start;display:inline-flex;align-items:center;gap:5px;height:32px;padding:0 12px 0 13px;border-radius:16px;background:color-mix(in srgb,«acento» 14%,transparent);color:«titulo»;font:700 13px/1 'Neue Montreal',Mulish,sans-serif;white-space:nowrap;transition:background 120ms ease-out}
#tbx.v-d1 .fila .tbx-card.dc:active .sb{background:color-mix(in srgb,«acento» 24%,transparent)}
.v-d1 .dc .sb .fl{color:«acento»}
.v-d1 .dc .fl{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.v-d1 .ctx .ph{position:relative;flex:none;height:150px;margin:6px 6px 0;border-radius:17px;overflow:hidden}
.v-d1 .ctx .ph img{width:100%;height:100%;object-fit:cover;object-position:32% 44%;transform:scale(1.12);transform-origin:32% 44%}
.v-d1 .ctx .eb{position:absolute;left:10px;top:10px;height:26px;padding:0 11px;display:flex;align-items:center;border-radius:13px;background:rgba(255,255,255,.94);color:#00516D;font:700 12px/1 'Neue Montreal',Mulish,sans-serif;letter-spacing:.2px;box-shadow:0 2px 6px rgba(0,8,43,.12)}
.v-d1 .ctx .nm,.v-d1 .home .nm{font-size:18px;line-height:21px}
#tbx.v-d1 .fila .tbx-card.home{background:#F5F1E8}
.v-d1 .home .pr{position:relative;flex:none;height:150px;margin:6px 6px 0;border-radius:17px;overflow:visible;background:radial-gradient(ellipse 90% 46% at 50% 104%,#EADFC6 62%,transparent 63%)}
.v-d1 .home .pr img{position:absolute;filter:drop-shadow(0 4px 4px rgba(2,37,79,.22))}
.v-d1 .home .pr .bxh{filter:drop-shadow(0 10px 12px rgba(2,37,79,.2))}
.v-d1 .home .halo{background:radial-gradient(closest-side,rgba(255,206,110,.55),rgba(255,236,180,0))}
.v-d1 .home .nm{color:#02254F}
.v-d1 .home .hs{color:#4A6786}
.v-d1 .home .btn{margin-top:auto;align-self:flex-start;display:inline-flex;align-items:center;gap:6px;height:40px;padding:0 16px 0 18px;border-radius:20px;background:#02254F;color:#FFFFFF;font:700 14px/1 'Neue Montreal',Mulish,sans-serif;white-space:nowrap;box-shadow:0 6px 14px rgba(2,37,79,.22);transition:transform 100ms ease-out}
#tbx.v-d1 .fila .tbx-card.home:active .btn{transform:scale(.97)}
'''

JS_D1 = r'''
const row=document.getElementById('tbxRow'), f=fila(row);
if(!RM){ sec.classList.add('pre'); alVer(()=>{ sec.classList.remove('pre'); f.entra(); }); }
'''


# ======================= E · Theolings primero (feedback de Rodri, 1 dic 2026) =======================
# B sin la card How it works: la cabecera ya explica el producto (parlante + Theoling que cambia con el carrusel)
# y el carrusel arranca con Jesus, el mismo que está sobre el parlante. Shop now sigue bajo el texto,
# más grande (196 × 46), para que no se pierda.
FLECHA_RECTA = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>'


def _met_e(alto):
    """k y pie para que la parte sólida de cada figura mida `alto` pt (cabezas a la misma línea) y apoye en su base."""
    import pathlib
    from PIL import Image
    raiz = pathlib.Path(__file__).resolve().parent.parent / "assets" / "theobox"
    vis = {}
    for f in FIGS:
        im = Image.open(raiz / f"fig-{f}.webp"); h = im.size[1]
        a = im.split()[-1].point(lambda v: 255 if v > 160 else 0).getbbox()
        vis[f] = ((a[3] - a[1]) / h, a[3] / h)
    H0 = round(alto / vis["jesus"][0])                     # alto de la imagen para una figura de pie
    return H0, {f: (round(alto / (v * H0), 3), round(b, 3)) for f, (v, b) in vis.items()}


E_ALTO, E_BASE = 130, 8           # parte visible de cada figura y aire bajo su base
E_FH, MET_E = _met_e(E_ALTO)


def e_ordena(html):
    import re
    html = html.replace('<section id="tbx" class="v-e v-c1"', f'<section id="tbx" class="v-e v-c1" data-fh="{E_FH}" data-fb="{E_BASE}" data-met=\'{q(MET_E)}\'', 1)
    html = html.replace('padding-top: 31px; ', 'padding-top: 7px; ', 1)      # contenido 24 pt más arriba; la onda del fondo no se mueve
    html = re.sub(r'<button class="tbx-card dbl how" data-id="lifestyle".*?</button>', '', html, count=1, flags=re.S)
    i = html.index('<button class="tbx-shop" id="tbxShop"'); j = html.index('</button>', i) + 9
    boton = re.sub(r'<svg class="ar".*?</svg>', FLECHA_RECTA, html[i:j], flags=re.S)
    html = html[:i] + boton + html[j:]      # el amarillo de A se queda en el encabezado (flecha recta, como los demás)
    # copy aprobado (2 dic 2026): NEW PRODUCT · Meet TheoBox · Place a figure on top… · Shop TheoBox →
    html = html.replace('<p>Place one of 9 Theolings on top and its Bible story begins.</p>', '<p>Place a figure on top to hear a Bible story, song, or prayer.</p>', 1)
    i = html.index('<button class="tbx-shop" id="tbxShop"'); j = html.index('</button>', i) + 9
    html = html[:i] + html[i:j].replace('Shop now', 'Shop TheoBox') + html[j:]
    # Shop now debajo de cada Theoling (dentro de su card: el toque cuenta como clic de esa card)
    SHP = '<span class="shp"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6.3 7.6h11.4a1.6 1.6 0 0 1 1.58 1.35l1.5 9.5a2 2 0 0 1-1.98 2.3H5.2a2 2 0 0 1-1.98-2.3l1.5-9.5A1.6 1.6 0 0 1 6.3 7.6Z"/><path d="M8.7 7.6a3.3 3.3 0 0 1 6.6 0"/><path d="M9.2 10.6a2.8 2.8 0 0 0 5.6 0"/></svg>Shop now</span>'      # cápsula con la bolsa del botón amarillo, sin flecha
    html = re.sub(r'(<button class="tbx-card" data-id="\w+"[^>]*aria-label="[^"]*?)(\. Opens in your browser">.*?<span class="lb">[^<]*</span>)',
                  lambda m: m.group(1) + '. Shop now' + m.group(2) + SHP, html, flags=re.S)
    # etiqueta que separa el parlante (físico) de la app (digital)
    a = html.index('<span class="tbx-new">'); b = html.index('</span>', html.index('class="s2"', a)) + 7
    TAG = ''                                              # 2 dic 2026: la etiqueta pasa a ser ✦ New product ✦
    nuevo = html[a:b].replace('</svg>New<', '</svg>New product<', 1); m = re.search(r'<svg class="s2".*?</svg>', nuevo, flags=re.S)
    nuevo = nuevo[:m.start()] + nuevo[m.end():]           # la estrella final pasa al final de la etiqueta: ✦ New · Physical device ✦
    html = html[:a] + '<span class="tbx-eb">' + nuevo + TAG + m.group(0) + '</span>' + html[b:]
    # posiciones seguidas desde 1 (Jesus) hasta 10 (Bring TheoBox home)
    n = iter(range(1, 20))
    html = re.sub(r'data-pos="\d+"', lambda m: f'data-pos="{next(n)}"', html)
    # la etiqueta de la última card se lee como enlace, del tamaño de las demás
    html = html.replace('<span class="lb">Shop TheoBox' + EXT + '</span>', '<span class="lb">Shop TheoBox' + FLECHA_RECTA.replace('class="ar"', 'class="fr"') + '</span>', 1)
    # última card: parlante + Jesus más grandes, ocupando todo el alto de la card a la derecha del texto
    i = html.index('<span class="halo2"></span>'); j = html.index('>', html.index('<img class="hf1"')) + 1
    html = html[:i] + '<span class="grp">' + html[i:j] + '</span>' + html[j:]
    # la última card sigue el mismo patrón que las demás: imagen + nombre + Shop now debajo
    html = re.sub(r'<span class="btn">Choose yours.*?</span>', '', html, count=1, flags=re.S)
    html = re.sub(r'<span class="lb">Shop TheoBox<svg.*?</svg></span>', '', html, count=1, flags=re.S)     # sin etiqueta debajo: el botón va dentro
    html = html.replace('<span class="p">The Bible story speaker</span></span>', '<span class="p">The Bible story speaker</span>' + SHP + '</span>', 1)
    html = html.replace('Choose yours. Opens in your browser', 'Shop now. Opens in your browser', 1)
    return html


def estilos_e(c):
    return "<style>" + B._pinta('''
#tbx.v-e .tbx-h{height:176px}
#tbx.v-e .tbx-tx{align-self:center;margin:0}
#tbx.v-e .tbx-h p{max-width:200px}
#tbx.v-e .tbx-eb{display:flex;align-items:center;gap:7px;margin-bottom:6px}
#tbx.v-e .tbx-eb .tbx-new{margin:0}
#tbx.v-e .tbx-sep{width:3px;height:3px;border-radius:50%;background:«nuevo»;opacity:.6}
#tbx.v-e .tbx-tag{color:«nuevo»;font:500 13px/16px 'Neue Montreal',Mulish,sans-serif;letter-spacing:.2px;white-space:nowrap}
#tbx.v-e .hero-box{height:112px;transform:scale(1.02);translate:0 12px}
#tbx.v-e .tbx-row{margin-top:0;padding-top:30px}
#tbx.v-e .tbx-card{flex-basis:134px}
#tbx.v-e .tbx-card.dbl{flex-basis:278px}
#tbx.v-e .tbx-card .sq{height:124px}
#tbx.v-e .tbx-card .fg{height:''' + str(E_FH) + '''px}
#tbx.v-e .home .tx{top:12px;bottom:12px}
#tbx.v-e .home .halo2,#tbx.v-e .home .hb,#tbx.v-e .home .hr,#tbx.v-e .home .hf1{translate:8px -9px}
#tbx.v-e .home .grp{position:absolute;inset:0;transform-origin:210px 116px;transform:translate(10px,54px) scale(1.4);pointer-events:none}
#tbx.v-e .tbx-h .tbx-shop{margin-top:14px}
#tbx.v-e .tbx-h .tbx-shop svg.ar{margin-left:2px}
#tbx.v-e .tbx-card{gap:6px}
#tbx.v-e .tbx-card .shp{align-self:center;display:inline-flex;align-items:center;gap:5px;height:28px;margin-top:2px;padding:0 11px 0 12px;border-radius:14px;background:#F5DB78;color:#06325A;font:700 13px/1 'Neue Montreal',Mulish,sans-serif;white-space:nowrap}
#tbx.v-e .tbx-card .shp svg.fr{width:13px;height:13px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
#tbx.v-e .home .lb{color:«acento»;font-weight:700;display:flex;align-items:center;gap:5px}
#tbx.v-e .home .btn svg.fr{width:14px;height:14px;margin-left:6px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
#tbx.v-e .home .lb svg.fr{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
/* ===== limpieza (C): jerarquía tipográfica y botones ===== */
#tbx.v-e .tbx-eb{gap:6px;margin-bottom:8px}
#tbx.v-e .tbx-eb svg{display:block;flex:none;width:10px;height:10px;fill:«nuevo»}
#tbx.v-e .tbx-eb .tbx-new,#tbx.v-e .tbx-tag{color:«nuevo»;font:700 11.5px/14px 'Neue Montreal',Mulish,sans-serif;letter-spacing:.08em;text-transform:uppercase}
#tbx.v-e .tbx-sep{width:3px;height:3px;opacity:.7}
#tbx.v-e .tbx-h h2{font-size:28px;line-height:30px;letter-spacing:-.6px;margin:0 0 8px}
#tbx.v-e .tbx-h p{font-size:14px;line-height:20px;letter-spacing:0}
#tbx.v-e .tbx-card .lb{font-weight:500;font-size:14px;line-height:18px;letter-spacing:-.1px;text-align:center}
#tbx.v-e .tbx-card.act .lb{font-weight:700}
#tbx.v-e .home .sq{height:182px}   /* llega hasta la línea de los Shop now de las demás cards */
#tbx.v-e .tbx-card.home .shp{align-self:flex-start;margin-top:16px;height:36px;min-width:0;padding:0 18px;border-radius:18px;font-size:14px;background:#02254F;color:#FFFFFF;box-shadow:none}
#tbx.v-e .tbx-card .shp{height:28px;min-width:84px;justify-content:center;margin-top:0;padding:0 14px;border-radius:14px;background:«capsula»;color:«cta»;font:700 13px/1 'Neue Montreal',Mulish,sans-serif;letter-spacing:.1px;box-shadow:0 1px 2px rgba(2,37,79,.08),0 2px 8px rgba(2,37,79,.06);transition:transform 100ms ease-out}
#tbx.v-e .tbx-card:active .shp{transform:scale(.96)}
#tbx.v-e .tbx-card .shp{gap:5px;font-weight:500}
#tbx.v-e .tbx-card .shp svg.ic{width:14px;height:14px;flex:none;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
#tbx.v-e .home .tx{justify-content:center;top:0;bottom:0}
#tbx.v-e .home .tx{left:16px;width:140px}
#tbx.v-e .home .tx b{font-size:19px;line-height:22px;letter-spacing:-.4px}
#tbx.v-e .home .tx .p{margin-top:6px;font-size:13px;line-height:18px}
''', c) + "</style>"
