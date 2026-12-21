// Généré par tools/projets.py : ne pas modifier _pv/projets.js à la main.
(function(){
var T=__TEXTES__,E=__ETUDES__,CSS=__CSS__;
// 1. Textes du CMS corrigés à la lecture (les fichiers .framercms restent intacts).
// Un texte commun à plusieurs projets n'est changé que s'il suit de près la présentation du bon projet.
var vu={},n=0;
window.pvTexte=function(s){
  n++;if(!Object.prototype.hasOwnProperty.call(T,s))return s;
  var a=T[s][1];if(!a){vu[s]=n;return T[s][0]}
  return vu[a]&&n-vu[a]<8?T[s][0]:s;
};
// 2. Sections ajoutées aux pages projet, une fois que React a pris la main sur la page.
function pret(el){return Object.keys(el).some(function(k){return k.indexOf('__react')===0})}
function poser(){
  var m=location.pathname.match(/^\/(en\/)?portfolio\/([^\/]+)\/?$/),cle='',d=document.querySelector('main [data-framer-name="Challenge"]');
  // La langue suit le contenu affiché, plus sûr que l'adresse pendant la bascule FR/EN.
  if(m)cle=m[2]+'.'+(d?(/^\s*Défi/.test(d.textContent)?'fr':'en'):(m[1]?'en':'fr'));
  document.querySelectorAll('.pv-etude').forEach(function(e){if(e.dataset.cle!==cle)e.remove()});
  if(!E[cle])return;
  if(!document.getElementById('pv-css')){var s=document.createElement('style');s.id='pv-css';s.textContent=CSS;document.head.appendChild(s)}
  var t=document.createElement('template');t.innerHTML=E[cle];
  [].slice.call(t.content.children).forEach(function(n){
    var ap=n.dataset.apres;
    if([].some.call(document.querySelectorAll('.pv-etude'),function(e){return e.dataset.apres===ap}))return;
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
