"""Opción B de la sección TheoBox (pedido de Fran, 30 nov 2026: figuras más grandes).
B2 · Escenario: la TheoBox grande con un Theoling encima, el nombre y Shop now a la izquierda, y un estante con los 9 abajo.
B3 · Pop-out: carrusel de cards; en cada una el Theoling está parado sobre una TheoBox y sale por arriba de la card.
Misma caja que la opción A: 390 × 340 pt. La usa tools/build.py."""

FIGS = ["jesus", "theodore", "david", "noah", "good_shepherd", "mary", "joseph", "baby_jesus", "archangel_michael"]
CORTO = {"jesus": "Jesus", "theodore": "Theodore", "david": "David", "noah": "Noah", "good_shepherd": "Good Shepherd",
         "mary": "Mary", "joseph": "Joseph", "baby_jesus": "Baby Jesus", "archangel_michael": "St. Michael"}
LARGO = {"jesus": "Jesus", "theodore": "Theodore the Donkey", "david": "David", "noah": "Noah",
         "good_shepherd": "Jesus, the Good Shepherd", "mary": "Mary", "joseph": "Joseph",
         "baby_jesus": "Baby Jesus", "archangel_michael": "Archangel Michael"}
# una línea por figura (pendiente de revisión de Contenido)
HISTORIA = {"jesus": "Lets the little children come", "theodore": "Theo's faithful donkey friend",
            "david": "Trusts God and faces Goliath", "noah": "Builds the ark and trusts God",
            "good_shepherd": "Finds the one lost sheep", "mary": "Says yes to God",
            "joseph": "Keeps the Holy Family safe", "baby_jesus": "Born for us in Bethlehem",
            "archangel_michael": "Defends God's people"}

def _metricas():
    """k = cuánto agrandar cada figura para que todas se vean del mismo alto; pie = dónde están los pies (0–1)."""
    import pathlib
    from PIL import Image
    raiz = pathlib.Path(__file__).resolve().parent.parent / "assets" / "theobox"
    out = {}
    for f in FIGS:
        im = Image.open(raiz / f"fig-{f}.webp"); a = im.split()[-1].getbbox(); h = im.size[1]
        out[f] = (round(min(1.3, .88 * h / (a[3] - a[1])), 3), round(a[3] / h, 3))
    return out
MET = _metricas()

EXT = '<svg class="ext" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg>'
ESTRELLA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.1 6.4 6.4 2.1-6.4 2.1L12 19.5l-2.1-6.4L3.5 11l6.4-2.1z"/></svg>'


def _pinta(txt, c):
    for k, v in c.items():
        txt = txt.replace("«" + k + "»", v)
    return txt


def _onda(c, alto=340):
    return (f'<svg class="tbx-onda" viewBox="0 0 390 {alto}" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="tbxGrad" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c["onda"]}" stop-opacity="1"/><stop offset=".55" stop-color="{c["onda"]}" stop-opacity=".6"/><stop offset="1" stop-color="{c["onda"]}" stop-opacity="0"/></linearGradient></defs>'
            f'<path d="M0,16 C45,9 95,8 140,13 C190,19 250,20 300,13 C335,9 365,9 390,11 L390,{alto - 16} C350,{alto - 21} 300,{alto - 19} 255,{alto - 13} C205,{alto - 6} 130,{alto - 5} 80,{alto - 12} C50,{alto - 16} 25,{alto - 17} 0,{alto - 14} Z" fill="url(#tbxGrad)"/></svg>')


def _cabecera(con_boton=True):
    boton = ('<button class="tbx-shop" id="tbxShop" type="button" aria-label="Shop now. Opens in your browser">Shop now'
             '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg></button>') if con_boton else ''
    return ('<div class="tbx-hb"><div class="tt"><span class="tbx-new">' + ESTRELLA + 'New' + ESTRELLA.replace('<svg', '<svg class="s2"', 1) +
            '</span><h2>Meet TheoBox</h2></div>' + boton + '</div>')


