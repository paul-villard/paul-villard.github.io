(function(){var H=document.documentElement,T=document.getElementById("pv-tete"),q=function(s){return T.querySelector(s)},bu=q(".pv-burger"),re=q(".pv-accueil"),la=q(".pv-langue"),ouvert=false,X=__TEXTES__,P404=__404__;
// thème : même cookie et mêmes attributs que Framer
function lu(){var a=H.getAttribute("framestack-theme")||(document.cookie.match(/(?:^|; )framestack-theme=(\w+)/)||[])[1]||"dark";return a==="deviceTheme"?(matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light"):a}
function theme(){T.dataset.t=lu()}
q(".pv-theme").onclick=function(){var t=lu()==="light"?"dark":"light";document.cookie="framestack-theme="+t+"; path=/; max-age=31536000";H.setAttribute("framestack-theme",t);document.body.setAttribute("framestack-theme",t);theme()};
new MutationObserver(theme).observe(H,{attributes:true,attributeFilter:["framestack-theme"]});theme();
// lien retour et langue selon la page (Framer change de page sans recharger)
function page(){var p=location.pathname.replace(/(.)\/$/,"$1"),en=/^\/en(\/|$)/.test(p),b=en?"/en/":"/",pr=/\/portfolio\/./.test(p);re.href=pr?b+"portfolio":b;re.querySelector("b").textContent=X[en?1:0][pr?1:0];
var r=p.replace(/^\/en(?=\/|$)/,"")||"/";r=en?r.replace("cover-redesign","refonte-de-couvertures"):r.replace("refonte-de-couvertures","cover-redesign");la.href=P404?"/en/":en?r:"/en"+(r==="/"?"/":r);
T.querySelectorAll(".pv-menu a").forEach(function(a){if(a.pathname===p)a.setAttribute("aria-current","page");else a.removeAttribute("aria-current")})}
var o=history.pushState;history.pushState=function(){var r=o.apply(this,arguments);menu(false);page();return r};addEventListener("popstate",function(){menu(false);page()});
function menu(v){if(v===ouvert)return;ouvert=v;var w=innerWidth-H.clientWidth+"px";if(v)H.style.setProperty("--barre",w);H.style.setProperty("--barre-o",v?w:"0px");H.style.paddingRight=v?w:"";H.classList.toggle("pv-ouvert",v);bu.setAttribute("aria-expanded",v);bu.setAttribute("aria-label",v?bu.dataset.fermer:bu.dataset.ouvrir);document.getElementById("main").inert=v}
bu.onclick=function(){menu(!ouvert)};
q(".pv-menu").onclick=function(e){if(e.target===this)menu(false)};
// un lien de l'en-tête recharge toujours la page
T.addEventListener("click",function(e){if(e.target.closest("a")&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey)window.pvPlein=true});
["wheel","touchmove"].forEach(function(n){T.addEventListener(n,function(e){if(ouvert)e.stopPropagation()},{passive:true})});
addEventListener("keydown",function(e){if(e.key==="Escape"&&ouvert){menu(false);bu.focus()}});
addEventListener("pageshow",function(e){window.pvPlein=false;theme();if(e.persisted)menu(false)});page()})();
