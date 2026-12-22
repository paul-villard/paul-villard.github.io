(function(){var of=window.fetch,envois=[];window.fetch=function(u,o){try{var s=typeof u==="string"?u:(u&&u.url)||"";
if(s.indexOf("api.framer.com/forms/")>-1&&o&&o.body instanceof FormData){var src=o.body,fd=new FormData(),motifs=[],spam=false;
var labels={Name:"Nom",Entreprise:"Entreprise ou école",Details:"Message"};
src.forEach(function(v,k){if(k.indexOf("__framer")===0){if(k==="__framer_2"&&String(v)!=="0")spam=true;return;}
if(v==="on"){motifs.push(k);return;}if(k==="Email"){fd.append("email",v);return;}if(labels[k]){fd.append(labels[k],v);return;}fd.append(k,v);});
if(motifs.length)fd.append("Vous me contactez pour",motifs.join(", "));
if(spam)return Promise.resolve(new Response("{}",{status:200}));
var t=Date.now();envois=envois.filter(function(d){return t-d<6e5});
if(performance.now()<3000||envois.length>=3)return Promise.resolve(new Response("{}",{status:429}));
envois.push(t);
fd.append("access_key","07cf7db7-803c-486d-b35b-9334dbd2d50b");fd.append("subject","Nouveau message depuis ton portfolio");fd.append("from_name","Portfolio Paul Villard");
return of("https://api.web3forms.com/submit",{method:"POST",body:fd,headers:{"Accept":"application/json"}});}}catch(e){}
return of.apply(this,arguments);};})();