def seccion(variante, c, top, alto):
    abre = f'<section id="tbx" class="v-{variante}" aria-label="TheoBox" style="position: absolute; left: 0; top: {top}px; width: 390px; height: {alto}px; z-index: 2; box-sizing: border-box">'
    if variante == "b2":
        # izquierda: quién es + Shop now · derecha: la TheoBox con la figura encima · abajo: estante con los 9 Theolings
        items = "".join(f'<button class="it" type="button" role="tab" aria-selected="false" data-i="{i}" data-id="{f}" data-k="{MET[f][0]}" aria-label="{LARGO[f]}">'
                        f'<img src="assets/theobox/fig-{f}.webp" alt="" draggable="false"></button>' for i, f in enumerate(FIGS))
        cuerpo = ('<div class="info"><b class="nm" id="capN">Jesus</b><p id="capS">' + HISTORIA["jesus"] + '. Place it on TheoBox and the story begins.</p>'
                  '<button class="tbx-shop" id="tbxShop" type="button" aria-label="Shop now. Opens in your browser"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6.3 7.6h11.4a1.6 1.6 0 0 1 1.58 1.35l1.5 9.5a2 2 0 0 1-1.98 2.3H5.2a2 2 0 0 1-1.98-2.3l1.5-9.5A1.6 1.6 0 0 1 6.3 7.6Z"/><path d="M8.7 7.6a3.3 3.3 0 0 1 6.6 0"/></svg>Shop now'
                  '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg></button></div>'
                  '<div class="hero" id="tbxHero" role="button" tabindex="0" aria-label="Jesus on TheoBox. Opens in your browser">'
                  '<span class="halo"></span><img class="bx" src="assets/theobox/theobox-frente.webp" alt="" draggable="false"><span class="ring" id="tbxRing"></span>'
                  '<img class="hf" id="hfA" alt="" draggable="false"><img class="hf" id="hfB" alt="" draggable="false"></div>'
                  '<div class="shelf" id="tbxShelf" role="tablist" aria-label="Choose a Theoling"><span class="pill" id="tbxPill"></span>' + items + '</div>')
        return abre + _onda(c, alto) + _cabecera(False) + cuerpo + '</section>'
    tiles = []
    for i, f in enumerate(FIGS, start=1):
        k, pie = MET[f]
        tiles.append(f'<button class="tbx-card fig" data-id="{f}" data-pos="{i}" data-dest="theobox_web" aria-label="{LARGO[f]} on TheoBox. Opens in your browser">'
                     f'<span class="sq"><span class="bg"><span class="cv"></span></span><img class="mb" src="assets/theobox/theobox-frente.webp" alt="" draggable="false"><span class="gl"></span>'
                     f'<img class="fg" data-k="{k}" style="bottom:{round(68 - (1 - pie) * 150)}px;transform-origin:50% {round(pie * 100)}%" src="assets/theobox/fig-{f}.webp" alt="" draggable="false"></span>'
                     f'<span class="lb">{CORTO[f]}</span></button>')
    tiles.append('<button class="tbx-card dbl" data-id="lifestyle" data-pos="10" data-dest="theobox_web" aria-label="How TheoBox works. Opens in your browser">'
                 '<span class="sq"><span class="bg"><img class="ph" src="assets/theobox/theobox-paso2-coloca.webp" alt=""><span class="hsc"></span></span>'
                 '<span class="hw">How it works</span></span><span class="lb">Learn more' + EXT + '</span></button>')
    tiles.append('<button class="tbx-card dbl buy" data-id="complete_box" data-pos="11" data-dest="theobox_web" aria-label="Bring TheoBox home. Choose yours. Opens in your browser">'
                 '<span class="sq"><span class="bg"></span><span class="bt"><b>Bring<br>TheoBox home</b><span class="btn">Choose yours' + EXT + '</span></span>'
                 '<span class="prod"><img class="sp" src="assets/theobox/theobox-frente.webp" alt=""><img class="f1" src="assets/theobox/fig-jesus.webp" alt=""></span></span>'
                 '<span class="lb">Shop TheoBox' + EXT + '</span></button>')
    cuerpo = '<div class="tbx-row" id="tbxRow">' + "".join(tiles) + '</div>'
    return abre + _onda(c, alto) + _cabecera() + cuerpo + '</section>'


