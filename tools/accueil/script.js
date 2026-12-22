(function(){var ouvert=false,C=__COULEURS__,H=document.documentElement,D=[].slice.call(document.querySelectorAll(".d")),B=[].slice.call(document.querySelectorAll(".pts button")),P=document.querySelector(".projets"),i=0,survol=false,stop=matchMedia("(prefers-reduced-motion:reduce)").matches,fin;
function va(n){i=n;H.style.setProperty("--c",C[n][0]);H.style.setProperty("--t",C[n][1]);D.forEach(function(e,j){e.classList.toggle("on",j===n)});B.forEach(function(e,j){e.setAttribute("aria-pressed",j===n)})}
function relance(){clearInterval(fin);fin=setInterval(function(){if(!stop&&!survol&&!ouvert&&!document.hidden)va((i+1)%D.length)},5000)}
B.forEach(function(e,n){e.onclick=function(){stop=true;va(n)}}); // choisir un projet arrête le défilement
P.addEventListener("pointerenter",function(e){if(e.pointerType==="mouse")survol=true});P.addEventListener("pointerleave",function(){survol=false});
// même cookie que le bouton de thème des autres pages
function theme(){var m=document.cookie.match(/(?:^|; )framestack-theme=(light|dark|deviceTheme)/),t=m?m[1]:"dark";if(t==="deviceTheme")t=matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light";H.setAttribute("framestack-theme",t)}
document.getElementById("theme").onclick=function(){var t=H.getAttribute("framestack-theme")==="light"?"dark":"light";document.cookie="framestack-theme="+t+"; path=/; max-age=31536000";theme()};
// menu : deux barres <-> croix
var bu=document.getElementById("burger"),reste=[document.querySelector("main"),document.querySelector("footer")];
function menu(o){ouvert=o;if(!o)relance();H.classList.toggle("ouvert",o);bu.setAttribute("aria-expanded",o);bu.setAttribute("aria-label",o?bu.dataset.fermer:bu.dataset.ouvrir);reste.forEach(function(e){e.inert=o})}
bu.onclick=function(){menu(!ouvert)};
document.getElementById("menu").onclick=function(e){var a=e.target.closest("a");if(a&&a.hasAttribute("aria-current")&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey){e.preventDefault();a=null;scrollTo(0,0)}if(!a)menu(false)};
// menu ouvert : la page ne défile pas, mais sa barre de défilement reste en place (la cacher décalait les cartes)
["wheel","touchmove"].forEach(function(n){addEventListener(n,function(e){if(ouvert&&!e.ctrlKey){e.preventDefault();e.stopImmediatePropagation()}},{passive:false,capture:true})});
addEventListener("keydown",function(e){if(!ouvert)return;if(e.key==="Escape"){menu(false);bu.focus()}else if(/^(Page|Arrow|Home$|End$)/.test(e.key)||e.key===" "&&!e.target.closest("a,button"))e.preventDefault()});
addEventListener("pageshow",function(e){theme();if(e.persisted)menu(false)});va(0);relance()})();
