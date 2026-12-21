(function(){var C=__COULEURS__,H=document.documentElement,D=[].slice.call(document.querySelectorAll(".d")),B=[].slice.call(document.querySelectorAll(".pts button")),P=document.querySelector(".projets"),p=document.getElementById("pause"),i=0,survol=false,stop=matchMedia("(prefers-reduced-motion:reduce)").matches,fin;
function va(n){i=n;H.style.setProperty("--c",C[n][0]);H.style.setProperty("--t",C[n][1]);D.forEach(function(e,j){e.classList.toggle("on",j===n)});B.forEach(function(e,j){e.setAttribute("aria-pressed",j===n)})}
function relance(){clearInterval(fin);fin=setInterval(function(){if(!stop&&!survol&&!document.hidden)va((i+1)%D.length)},5000)}
function etat(){p.setAttribute("aria-pressed",stop);p.setAttribute("aria-label",stop?p.dataset.lecture:p.dataset.pause)}
B.forEach(function(e,n){e.onclick=function(){va(n);relance()}});p.onclick=function(){stop=!stop;etat();relance()};
P.addEventListener("pointerenter",function(e){if(e.pointerType==="mouse")survol=true});P.addEventListener("pointerleave",function(){survol=false});
var h=document.getElementById("heure");function heure(){h.textContent="Nantes, "+new Date().toLocaleTimeString("fr-FR",{timeZone:"Europe/Paris",hour:"2-digit",minute:"2-digit"})}heure();setInterval(heure,1e4);
// même cookie que le bouton de thème des autres pages
function theme(){var m=document.cookie.match(/(?:^|; )framestack-theme=(light|dark|deviceTheme)/),t=m?m[1]:"dark";if(t==="deviceTheme")t=matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light";H.setAttribute("framestack-theme",t)}
document.getElementById("theme").onclick=function(){var t=H.getAttribute("framestack-theme")==="light"?"dark":"light";document.cookie="framestack-theme="+t+"; path=/; max-age=31536000";theme()};
addEventListener("pageshow",theme);va(0);etat();relance()})();