ESTILOS_COMUNES = '''
#tbx{font-family:Mulish,system-ui,sans-serif;color:«titulo»}
#tbx button{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer;text-align:left;-webkit-tap-highlight-color:transparent}
#tbx img{-webkit-user-drag:none;user-select:none;-webkit-user-select:none}
.tbx-onda{position:absolute;left:0;top:-39px;width:390px;height:calc(100% + 39px);z-index:0;pointer-events:none}
.tbx-hb{position:absolute;left:16px;right:16px;top:22px;z-index:5;display:flex;align-items:flex-end;justify-content:space-between}
.tbx-new{display:flex;align-items:center;gap:5px;margin-bottom:4px;color:«nuevo»;font-family:'Neue Montreal',Mulish,sans-serif;font-weight:500;font-size:13px;line-height:16px;letter-spacing:.3px}
.tbx-new svg{width:11px;height:11px;fill:«nuevo»}
.tbx-hb h2{font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:30px;line-height:34px;letter-spacing:-.6px;margin:0;color:«titulo»}
#tbx .tbx-shop{display:inline-flex;align-items:center;gap:6px;height:34px;margin-bottom:1px;padding:0 14px 0 16px;border-radius:17px;background:#F5DB78;color:#06325A;font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:14px;box-shadow:0 4px 12px rgba(0,81,109,.12);transition:transform 100ms ease-out}
#tbx .tbx-shop:active{transform:scale(.96)}
#tbx .tbx-shop svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
#tbx svg.ext{width:12px;height:12px;margin-left:4px;flex:none;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;vertical-align:-1px}
#tbx .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
#tbx .sr:focus-visible{position:absolute;width:auto;height:auto;clip:auto;left:16px;bottom:4px;padding:4px 8px;border-radius:8px;background:«tile»;outline:2px solid «acento»;z-index:20}
.tbx-web{position:absolute;left:16px;right:16px;bottom:104px;z-index:60;display:flex;justify-content:center;pointer-events:none}
.tbx-web .toast{display:flex;align-items:center;gap:12px;width:100%;max-width:358px;padding:12px 16px 12px 12px;border-radius:18px;background:«aviso»;color:«aviso_tx»;box-shadow:0 12px 30px rgba(0,8,43,.35);font-family:Mulish,sans-serif;opacity:0;transform:translateY(16px) scale(.98);transition:opacity 220ms ease,transform 320ms cubic-bezier(.2,.7,.2,1)}
.tbx-web.open .toast{opacity:1;transform:none}
.tbx-web .ico{width:40px;height:40px;border-radius:12px;background:#F5DB78;color:#06325A;display:grid;place-items:center;flex:none}
.tbx-web .ico svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.tbx-web b{display:block;font:700 15px/20px 'Neue Montreal',Mulish,sans-serif}
.tbx-web small{display:block;font-size:13px;line-height:18px;color:«aviso_sub»}
body:has(.tbx-web.open) #temaBtn, body:has(.tbx-web.open) #varSw{opacity:0;pointer-events:none}
'''

ESTILOS_B2 = '''
.v-b2 .info{position:absolute;left:16px;top:90px;width:180px;z-index:4}
.v-b2 .info .nm{display:block;font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:20px;line-height:24px;letter-spacing:-.2px;color:«acento»;transition:opacity 140ms ease-out}
.v-b2 .info p{margin:4px 0 0;min-height:60px;font-size:14px;line-height:20px;color:«texto»;transition:opacity 140ms ease-out}
.v-b2 .info .swap{opacity:0}
#tbx.v-b2 .tbx-shop{height:44px;margin-top:14px;padding:0 18px 0 16px;border-radius:22px;font-size:15px;gap:8px}
#tbx.v-b2 .tbx-shop svg.ic{width:18px;height:18px;stroke-width:2.2}
.v-b2 .hero{position:absolute;left:200px;top:14px;width:190px;height:238px;z-index:3;touch-action:pan-y;cursor:pointer;outline:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}
.v-b2 .hero .halo{position:absolute;left:-8px;top:36px;width:214px;height:214px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,206,110,.45),rgba(255,236,180,0));pointer-events:none}
.v-b2 .hero .bx{position:absolute;left:24px;top:79px;width:150px;height:150px;pointer-events:none;filter:drop-shadow(0 12px 14px rgba(2,37,79,.2));transition:transform 100ms ease-out;transform-origin:50% 100%}
.v-b2 .hero:active .bx{transform:scale(.98)}
.v-b2 .hero .ring{position:absolute;left:72px;top:115px;width:54px;height:25px;border-radius:50%;pointer-events:none;background:radial-gradient(closest-side,rgba(255,206,64,0) 50%,rgba(255,200,48,.95) 74%,rgba(255,206,64,0) 100%);box-shadow:0 0 18px 5px rgba(255,196,40,.45);filter:blur(1.2px);opacity:0;transition:opacity 220ms ease-out}
.v-b2 .hero .ring.lit,.v-b2 .hero:focus-visible .ring{opacity:1}
.v-b2 .hero .hf{position:absolute;left:37px;top:7px;width:124px;height:124px;pointer-events:none;opacity:0;will-change:transform,opacity;filter:drop-shadow(0 6px 6px rgba(2,37,79,.22))}
.v-b2 .shelf{position:absolute;left:16px;top:264px;width:358px;height:62px;display:flex;border-radius:20px;background:«tile»;box-shadow:«sombra»;z-index:4;touch-action:pan-y;user-select:none;-webkit-user-select:none}
.v-b2 .shelf .pill{position:absolute;left:0;top:4px;width:39.78px;height:54px;border-radius:14px;background:«curva»;will-change:transform}
.v-b2 .shelf .it{position:relative;flex:0 0 39.78px;height:62px;border-radius:14px}
.v-b2 .shelf .it img{position:absolute;left:50%;bottom:7px;height:46px;width:auto;transform-origin:50% 100%;transform:translateX(-50%) scale(.9);pointer-events:none;will-change:transform}
.v-b2 .shelf .it:focus-visible{outline:2px solid «acento»;outline-offset:-2px}
#tbx.v-b2.pre .shelf .it img,#tbx.v-b2.pre .info{opacity:0}
'''

