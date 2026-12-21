(function(){var C=__COULEURS__,H=document.documentElement,D=[].slice.call(document.querySelectorAll(".d")),B=[].slice.call(document.querySelectorAll(".pts button")),P=document.querySelector(".projets"),i=0,survol=false,stop=matchMedia("(prefers-reduced-motion:reduce)").matches,fin;
function va(n){i=n;H.style.setProperty("--c",C[n][0]);H.style.setProperty("--t",C[n][1]);D.forEach(function(e,j){e.classList.toggle("on",j===n)});B.forEach(function(e,j){e.setAttribute("aria-pressed",j===n)})}
function relance(){clearInterval(fin);fin=setInterval(function(){if(!stop&&!survol&&!document.hidden)va((i+1)%D.length)},5000)}
B.forEach(function(e,n){e.onclick=function(){stop=true;va(n)}}); // choisir un projet arrête le défilement
P.addEventListener("pointerenter",function(e){if(e.pointerType==="mouse")survol=true});P.addEventListener("pointerleave",function(){survol=false});
// même cookie que le bouton de thème des autres pages
function theme(){var m=document.cookie.match(/(?:^|; )framestack-theme=(light|dark|deviceTheme)/),t=m?m[1]:"dark";if(t==="deviceTheme")t=matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light";H.setAttribute("framestack-theme",t)}
document.getElementById("theme").onclick=function(){var t=H.getAttribute("framestack-theme")==="light"?"dark":"light";document.cookie="framestack-theme="+t+"; path=/; max-age=31536000";theme()};
addEventListener("pageshow",theme);va(0);relance()})();
