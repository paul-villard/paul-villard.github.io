(function(){var H=document.documentElement,T=document.getElementById("pv-tete"),q=function(s){return T.querySelector(s)},bu=q(".pv-burger"),re=q(".pv-accueil"),la=q(".pv-langue"),ouvert=false,X=__TEXTES__,P404=__404__;
// thème : même cookie et mêmes attributs que Framer
function lu(){var a=H.getAttribute("framestack-theme")||(document.cookie.match(/(?:^|; )framestack-theme=(\w+)/)||[])[1]||"dark";return a==="deviceTheme"?(matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light"):a}
function theme(){T.dataset.t=lu()}
q(".pv-theme").onclick=function(){var t=lu()==="light"?"dark":"light";document.cookie="framestack-theme="+t+"; path=/; max-age=31536000";H.setAttribute("framestack-theme",t);document.body.setAttribute("framestack-theme",t);theme()};
new MutationObserver(theme).observe(H,{attributes:true,attributeFilter:["framestack-theme"]});theme();
// lien retour et langue selon la page (Framer change de page sans recharger)
function chemin(){return location.pathname.replace(/(.)\/$/,"$1")}
// la page de tous les projets est-elle vraiment affichée ? (un projet n'a pas de liens vers 4 projets)
function liste(){var s={};document.querySelectorAll('#main a[href*="portfolio/"]').forEach(function(a){s[a.getAttribute("href").replace(/\/$/,"").split("/").pop()]=1});return Object.keys(s).length>3}
// l'adresse change avant le contenu : « Retour » apparaît dès le clic sur un projet, et reste tant que le projet est encore à l'écran
var attente;function page(){var p=chemin(),en=/^\/en(\/|$)/.test(p),b=en?"/en/":"/",pr=/\/portfolio\/./.test(p);clearTimeout(attente);
if(!pr&&re.classList.contains("pv-r")&&/\/portfolio$/.test(p)&&!liste()){page.t=page.t||performance.now();if(performance.now()-page.t<5000){attente=setTimeout(page,50);return}}page.t=0;
// juste après un « Retour », un second clic au même endroit ne doit pas partir à l'accueil (lu par retour.js)
if(!pr&&re.classList.contains("pv-r"))window.pvGarde=performance.now()+700;
re.href=pr?b+"portfolio/":b;re.classList.toggle("pv-r",pr);re.querySelector("b").textContent=pr?X[en?1:0]:"Paul Villard";if(pr)re.removeAttribute("aria-label");else re.setAttribute("aria-label","Paul Villard, "+(en?"Home":"Accueil"));
var r=p.replace(/^\/en(?=\/|$)/,"")||"/";r=en?r.replace("cover-redesign","refonte-de-couvertures"):r.replace("refonte-de-couvertures","cover-redesign");la.href=P404?"/en/":en?r:"/en"+(r==="/"?"/":r);
T.querySelectorAll(".pv-menu a").forEach(function(a){if(a.pathname.replace(/\/$/,"")===p)a.setAttribute("aria-current","page");else a.removeAttribute("aria-current")})}
var vu=chemin();function change(){if(chemin()!==vu){vu=chemin();menu(false)}page()}
var o=history.pushState;history.pushState=function(){try{return o.apply(this,arguments)}finally{change()}};addEventListener("popstate",change);if(window.navigation)navigation.addEventListener("currententrychange",change);
function menu(v){if(v===ouvert)return;ouvert=v;H.classList.toggle("pv-ouvert",v);bu.setAttribute("aria-expanded",v);bu.setAttribute("aria-label",v?bu.dataset.fermer:bu.dataset.ouvrir);document.getElementById("main").inert=v}
bu.onclick=function(){menu(!ouvert)};
q(".pv-menu").onclick=function(e){if(!e.target.closest("a"))menu(false)};
// « Retour » d'un projet : le routeur Framer affiche la page des projets sans recharger (sinon écran vide pendant 1 s). Routeur introuvable ou muet : chargement normal
function routeur(){try{var m=document.getElementById("main"),k=Object.keys(m).filter(function(x){return/^__reactContainer/.test(x)})[0],p=[m[k]],n=0;while(p.length&&n++<4000){var x=p.pop();if(!x)continue;var v=x.memoizedProps&&x.memoizedProps.value;if(v&&typeof v.navigate==="function"&&v.routes)return v;p.push(x.sibling,x.child)}}catch(e){}}
re.addEventListener("click",function(e){if(!re.classList.contains("pv-r")||e.button||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();e.stopPropagation();menu(false);if(!/\/portfolio\/./.test(chemin()))return; // retour déjà en cours
var u=re.href,p=chemin(),but=new URL(u).pathname.replace(/\/$/,""),r=routeur(),id=r&&Object.keys(r.routes).filter(function(i){return r.routes[i].path==="/portfolio"})[0];
function plein(){window.pvPlein=true;location.assign(u)}
if(!id)return plein();try{r.navigate(id,"")}catch(e){return plein()}
// on surveille jusqu'à ce que les projets soient affichés ; si la personne va ailleurs entre-temps, on la laisse faire
var d=performance.now(),parti=false,s=setInterval(function(){var q=chemin(),t=performance.now()-d;if(q===but)parti=true;if((q===but&&liste())||(q!==but&&(parti||q!==p)))clearInterval(s);else if(t>(parti?4000:1500)){clearInterval(s);plein()}},100)});
// un lien de l'en-tête recharge toujours la page
T.addEventListener("click",function(e){if(e.target.closest("a")&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey)window.pvPlein=true});
// menu ouvert : la page ne défile pas, mais sa barre de défilement reste en place (la cacher décalait les cartes)
["wheel","touchmove"].forEach(function(n){addEventListener(n,function(e){if(ouvert&&!e.ctrlKey){e.preventDefault();e.stopImmediatePropagation()}},{passive:false,capture:true})});
addEventListener("keydown",function(e){if(!ouvert)return;if(e.key==="Escape"){menu(false);bu.focus()}else if(/^(Page|Arrow|Home$|End$)/.test(e.key)||e.key===" "&&!e.target.closest("a,button"))e.preventDefault()});
addEventListener("pageshow",function(e){window.pvPlein=false;theme();if(e.persisted)menu(false)});page()})();