ESTILOS_B3 = '''
.tbx-row{position:absolute;left:0;top:80px;width:390px;display:flex;gap:10px;overflow-x:auto;padding:74px 16px 6px;box-sizing:border-box;scroll-snap-type:x mandatory;scroll-padding-inline:16px;scrollbar-width:none;overscroll-behavior-x:contain}
.tbx-row::-webkit-scrollbar{display:none}
.tbx-row.dragging{scroll-snap-type:none;cursor:grabbing}
.tbx-card{flex:0 0 128px;scroll-snap-align:start;display:flex;flex-direction:column;gap:6px;user-select:none;-webkit-user-select:none;transition:transform 100ms ease-out}
.tbx-card:active{transform:scale(.97)}
.tbx-card.dbl{flex-basis:266px}
.tbx-card img{pointer-events:none}
.tbx-card .sq{position:relative;display:block;height:150px;border-radius:22px}
.tbx-card .bg{position:absolute;inset:0;border-radius:inherit;overflow:hidden;background:«tile»;box-shadow:«sombra»}
.tbx-card .cv{position:absolute;left:-14px;right:-14px;bottom:-74px;height:126px;border-radius:50%;background:«curva»}
.tbx-card .mb{position:absolute;left:18px;bottom:8px;width:92px;height:92px;filter:drop-shadow(0 6px 8px rgba(2,37,79,.2))}
.tbx-card .gl{position:absolute;left:47px;top:71px;width:34px;height:16px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,206,64,0) 48%,rgba(255,200,48,.95) 74%,rgba(255,206,64,0) 100%);box-shadow:0 0 12px 3px rgba(255,196,40,.45);filter:blur(1px);opacity:0;pointer-events:none}
.tbx-card .fg{position:absolute;left:50%;height:150px;width:auto;transform:translateX(-50%) scale(.86);will-change:transform;filter:drop-shadow(0 5px 5px rgba(2,37,79,.22))}
.tbx-card .lb{font-family:'Neue Montreal',Mulish,sans-serif;font-weight:500;font-size:14px;line-height:16px;color:«titulo»;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:0 4px;text-align:center;transition:color 160ms ease-out}
.tbx-card.act .lb{color:«acento»;font-weight:700}
.tbx-card.dbl .lb{text-align:left}
.tbx-card .ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:30% 42%}
.tbx-card .hsc{position:absolute;inset:0;background:linear-gradient(to left,rgba(0,8,43,.72),rgba(0,8,43,.35) 45%,transparent 70%)}
.tbx-card .hw{position:absolute;right:14px;bottom:14px;z-index:2;color:#FFFFFF;font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:19px;line-height:22px}
.tbx-card.buy .bg{background:#F5F1E8}
.tbx-card.buy .bt{position:absolute;left:14px;top:14px;bottom:14px;width:130px;display:flex;flex-direction:column;justify-content:space-between;z-index:2}
.tbx-card.buy .bt b{font-family:'Neue Montreal',Mulish,sans-serif;font-weight:500;font-size:18px;line-height:21px;letter-spacing:-.2px;color:#02254F}
.tbx-card.buy .btn{align-self:flex-start;display:inline-flex;align-items:center;height:34px;padding:0 14px;border-radius:17px;background:#02254F;color:#FFFFFF;font-family:'Neue Montreal',Mulish,sans-serif;font-weight:700;font-size:14px;white-space:nowrap}
.tbx-card.buy .prod{position:absolute;right:0;top:0;bottom:0;width:120px}
.tbx-card.buy .prod img{position:absolute}
.tbx-card.buy .sp{right:4px;bottom:8px;width:110px;height:110px;filter:drop-shadow(0 6px 8px rgba(2,37,79,.18))}
.tbx-card.buy .f1{right:57px;bottom:80px;height:96px;transform:translateX(50%);filter:drop-shadow(0 3px 3px rgba(2,37,79,.22))}
#tbx.pre .tbx-card{opacity:0}
'''

