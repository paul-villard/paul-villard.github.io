// intro de l'accueil : le crayon de l'oreille écrit « Paul. », puis trace les cartes au défilement
(function(){
if(!document.documentElement.classList.contains("intro-on")){document.querySelector(".intro").remove();return}
var S=document.querySelector(".scene"),E=document.querySelector(".ecran"),I=document.querySelector(".intro"),M=document.querySelector("main"),calme=matchMedia("(prefers-reduced-motion:reduce)").matches,course=0,p=-1,cible=0,tour=0;
function b(x,a,z){return Math.min(1,Math.max(0,(x-a)/(z-a)))}function doux(x){return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}function mel(a,z,x){return a+(z-a)*x}
function pos(e){return{x:e.offsetLeft,y:e.offsetTop,w:e.offsetWidth,h:e.offsetHeight}}
var fini=false;history.scrollRestoration="manual";scrollTo(0,0);
// arrivé sur la grille : l'intro disparaît et la page commence à la grille. On retire sa hauteur et on recale le défilement dans la même image, rien ne bouge à l'écran
function termine(){fini=true;var y=Math.max(0,scrollY-course);removeEventListener("resize",change);I.remove();S.style.height="";history.scrollRestoration="auto";try{sessionStorage.setItem("pv-intro","1")}catch(e){}document.documentElement.classList.remove("haut","intro-on");M.querySelectorAll(".k").forEach(function(e){e.style.translate=""});M.inert=false;scrollTo({top:y,behavior:"instant"});dispatchEvent(new Event("pv-intro-finie"))}
var large=0;
// au doigt, la barre d’adresse change la hauteur en défilant : on ne remesure que si la largeur change
function change(){if(innerWidth===large&&matchMedia("(pointer:coarse)").matches)return;mesure()}
function mesure(){if(fini)return;large=innerWidth;course=innerHeight*1.6;S.style.height=E.offsetHeight+course+"px";prepare();p=-1;avance()}
function avance(){tour=0;if(fini)return;cible=b(scrollY,0,course);var s=p<0||calme?cible:p+(cible-p)*.22;if(Math.abs(cible-s)<.0008)s=cible;if(s!==p){p=s;dessine(p);M.inert=p<.6;I.style.display=p>=1?"none":"";I.inert=p>.4;document.documentElement.classList.toggle("intro-on",p<1);if(p>=1)return termine()}if(p!==cible)tour=requestAnimationFrame(avance)}
addEventListener("scroll",function(){if(!tour)tour=requestAnimationFrame(avance)},{passive:true});addEventListener("resize",change);
document.querySelector(".aller").onclick=function(e){e.preventDefault();scrollTo({top:course+1,behavior:calme?"auto":"smooth"})};

var h2=I.querySelector("h2");
var cur,V={plein:true,bloc:.36,e:function(q){return doux(b(q,0,.36))}},K=document.querySelector(".apropos"),Ki=K.querySelector(".o"),T=I.querySelector(".txt"),im=[].slice.call(I.querySelectorAll("img")),A,F,G,R,autres=[".projets",".contact",".logiciels",".cv"].map(function(a){return document.querySelector(a)});
function clin(a){if(!calme)setTimeout(function(){if(fini||p>.02)return;I.classList.add("clin");setTimeout(function(){I.classList.remove("clin")},350)},a)}
function prepare(){R=autres.map(pos);var k=pos(K),i=pos(Ki),W=E.offsetWidth,H=innerHeight,m=W<=760,r=204/205;F=k;G={x:k.x+i.x,y:k.y+i.y,h:i.h};A={W:W,H:H,r:r,m:m};V.place&&V.place();
// téléphone : au-dessus du texte. Sinon : à droite, aussi grand que la place libre à côté du texte, posé en bas à la hauteur du bouton
var tel=W<=560;if(tel){A.h=Math.max(110,Math.min(T.offsetTop-62,W*.9/r));A.x=(W-A.h*r)/2;A.y=66}
else{var g=T.getBoundingClientRect().left-T.offsetLeft,d=0,z=document.createRange();[".moi",".mot",".bas"].forEach(function(s){z.selectNodeContents(I.querySelector(s));d=Math.max(d,z.getBoundingClientRect().right-g)});
A.h=Math.min(H*.86,W*.46/r,(W*.97-d-12)/r);A.x=W*.97-A.h*r;A.y=Math.max((H-A.h)/2+H*.05,T.offsetTop+T.offsetHeight-A.h)}
im.forEach(function(e){e.style.height=A.h+"px"})}
function dessine(q){var e=V.e?V.e(q):doux(b(q,.08,.92));
if(!V.plein)I.style.clipPath="inset("+mel(0,F.y,e)+"px "+mel(0,A.W-F.x-F.w,e)+"px "+mel(0,A.H-F.y-F.h,e)+"px "+mel(0,F.x,e)+"px round "+mel(0,26,e)+"px)";
var s=mel(1,G.h/A.h,e);im.forEach(function(n){n.style.transform="translate("+mel(A.x,G.x,e)+"px,"+mel(A.y,G.y,e)+"px) scale("+s+")"});
T.style.transform="translateX("+-doux(b(q,0,V.bloc))*(T.offsetLeft+T.offsetWidth+80)+"px)";
cur={x:mel(A.x,G.x,e),y:mel(A.y,G.y,e),h:mel(A.h,G.h,e)};V.scroll&&V.scroll(q,e);
var g=A.m?16:24,haut=mel(0,F.y,e),bas=mel(A.H,F.y+F.h,e),droite=mel(A.W,F.x+F.w,e);
if(!V.plein)autres.forEach(function(a,j){a.style.translate=j?"0 "+(bas-F.y-F.h)+"px":A.m?"0 "+(haut-F.y)+"px":(droite+g-R[0].x)+"px 0"});
if(q>.3)I.classList.toggle("clin",q>.93&&q<1);document.documentElement.classList.toggle("haut",V.plein?q<.9:haut<30)}

var cg=I.querySelector(".crayon>g"),mot=I.querySelector(".mot"),ch=function(s){return[].slice.call(I.querySelectorAll(s))},ecrit=false,seq=[];
function trace(x,f){var n=x._n||(x._n=x.getTotalLength());x.style.strokeDasharray=n+1+" "+(n+99);x.style.strokeDashoffset=(n+1)*(1-f);x.style.opacity=f>0?"":0}
// position du crayon : o = 50 pour la mine, -28 pour la gomme
function oreille(){var z=cur||{x:A.x,y:A.y,h:A.h},k=z.h/205,a=-6*Math.PI/180,g=40*Math.PI/180,x=166.97+Math.sin(g)*55-104,y=109.77-Math.cos(g)*55-115;return{x:z.x+(104+x*Math.cos(a)-y*Math.sin(a)-15)*k,y:z.y+(115+x*Math.sin(a)+y*Math.cos(a)+5)*k,a:34,s:1.1*k,o:50}}
function lieu(e,x,y){var m=e.getScreenCTM(),o=I.getBoundingClientRect();return{x:m.a*x+m.e-o.left,y:m.d*y+m.f-o.top}}
function mine(x,f){var q=x.getPointAtLength(f*(x._n||x.getTotalLength())),z=lieu(x,q.x,q.y);z.a=218;z.s=A.h/205*.6;z.o=50;return z}
function gomme(x,y){var z=lieu(mot,x,y);z.a=38;z.s=A.h/205*.6;z.o=-28;return z}
function met(z){cg.setAttribute("transform","translate("+z.x+" "+z.y+") rotate("+z.a+") scale("+z.s+") translate(0 "+z.o+")")}
function vole(u,v,d,h){seq.push([d,function(t){t=doux(t);var a=u(),c=v(),z={};for(var k in a)z[k]=mel(a[k],c[k],t);z.y-=Math.sin(t*Math.PI)*(h||0);met(z)}])}
function ecris(xs,v){xs.forEach(function(x,i){if(i)vole(function(){return mine(xs[i-1],1)},function(){return mine(x,0)},150);seq.push([Math.max(70,(x._n||(x._n=x.getTotalLength()))*v),function(t){trace(x,t);met(mine(x,t))}])})}
function fait(ms){var i=0;I.classList.add("ecrit");for(;i<seq.length;i++){if(ms<seq[i][0]){seq[i][1](ms/seq[i][0]);return true}seq[i][1](1);ms-=seq[i][0]}return false}
function fin(){if(ecrit)return;fait(1e9);ecrit=true;I.classList.remove("ecrit")}
function joue(){if(calme)return document.fonts.ready.then(fin);document.fonts.ready.then(function(){setTimeout(function(){var d=performance.now();(function f(){if(ecrit||fini)return;if(p>.01)return fin();if(fait(performance.now()-d))requestAnimationFrame(f);else{fin();clin(250)}})()},650)})}

var a=ch(".mot .a"),pl=I.querySelector(".plan"),ca=[];a.forEach(function(x){trace(x,0)});
vole(oreille,function(){return mine(a[0],0)},500,60);ecris(a,2.6);vole(function(){return mine(a[a.length-1],1)},oreille,500,60);joue();
V.place=function(){pl.textContent="";ca=[K].concat(autres).map(pos).sort(function(u,v){return u.y-v.y||u.x-v.x}).filter(function(z){return z.y<A.H-20}).map(function(z){var x=document.createElementNS("http://www.w3.org/2000/svg","path"),r=24,w=z.w-4,h=z.h-4;x.setAttribute("d","M"+(z.x+2+r)+" "+(z.y+2)+"h"+(w-2*r)+"a"+r+" "+r+" 0 0 1 "+r+" "+r+"v"+(h-2*r)+"a"+r+" "+r+" 0 0 1 -"+r+" "+r+"h-"+(w-2*r)+"a"+r+" "+r+" 0 0 1 -"+r+" -"+r+"v-"+(h-2*r)+"a"+r+" "+r+" 0 0 1 "+r+" -"+r+"z");pl.append(x);trace(x,0);return x})};
function entre(u,v,t){t=doux(t);var z={};for(var k in u)z[k]=mel(u[k],v[k],t);return z}
V.scroll=function(q){if(q>.004)fin();if(!ecrit)return;
var d=.36,f=.84,n=ca.length,u=b(q,d,f)*n;ca.forEach(function(x,i){trace(x,b(u,i+(i?.14:0),i+1))});I.classList.toggle("ecrit",q>.12);
if(q<d)met(entre(oreille(),mine(ca[0],0),b(q,.12,d)));else{var i=Math.min(n-1,Math.floor(u)),t=u-i;met(i&&t<.14?entre(mine(ca[i-1],1),mine(ca[i],0),t/.14):mine(ca[i],b(t,i?.14:0,1)))}
I.style.opacity=1-b(q,.87,.98)};
document.fonts.ready.then(mesure);addEventListener("load",mesure);mesure()})()
