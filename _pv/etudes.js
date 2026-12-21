// Généré par tools/etudes.py : ne pas modifier _pv/etudes.js à la main.
(function(){
var E={"colorz.en": "<section class=\"pv-retour\" data-apres=\"Challenge\">\n  <h2>Teacher’s feedback</h2>\n  <div class=\"pv-corps\">\n    <p class=\"pv-note\"><strong>18.5</strong><span>/20</span></p>\n    <blockquote>\n      <p class=\"pv-fort\">“Very good work, with a very serious approach. The result is more than satisfying, both your project file and the final interface.</p>\n      <p>You worked steadily from one session to the next, and naturally the result is there! Well done to all three of you!”</p>\n      <footer>Translated from French</footer>\n    </blockquote>\n  </div>\n</section>\n", "colorz.fr": "<section class=\"pv-retour\" data-apres=\"Challenge\">\n  <h2>Retour de l’enseignant</h2>\n  <div class=\"pv-corps\">\n    <p class=\"pv-note\"><strong>18,5</strong><span>/20</span></p>\n    <blockquote>\n      <p class=\"pv-fort\">« Très bon travail, beaucoup de sérieux dans la démarche. Une réalisation plus que satisfaisante aussi bien votre dossier que l’interface finale.</p>\n      <p>Vous avez travaillé régulièrement de séance en séance et naturellement le résultat est là ! Bravo à vous trois ! »</p>\n    </blockquote>\n  </div>\n</section>\n"},CSS=".pv-retour{box-sizing:border-box;width:100%;padding:96px 80px 0;color:var(--token-5fde730a-8086-4528-a317-d71b3bf4efde,#fff);font:500 16px/1.4 \"Open Sauce Sans\",\"Open Sauce Sans Placeholder\",sans-serif;letter-spacing:-.02em}\n.pv-retour *{box-sizing:border-box;margin:0;padding:0}\n.pv-retour h2{font-size:16px;font-weight:500;border-top:1px solid var(--token-3633f5d4-b3f9-4387-bf26-367a735dd616,#ffffff3d);padding-top:24px}\n.pv-corps{display:flex;justify-content:space-between;align-items:flex-start;gap:48px;margin-top:40px}\n.pv-note{display:flex;align-items:baseline;line-height:.85;letter-spacing:-.05em;white-space:nowrap}\n.pv-note strong{font-size:200px;font-weight:500}\n.pv-note span{font-size:64px;opacity:.6}\n.pv-retour blockquote{flex:0 0 48%;display:flex;flex-direction:column;gap:24px}\n.pv-fort{font-size:28px;line-height:1.3}\n.pv-retour footer{opacity:.7}\n@media(max-width:1200px){.pv-note strong{font-size:140px}.pv-note span{font-size:48px}.pv-fort{font-size:22px}}\n@media(max-width:1024px){.pv-retour{padding-left:24px;padding-right:24px}}\n@media(max-width:699px){.pv-retour{padding:64px 16px 0}.pv-corps{flex-direction:column;gap:32px;margin-top:32px}.pv-retour blockquote{flex:none}.pv-note strong{font-size:120px}.pv-note span{font-size:40px}.pv-fort{font-size:20px}}\n";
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