# muelle (spring) en el estilo de Apple: damping (1 = sin rebote) + response (s). Arranca desde el valor que se ve
# y hereda la velocidad del dedo; se puede interrumpir en cualquier frame.
JS_COMUN = r'''
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
function spring(from,to,v0,o,on,done){ const k=Math.pow(2*Math.PI/o.response,2), c=4*Math.PI*o.damping/o.response;
  let x=from,v=v0||0,last=performance.now(),id=0,alive=true;
  const step=t=>{ const dt=Math.min(.034,(t-last)/1000); last=t;
    for(let i=0;i<6;i++){ const h=dt/6, a=-k*(x-to)-c*v; v+=a*h; x+=v*h; }
    if(Math.abs(v)<.02&&Math.abs(x-to)<.002){ x=to; v=0; on(x); alive=false; done&&done(); return; }
    on(x); id=requestAnimationFrame(step); };
  if(RM){ x=to; on(x); alive=false; done&&done(); } else id=requestAnimationFrame(step);
  return { stop(){ cancelAnimationFrame(id); alive=false; }, get x(){return x}, get v(){return v}, get alive(){return alive} }; }
const project=(v,d=.998)=>(v/1000)*d/(1-d);                      // dónde se detendría un flick (px)
const rubber=(o,dim,c=.55)=>(o*dim*c)/(dim+c*Math.abs(o));       // resistencia suave en los extremos
const placement=new URLSearchParams(location.search).get('placement')||'today';
const VERSION=document.getElementById('tbx').className.replace('v-','');
const props=(id,pos)=>({placement,carousel_id:'theobox_shop',card_id:id,card_position:pos,creative_id:'tbx_'+id,creative_version:VERSION,destination_id:'theobox_web',app_language:'en'});
const WEB='https://box.theopray.com/', web=document.getElementById('tbxWeb'); let tw=null;
function abrir(){ clearTimeout(tw); web.classList.add('open');
  setTimeout(()=>{ if(window.ReactNativeWebView) window.ReactNativeWebView.postMessage('open:'+WEB); else window.open(WEB,'_blank','noopener'); },900);
  tw=setTimeout(()=>web.classList.remove('open'),2600); }
document.getElementById('tbxShop').addEventListener('click',()=>{ console.info('eng_theobox_section_shop_now_click',{placement,section_id:'theobox_shop',cta_id:'shop_now',destination_id:'theobox_web',app_language:'en',creative_version:VERSION}); abrir(); });
const sec=document.getElementById('tbx'), scroller=sec.closest('.telefono')||document.scrollingElement;
function alVer(fn){ let hecho=false; const mira=()=>{ if(hecho)return; const r=sec.getBoundingClientRect(), v=scroller.getBoundingClientRect?scroller.getBoundingClientRect():{top:0,bottom:innerHeight};
    if(Math.min(r.bottom,v.bottom)-Math.max(r.top,v.top)>=r.height*.4){ hecho=true; fn(); } };
  scroller.addEventListener('scroll',mira,{passive:true}); requestAnimationFrame(mira); const t=setInterval(()=>{ mira(); if(hecho)clearInterval(t); },400); }
'''

