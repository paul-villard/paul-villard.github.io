(function(){var ouvert=false,C=__COULEURS__,H=document.documentElement,D=[].slice.call(document.querySelectorAll(".d")),B=[].slice.call(document.querySelectorAll(".pts button")),P=document.querySelector(".projets"),i=0,survol=false,stop=matchMedia("(prefers-reduced-motion:reduce)").matches,fin;
function va(n){i=n;H.style.setProperty("--c",C[n][0]);H.style.setProperty("--t",C[n][1]);D.forEach(function(e,j){e.classList.toggle("on",j===n)});B.forEach(function(e,j){e.setAttribute("aria-pressed",j===n)})}
function relance(){clearInterval(fin);fin=setInterval(function(){if(!stop&&!survol&&!ouvert&&!document.hidden&&!H.classList.contains("intro-on"))va((i+1)%D.length)},5000)}
B.forEach(function(e,n){e.onclick=function(){stop=true;va(n)}}); // choisir un projet arrête le défilement
P.addEventListener("pointerenter",function(e){if(e.pointerType==="mouse")survol=true});P.addEventListener("pointerleave",function(){survol=false});
// même cookie que le bouton de thème des autres pages
function theme(){var m=document.cookie.match(/(?:^|; )framestack-theme=(light|dark|deviceTheme)/),t=m?m[1]:"dark";if(t==="deviceTheme")t=matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light";H.setAttribute("framestack-theme",t)}
document.getElementById("theme").onclick=function(){var t=H.getAttribute("framestack-theme")==="light"?"dark":"light";document.cookie="framestack-theme="+t+"; path=/; max-age=31536000";theme()};
// voile sous la barre fixe dès que la page défile
function voile(){H.classList.toggle("defile",scrollY>4)}addEventListener("scroll",voile,{passive:true});voile();
// menu : deux barres <-> croix
var bu=document.getElementById("burger"),reste=[document.querySelector("main"),document.querySelector("footer")];
function menu(o){ouvert=o;if(!o)relance();H.classList.toggle("ouvert",o);bu.setAttribute("aria-expanded",o);bu.setAttribute("aria-label",o?bu.dataset.fermer:bu.dataset.ouvrir);reste.forEach(function(e){e.inert=o})}
bu.onclick=function(){menu(!ouvert)};
document.getElementById("menu").onclick=function(e){if(!e.target.closest("a"))menu(false)};
// déjà sur l'accueil : la maison, le nom et « Accueil » remontent en haut sans recharger
document.querySelectorAll('a[aria-current="page"]').forEach(function(a){a.addEventListener("click",function(e){if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();if(ouvert)menu(false);scrollTo({top:0,behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth"})})});
// menu ouvert : la page ne défile pas, mais sa barre de défilement reste en place (la cacher décalait les cartes)
["wheel","touchmove"].forEach(function(n){addEventListener(n,function(e){if(ouvert&&!e.ctrlKey){e.preventDefault();e.stopImmediatePropagation()}},{passive:false,capture:true})});
addEventListener("keydown",function(e){if(!ouvert)return;if(e.key==="Escape"){menu(false);bu.focus()}else if(/^(Page|Arrow|Home$|End$)/.test(e.key)||e.key===" "&&!e.target.closest("a,button"))e.preventDefault()});
addEventListener("pageshow",function(e){theme();if(e.persisted)menu(false)});addEventListener("pv-intro-finie",relance);va(0);relance()})();
