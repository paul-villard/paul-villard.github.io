// prototypes des pages projet : au repos on défile dessus normalement ; un clic les active ; arrivé au bout, la page reprend
(function(){var C=__PROJETS__,actif=null,dernier=0,en=function(){return /^\/en(\/|$)/.test(location.pathname)};
// rend le défilement à la page : même événement, mais hors du prototype (sinon Lenis l'ignore)
function page(e){e.preventDefault();e.stopImmediatePropagation();var n=new WheelEvent("wheel",{deltaX:e.deltaX,deltaY:e.deltaY,deltaMode:e.deltaMode,bubbles:true,cancelable:true});document.documentElement.dispatchEvent(n);if(!n.defaultPrevented)scrollBy(0,e.deltaY*(e.deltaMode===1?33:e.deltaMode===2?innerHeight:1))}
function defile(x,P,dy){for(;x&&P.contains(x);x=x.parentElement){if(/auto|scroll/.test(getComputedStyle(x).overflowY)&&x.scrollHeight>x.clientHeight+1&&(dy>0?x.scrollTop<x.scrollHeight-x.clientHeight-1:x.scrollTop>0))return true}return false}
addEventListener("wheel",function(e){if(e.ctrlKey||!e.target.closest)return;var h=e.target.closest(".pvt");if(!h)return;if(h!==actif)return page(e);if(Math.abs(e.deltaX)>Math.abs(e.deltaY))return;
var P=h.pvP;if(defile(P.contains(e.target)?e.target:P,P,e.deltaY)){dernier=e.timeStamp;return}
// l'élan du geste qui vient de finir le prototype ne fait pas sauter la page : il faut un nouveau geste
if(e.timeStamp-dernier<220){dernier=e.timeStamp;e.preventDefault();e.stopImmediatePropagation();return}page(e)},{passive:false,capture:true});
function ouvre(h){if(actif)ferme();actif=h;h.classList.add("pvt-on");h.pvP.inert=false;h.pvB.tabIndex=-1;h.pvQ.focus({preventScroll:true})}
function ferme(f){var h=actif;if(!h)return;actif=null;h.classList.remove("pvt-on");h.pvP.inert=true;h.pvB.tabIndex=0;if(f&&h.isConnected)h.pvB.focus({preventScroll:true})}
addEventListener("keydown",function(e){if(actif&&e.key==="Escape"){e.stopPropagation();ferme(true)}},true);
addEventListener("pointerdown",function(e){if(actif&&!actif.parentElement.contains(e.target))ferme()},true);
var vue=new IntersectionObserver(function(l){l.forEach(function(x){if(!x.isIntersecting&&x.target===actif)ferme()})});
function bouton(c,t,f){var b=document.createElement("button");b.type="button";b.className=c;b.innerHTML=t;["pointerdown","mousedown","touchstart"].forEach(function(n){b.addEventListener(n,function(e){e.stopPropagation()},{passive:true})});b.addEventListener("click",function(e){e.stopPropagation();f()});return b}
function pose(){if(actif&&!actif.isConnected)actif=null;var s=location.pathname.split("/"),c=C[s[s.indexOf("portfolio")+1]];if(!c)return;
document.querySelectorAll("#main [data-lenis-prevent]").forEach(function(P){var h=P.parentElement;if(h.pvP===P&&h.pvB.isConnected&&h.pvQ.isConnected)return;
if(!Object.keys(P).some(function(k){return/^__reactFiber/.test(k)}))return; // Framer n'a pas fini de prendre la main
var tel=getComputedStyle(P).position!=="absolute",E=en();h.pvP=P;P.inert=true;h.classList.add("pvt");h.classList.toggle("pvt-tel",tel);h.style.setProperty("--pc",c[0]);h.style.setProperty("--pt",c[1]);
h.pvB=bouton("pvt-b","<span>"+(c[2]==="mac"?(E?"Try the site":"Tester le site"):(E?"Try the app":"Tester l’application"))+'<svg viewBox="0 0 16 16" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 13 13 3M5 3h8v8"/></svg></span>',function(){ouvre(h)});
h.pvQ=bouton("pvt-q",'<svg viewBox="0 0 16 16" width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m2 2 12 12M14 2 2 14"/></svg>'+(E?"Exit":"Quitter"),function(){ferme(true)});
h.append(h.pvB,h.pvQ);vue.observe(h)})}
setInterval(pose,400);pose()})();