JS_B2 = r'''
const NOM=%s, HIS=%s, IDS=%s, MET=%s, N=IDS.length;
const hero=document.getElementById('tbxHero'), ring=document.getElementById('tbxRing'), capN=document.getElementById('capN'), capS=document.getElementById('capS');
const shelf=document.getElementById('tbxShelf'), pillEl=document.getElementById('tbxPill'), items=[...shelf.querySelectorAll('.it')];
const W=358/N, FS=124, FEET=131;                     // figura del héroe: 124 pt, pies sobre el aro de la caja
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
let sel=-1, pill=0, pillAnim=null;
// --- estante: la pastilla sigue al dedo 1:1 y la figura elegida sube un poco ---
function renderShelf(){ pillEl.style.transform='translateX('+(pill*W)+'px)';
  items.forEach((it,i)=>{ const p=Math.max(0,1-Math.abs(i-pill)), k=+it.dataset.k;
    it.firstChild.style.transform='translateX(-50%) translateY('+(-4*p)+'px) scale('+k+')'; }); }
function moverPill(to,v0){ if(pillAnim)pillAnim.stop(); pillAnim=spring(pill,to,v0||0,{damping:1,response:.34},x=>{pill=x;renderShelf();}); }
// --- héroe: la figura que sale sube y se desvanece; la nueva cae sobre el aro con un rebote ---
const capas=[document.getElementById('hfA'),document.getElementById('hfB')]; let cur=0;
function pinta(l){ l.style.transform='translateY('+l._y+'px) scale('+l._k+')'; l.style.opacity=l._o; }
function cambia(i){ const sale=capas[cur], entra=capas[1-cur]; cur=1-cur; const id=IDS[i], k=MET[id][0], pie=MET[id][1];
  ring.classList.remove('lit');
  if(sale._a)sale._a.stop(); if(sale.src){ const y0=sale._y||0, o0=sale._o==null?1:sale._o;
    sale._a=spring(0,1,0,{damping:1,response:.22},t=>{ sale._y=y0-14*t; sale._o=o0*(1-t); pinta(sale); }); }
  if(entra._a)entra._a.stop(); entra.src='assets/theobox/fig-'+id+'.webp'; entra._k=k; entra.style.top=(FEET-FS*pie)+'px'; entra.style.transformOrigin='50% '+(pie*100)+'%';
  entra.style.zIndex=2; sale.style.zIndex=1; let tocado=false;
  entra._a=spring(-46,0,0,{damping:.55,response:.42},y=>{ entra._y=y; entra._o=Math.min(1,1+y/30); pinta(entra);
    if(!tocado&&y>-3){ tocado=true; ring.classList.add('lit'); if(navigator.vibrate) try{navigator.vibrate(6)}catch(e){} } });
  if(RM){ entra._y=0; entra._o=1; pinta(entra); ring.classList.add('lit'); } }
function elegir(i){ i=clamp(i,0,N-1); if(i===sel)return; sel=i;
  items.forEach((it,j)=>it.setAttribute('aria-selected',j===i?'true':'false'));
  capN.classList.add('swap'); capS.classList.add('swap');
  setTimeout(()=>{ capN.textContent=NOM[IDS[i]]; capS.textContent=HIS[IDS[i]]+'. Place it on TheoBox and the story begins.'; capN.classList.remove('swap'); capS.classList.remove('swap'); },RM?0:130);
  hero.setAttribute('aria-label',NOM[IDS[i]]+' on TheoBox. Opens in your browser');
  cambia(i); vista(i); }
function ir(i,v0){ i=clamp(i,0,N-1); moverPill(i,v0); elegir(i); }
// --- analytics: vista = figura sobre la caja 1 s seguida; clic = toque deliberado en la caja ---
const vistos=new Set(); let tv=null;
function vista(i){ clearTimeout(tv); tv=setTimeout(()=>{ if(sel===i&&!vistos.has(IDS[i])){ vistos.add(IDS[i]); console.info('eng_theobox_carousel_card_view',props(IDS[i],i+1)); } },1000); }
function toca(){ const p=props(IDS[sel],sel+1); console.info('eng_theobox_carousel_'+p.card_id+'_click',p); abrir(); }
// --- gesto en el estante: tocar elige; arrastrar recorre las figuras; soltar proyecta el momentum ---
let g=null;
shelf.addEventListener('pointerdown',e=>{ if(e.button>0)return; if(pillAnim)pillAnim.stop(); g={id:e.pointerId,x0:e.clientX,y0:e.clientY,drag:false,h:[{x:e.clientX,t:e.timeStamp}]}; });
shelf.addEventListener('pointermove',e=>{ if(!g||e.pointerId!==g.id)return; const dx=e.clientX-g.x0, dy=e.clientY-g.y0;
  if(!g.drag){ if(Math.abs(dx)>6&&Math.abs(dx)>Math.abs(dy)){ g.drag=true; shelf.setPointerCapture(e.pointerId); } else if(Math.abs(dy)>10){ g=null; return; } else return; }
  let p=(e.clientX-shelf.getBoundingClientRect().left)/W-.5;
  if(p<0)p=-rubber(-p*W,120)/W; if(p>N-1)p=N-1+rubber((p-N+1)*W,120)/W;
  pill=p; renderShelf(); elegir(Math.round(clamp(p,0,N-1))); g.h.push({x:e.clientX,t:e.timeStamp}); if(g.h.length>6)g.h.shift(); });
function sueltaShelf(e){ if(!g||e.pointerId!==g.id)return; const G=g; g=null;
  if(!G.drag){ if(e.type==='pointerup') ir(Math.floor((e.clientX-shelf.getBoundingClientRect().left)/W)); else ir(Math.round(pill)); return; }
  const a=G.h[0], b=G.h[G.h.length-1], v=(b.x-a.x)/Math.max(1,b.t-a.t)*1000;
  ir(Math.round(clamp(pill+project(v,.99)/W,0,N-1)), v/W); }
shelf.addEventListener('pointerup',sueltaShelf); shelf.addEventListener('pointercancel',sueltaShelf);
items.forEach((it,i)=>it.addEventListener('click',e=>{ if(e.detail===0) ir(i); }));   // teclado / lector de pantalla
shelf.addEventListener('keydown',e=>{ if(e.key==='ArrowRight'){ ir(sel+1); items[sel].focus(); e.preventDefault(); } if(e.key==='ArrowLeft'){ ir(sel-1); items[sel].focus(); e.preventDefault(); } });
// --- gesto en la caja: deslizar cambia de figura; tocar abre la web ---
let h=null;
hero.addEventListener('pointerdown',e=>{ if(e.button>0)return; h={id:e.pointerId,x0:e.clientX,y0:e.clientY,t0:e.timeStamp,drag:false}; });
hero.addEventListener('pointermove',e=>{ if(!h||e.pointerId!==h.id)return; const dx=e.clientX-h.x0, dy=e.clientY-h.y0;
  if(!h.drag&&Math.abs(dx)>10&&Math.abs(dx)>Math.abs(dy)){ h.drag=true; hero.setPointerCapture(e.pointerId); } else if(!h.drag&&Math.abs(dy)>10) h=null; });
hero.addEventListener('pointerup',e=>{ if(!h||e.pointerId!==h.id)return; const H=h; h=null; const dx=e.clientX-H.x0, v=dx/Math.max(1,e.timeStamp-H.t0)*1000;
  if(!H.drag){ toca(); return; } if(Math.abs(dx)>30||Math.abs(v)>300) ir(sel+(dx<0?1:-1)); });
hero.addEventListener('pointercancel',()=>{ h=null; });
hero.addEventListener('keydown',e=>{ if(e.key==='Enter'||e.key===' '){ toca(); e.preventDefault(); } if(e.key==='ArrowRight')ir(sel+1); if(e.key==='ArrowLeft')ir(sel-1); });
// --- entrada: el estante se llena de izquierda a derecha y Jesus aterriza sobre la caja ---
renderShelf();
if(RM){ ir(0); }
else { sec.classList.add('pre'); alVer(()=>{ sec.classList.remove('pre');
  items.forEach((it,i)=>{ const im=it.firstChild; im.style.opacity=0; setTimeout(()=>{ spring(18,0,0,{damping:1,response:.45},y=>{ im.style.translate='0 '+y+'px'; im.style.opacity=Math.min(1,1-y/18+.1); },()=>{ im.style.translate=''; im.style.opacity=''; }); },i*40); });
  setTimeout(()=>ir(0),220); }); }
'''

