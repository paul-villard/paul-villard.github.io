(function(){
// Framer écrit ses liens relatifs pour /contact, GitHub sert /contact/ : on enlève la barre finale avant de résoudre
function accueil(u){try{var p=new URL(u,location.origin+location.pathname.replace(/(.)\/$/,"$1"))}catch(e){return}if(p.origin===location.origin&&/^\/(en\/?)?$/.test(p.pathname))return p.pathname==="/"?"/":"/en/"}
// 1. le routeur Framer ne doit pas intercepter un vrai chargement de l'accueil
if(window.navigation)navigation.addEventListener("navigate",function(e){if(e.navigationType!=="traverse"&&(window.pvPlein||accueil(e.destination.url)))e.stopImmediatePropagation()});
// 2. un clic vers l'accueil charge la page
addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a||a.target==="_blank"||e.button||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;var u=accueil(a.getAttribute("href"));if(u){e.preventDefault();e.stopImmediatePropagation();location.assign(u)}},true);
// 3. idem si le routeur y va sans clic sur un lien
var o=history.pushState;history.pushState=function(s,t,u){var c=u!=null&&accueil(u);if(c){location.assign(c);return}return o.apply(this,arguments)};
})()