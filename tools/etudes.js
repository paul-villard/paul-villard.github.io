// Généré par tools/etudes.py : ne pas modifier _pv/etudes.js à la main.
(function(){
var E=__ETUDES__,CSS=__CSS__;
// Sections ajoutées aux pages projet, une fois que React a pris la main sur la page.
// Classe posée avant l'affichage : elle masque les textes Framer remplacés (voir etudes.css)
function marquer(){document.documentElement.classList.toggle('pv-colorz',/^\/(en\/)?portfolio\/colorz\/?$/.test(location.pathname))}
function style(){if(!document.getElementById('pv-css')){var s=document.createElement('style');s.id='pv-css';s.textContent=CSS;document.head.appendChild(s)}}
// Étapes d'un projet : la scène reste fixe, texte et image changent ensemble ; seul le passage du gris à la couleur suit le défilement
function film(R){
  var q=function(s){return [].slice.call(R.querySelectorAll(s))},cl=function(v){return Math.max(0,Math.min(1,v))},calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
  var F=q('.cz-film')[0],tx=q('.cz-tx'),co=q('.cz-c'),pa=q('.cz-pas button'),K=co.indexOf(q('.cz-k')[0]),deb=[],tot=0,act=-1,n0=0,V=q('.cz-res')[0],P=q('.cz-piste')[0],dx=0;
  co.forEach(function(c,i){deb.push(tot);tot+=i===K?1.9:.8});F.style.height=(tot+1)*100+'vh';
  // Longueur du passage des grands écrans : proportionnelle à ce qui dépasse, donc courte
  function mesurer(){dx=calme?0:Math.max(0,P.offsetWidth-V.clientWidth);V.style.height='calc(100svh + '+Math.round(dx*.75)+'px)'}
  function maj(){n0=0;
    if(dx)P.style.transform='translate3d('+-dx*cl((-V.getBoundingClientRect().top/(dx*.75)-.05)/.87)+'px,0,0)';else P.style.transform='';
    var y=cl(-F.getBoundingClientRect().top/(F.offsetHeight-innerHeight))*tot,n=0,w=cl((y-deb[K]-.35)/1.1),s=co[K].style;deb.forEach(function(d,i){if(y>=d)n=i});
    if(n!==act){act=n;[tx,co,pa].forEach(function(l){l.forEach(function(e,i){e.classList.toggle('on',i===n)})});pa.forEach(function(e,i){e.classList.toggle('vu',i<=n);if(i===n)e.setAttribute('aria-current','step');else e.removeAttribute('aria-current')})}
    if(calme)w=w>.4?1:0;s.setProperty('--w',w);s.setProperty('--o1',w>.2?1:0);s.setProperty('--o2',w<.8?1:0)}
  function suivre(){if(!R.isConnected){removeEventListener('scroll',suivre);removeEventListener('resize',taille);return}if(!n0)n0=requestAnimationFrame(maj)}
  function taille(){mesurer();suivre()}
  addEventListener('scroll',suivre,{passive:true});addEventListener('resize',taille);taille();
  pa.forEach(function(b,i){b.onclick=function(){scrollTo({top:F.getBoundingClientRect().top+scrollY+(deb[i]+.08)/tot*(F.offsetHeight-innerHeight),behavior:'instant'})}});
  // Le lien mène au prototype déjà ouvert : on clique à la place du visiteur sur son bouton « Tester » (tools/accueil/essai.js)
  q('.cz-b')[0].onclick=function(){var n=0;(function va(){
    var b=[].filter.call(document.querySelectorAll('main .pvt-b'),function(e){return e.offsetParent})[0],p=b?b.parentElement:document.querySelector('main [data-framer-name="Prototype"]');if(!p)return;
    var r=p.getBoundingClientRect();scrollTo({top:r.top+scrollY-Math.max(72,(innerHeight-r.height)/2),behavior:'instant'});
    if(b)setTimeout(function(){b.click()},150);else if(++n<25)setTimeout(va,200)})()};
}
function pret(el){return Object.keys(el).some(function(k){return k.indexOf('__react')===0})}
function poser(){
  var m=location.pathname.match(/^\/(en\/)?portfolio\/([^\/]+)\/?$/),cle='',d=document.querySelector('main [data-framer-name="Challenge"]');
  // La langue suit le contenu affiché, plus sûr que l'adresse pendant la bascule FR/EN.
  if(m)cle=m[2]+'.'+(d?(/^\s*Défi/.test(d.textContent)?'fr':'en'):(m[1]?'en':'fr'));
  document.querySelectorAll('[data-cle]').forEach(function(e){if(e.dataset.cle!==cle)e.remove()});
  if(!E[cle])return;
  style();
  var t=document.createElement('template');t.innerHTML=E[cle];
  [].slice.call(t.content.children).forEach(function(n){
    var ap=n.dataset.apres;
    if([].some.call(document.querySelectorAll('[data-cle]'),function(e){return e.dataset.apres===ap}))return;
    var c=document.querySelector('main [data-framer-name="'+ap+'"]');if(!c)return;
    c=c.closest('section')||c;if(!pret(c))return;
    n.dataset.cle=cle;c.after(n);if(n.className==='cz')film(n);
  });
}
var attente=0;
function demander(){if(!attente)attente=setTimeout(function(){attente=0;poser()},120)}
marquer();style();
new MutationObserver(function(){marquer();demander()}).observe(document.documentElement,{childList:true,subtree:true});
addEventListener('load',function(){var n=0,i=setInterval(function(){poser();if(++n>20)clearInterval(i)},500)});
})();
