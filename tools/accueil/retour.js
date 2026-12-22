(function(){
// Framer écrit ses liens relatifs pour /contact, GitHub sert /contact/ : on enlève la barre finale avant de résoudre
function accueil(u){try{var p=new URL(u,location.origin+location.pathname.replace(/(.)\/$/,"$1"))}catch(e){return}if(p.origin===location.origin&&/^\/(en\/?)?$/.test(p.pathname))return p.pathname==="/"?"/":"/en/"}
// 1. le routeur Framer ne doit pas intercepter un vrai chargement de l'accueil
if(window.navigation)navigation.addEventListener("navigate",function(e){if(e.navigationType!=="traverse"&&(window.pvPlein||accueil(e.destination.url)))e.stopImmediatePropagation()});
// 2. un clic vers l'accueil charge la page
addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a||a.target==="_blank"||e.button||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;if(a.classList.contains("pv-accueil")&&window.pvGarde>performance.now()){window.pvGarde=performance.now()+700;e.preventDefault();e.stopImmediatePropagation();return}var u=accueil(a.getAttribute("href"));if(u){e.preventDefault();e.stopImmediatePropagation();location.assign(u);return}
// clic avant que Framer ait pris la main : le lien relatif serait résolu avec un dossier en trop (404)
var h=a.getAttribute("href");if(/^\.\.?\//.test(h)&&!Object.keys(a).some(function(k){return/^__react/.test(k)})){e.preventDefault();location.assign(new URL(h,location.origin+location.pathname.replace(/(.)\/$/,"$1")).href)}},true);
// 3. idem si le routeur y va sans clic sur un lien
var o=history.pushState;history.pushState=function(s,t,u){var c=u!=null&&accueil(u);if(c){location.assign(c);return}return o.apply(this,arguments)};
})()