JS_B3 = r'''
const row=document.getElementById('tbxRow'), cards=[...row.querySelectorAll('.tbx-card')], figCards=cards.filter(c=>c.classList.contains('fig'));
const hops=new Map(), lleno=new Set();
const L=16, R=374;
function render(){ figCards.forEach(c=>{ const x=c.offsetLeft-row.scrollLeft, w=c.offsetWidth;
    const vis=Math.max(0,Math.min(x+w,R)-Math.max(x,L))/w;               // qué tanto de la card se ve (0–1)
    const fg=c.querySelector('.fg'), p=vis*vis, s=+fg.dataset.k, h=(hops.get(c)||{v:0}).v;
    fg.style.transform='translateX(-50%) translateY('+(-4*p+h)+'px) scale('+s+')';
    c.querySelector('.gl').style.opacity=Math.max(0,(p-.6)/.4);         // el aro de la TheoBox se enciende con la figura encima
    c.classList.toggle('act',vis>.98); c._vis=vis; }); }
function salta(c,v0){ const o=hops.get(c); if(o&&o.a)o.a.stop(); const st={v:0}; hops.set(c,st); if(RM)return;
  st.a=spring(0,0,v0,{damping:.5,response:.38},x=>{st.v=x;render();}); }
let raf=0; row.addEventListener('scroll',()=>{ if(!raf)raf=requestAnimationFrame(()=>{raf=0;render();}); },{passive:true});
// al detenerse: las figuras que acaban de entrar enteras dan un saltito sobre su caja (una vez cada vez que entran)
let tq=null; const quieto=()=>{ figCards.forEach(c=>{ if(c._vis>.98){ if(!lleno.has(c)){ lleno.add(c); salta(c,-220); } } else if(c._vis<.5) lleno.delete(c); }); };
if('onscrollend' in window) row.addEventListener('scrollend',quieto); else row.addEventListener('scroll',()=>{ clearTimeout(tq); tq=setTimeout(quieto,140); },{passive:true});
// analytics: vista al 50 % durante 1 s, una vez por card y visita
const seen=new Set(), tim=new Map();
const io=new IntersectionObserver(es=>es.forEach(e=>{const c=e.target,id=c.dataset.id;
  if(e.intersectionRatio>=.5&&document.visibilityState==='visible'){ if(seen.has(id)||tim.has(id))return; tim.set(id,setTimeout(()=>{tim.delete(id);seen.add(id);console.info('eng_theobox_carousel_card_view',props(id,+c.dataset.pos))},1000)); }
  else { clearTimeout(tim.get(id)); tim.delete(id); }}),{root:row,threshold:[0,.5,1]});
cards.forEach(c=>io.observe(c));
// arrastre con ratón (en el ordenador); en el teléfono el dedo desliza de forma nativa con su propio momentum
let d=null,moved=false;
row.addEventListener('pointerdown',e=>{moved=false; if(e.pointerType==='mouse')d={x:e.clientX,s:row.scrollLeft,h:[{x:e.clientX,t:e.timeStamp}]}});
row.addEventListener('pointermove',e=>{ if(!d)return; const dx=e.clientX-d.x; if(Math.abs(dx)>8){moved=true;row.classList.add('dragging');row.scrollLeft=d.s-dx;d.h.push({x:e.clientX,t:e.timeStamp});if(d.h.length>6)d.h.shift()} });
const up=()=>{ if(!d)return; if(row.classList.contains('dragging')){ const a=d.h[0],b=d.h[d.h.length-1],v=(b.x-a.x)/Math.max(1,b.t-a.t)*1000;
    const target=row.scrollLeft-project(v,.995); let best=cards[0]; cards.forEach(c=>{ if(Math.abs(c.offsetLeft-L-target)<Math.abs(best.offsetLeft-L-target))best=c });
    const to=Math.min(best.offsetLeft-L,row.scrollWidth-row.clientWidth);
    spring(row.scrollLeft,to,-v,{damping:1,response:.45},x=>{row.scrollLeft=x},()=>{row.classList.remove('dragging');quieto()}); } d=null };
row.addEventListener('pointerup',up); row.addEventListener('pointerleave',up); row.addEventListener('pointercancel',up);
row.addEventListener('click',e=>{ const c=e.target.closest('.tbx-card'); if(!c)return; if(moved){moved=false;return}
  const p=props(c.dataset.id,+c.dataset.pos); console.info('eng_theobox_carousel_'+p.card_id+'_click',p); abrir(); });
// entrada: las cards suben una tras otra y cada figura cae sobre su caja
render();
if(!RM){ sec.classList.add('pre'); alVer(()=>{ sec.classList.remove('pre');
  cards.forEach((c,i)=>{ c.style.opacity=0; setTimeout(()=>{ spring(24,0,0,{damping:1,response:.5},y=>{c.style.transform='translateY('+y+'px)';c.style.opacity=Math.min(1,1-y/24+.15)},()=>{c.style.transform='';c.style.opacity=''}); },i*50); });
  figCards.forEach((c,i)=>setTimeout(()=>{ if(c._vis>.98){ lleno.add(c); salta(c,-280); } },180+i*50)); }); }
else quieto();
'''

TOAST = ('<div class="tbx-web" id="tbxWeb" role="status" aria-live="polite"><div class="toast"><span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/></svg></span>'
         '<span><b>Opening in your browser</b><small>box.theopray.com</small></span></div></div>')


def estilos(variante, c):
    return "<style>" + _pinta(ESTILOS_COMUNES + (ESTILOS_B2 if variante == "b2" else ESTILOS_B3), c) + "</style>"


def script(variante):
    if variante == "b2":
        import json
        q = lambda d: json.dumps(d, ensure_ascii=False)
        cuerpo = JS_B2.replace('const NOM=%s, HIS=%s, IDS=%s, MET=%s', 'const NOM=' + q(CORTO) + ', HIS=' + q(HISTORIA) + ', IDS=' + q(FIGS) + ', MET=' + q(MET))
    else:
        cuerpo = JS_B3
    return TOAST + "<script>\n(()=>{" + JS_COMUN + cuerpo + "})();\n</script>"
