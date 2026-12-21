// Généré par tools/etudes.py : ne pas modifier _pv/etudes.js à la main.
(function(){
var E=__ETUDES__,CSS=__CSS__;
// Sections ajoutées aux pages projet, une fois que React a pris la main sur la page.
function pret(el){return Object.keys(el).some(function(k){return k.indexOf('__react')===0})}
function poser(){
  var m=location.pathname.match(/^\/(en\/)?portfolio\/([^\/]+)\/?$/),cle='',d=document.querySelector('main [data-framer-name="Challenge"]');
  // La langue suit le contenu affiché, plus sûr que l'adresse pendant la bascule FR/EN.
  if(m)cle=m[2]+'.'+(d?(/^\s*Défi/.test(d.textContent)?'fr':'en'):(m[1]?'en':'fr'));
  document.querySelectorAll('.pv-retour').forEach(function(e){if(e.dataset.cle!==cle)e.remove()});
  if(!E[cle])return;
  if(!document.getElementById('pv-css')){var s=document.createElement('style');s.id='pv-css';s.textContent=CSS;document.head.appendChild(s)}
  var t=document.createElement('template');t.innerHTML=E[cle];
  [].slice.call(t.content.children).forEach(function(n){
    var ap=n.dataset.apres;
    if([].some.call(document.querySelectorAll('.pv-retour'),function(e){return e.dataset.apres===ap}))return;
    var c=document.querySelector('main [data-framer-name="'+ap+'"]');if(!c)return;
    c=c.closest('section')||c;if(!pret(c))return;
    n.dataset.cle=cle;c.after(n);
  });
}
var attente=0;
function demander(){if(!attente)attente=setTimeout(function(){attente=0;poser()},120)}
new MutationObserver(demander).observe(document.documentElement,{childList:true,subtree:true});
addEventListener('load',function(){var n=0,i=setInterval(function(){poser();if(++n>20)clearInterval(i)},500)});
})();
