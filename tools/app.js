(function(){
'use strict';
var NS='ist26.';
function get(k,d){try{var v=localStorage.getItem(NS+k);return v===null?d:JSON.parse(v);}catch(e){return d;}}
function set(k,v){try{localStorage.setItem(NS+k,JSON.stringify(v));}catch(e){}}
var root=document.documentElement;

/* theme */
var themes=['auto','light','dark'],labels={auto:'Auto',light:'Chiaro',dark:'Scuro'};
function applyTheme(t){root.setAttribute('data-theme',t);document.getElementById('themeLbl').textContent=labels[t];}
applyTheme(get('theme','auto'));
document.getElementById('themeBtn').addEventListener('click',function(){
  var t=themes[(themes.indexOf(root.getAttribute('data-theme'))+1)%3];applyTheme(t);set('theme',t);});

/* checklist */
var data=JSON.parse(document.getElementById('checklist-data').textContent);
var byId={};data.forEach(function(d){byId[d.id]=d;});
var ticks=get('ticks',{});
function isDone(id){return Object.prototype.hasOwnProperty.call(ticks,id)?!!ticks[id]:!!(byId[id]&&byId[id].fatto);}
var items=[].slice.call(document.querySelectorAll('.task'));
var filter=get('filter','tutte');
function render(){
  var done=0,shown=0,local=false;
  items.forEach(function(li){
    var id=li.getAttribute('data-id'),d=isDone(id);
    if(d)done++;
    li.classList.toggle('done',d);
    li.querySelector('.check').setAttribute('aria-pressed',d?'true':'false');
    var ov=Object.prototype.hasOwnProperty.call(ticks,id)&&!!ticks[id]!==!!byId[id].fatto;
    li.querySelector('.b-local').hidden=!ov; if(ov)local=true;
    var vis=filter==='tutte'||(filter==='fatte'?d:!d);
    li.hidden=!vis; if(vis)shown++;
  });
  document.getElementById('emptyMsg').hidden=shown>0;
  document.getElementById('resetTicks').hidden=!local;
  document.getElementById('progress').textContent='Da fare: '+done+' di '+items.length+' fatte';
  [].forEach.call(document.querySelectorAll('.filters [data-filter]'),function(b){b.setAttribute('aria-pressed',b.getAttribute('data-filter')===filter?'true':'false');});
  nextDeadline();
}
items.forEach(function(li){
  li.querySelector('.check').addEventListener('click',function(){
    var id=li.getAttribute('data-id'),nv=!isDone(id);
    if(nv===!!byId[id].fatto)delete ticks[id];else ticks[id]=nv;
    set('ticks',ticks);render();});
});
[].forEach.call(document.querySelectorAll('.filters [data-filter]'),function(b){
  b.addEventListener('click',function(){filter=b.getAttribute('data-filter');set('filter',filter);render();});});
document.getElementById('resetTicks').addEventListener('click',function(){
  if(confirm('Annullare le spunte fatte su questo dispositivo e tornare allo stato del sito?')){ticks={};set('ticks',ticks);render();}});

/* next deadline */
function fmt(s){var p=s.split('-');return p[2]+'/'+p[1];}
function nextDeadline(){
  var now=new Date(),today=now.getFullYear()+'-'+('0'+(now.getMonth()+1)).slice(-2)+'-'+('0'+now.getDate()).slice(-2);
  var open=data.filter(function(d){return d.scadenza&&!isDone(d.id);}).sort(function(a,b){return a.scadenza<b.scadenza?-1:a.scadenza>b.scadenza?1:0;});
  var k=document.getElementById('nextK'),t=document.getElementById('nextT'),a=document.getElementById('nextCard');
  if(!open.length){k.textContent='Prossima scadenza';t.textContent='Tutto fatto: niente in sospeso.';a.setAttribute('href','#da-fare');return;}
  var first=open[0].scadenza,same=open.filter(function(d){return d.scadenza===first;});
  var late=first<today?' · in ritardo':'';
  k.textContent='Prossima scadenza · entro '+fmt(first)+late;
  t.textContent=same.map(function(d){return d.voce;}).join(' · ');
  a.setAttribute('href','#da-fare');
}

/* countdown to 31/12/2026 14:35 Europe/Rome = 13:35 UTC */
var dep=Date.UTC(2026,11,31,13,35),end=Date.UTC(2027,0,4,12,10);
function tick(){
  var n=Date.now(),el=document.getElementById('countdown');
  if(n<dep){var s=Math.floor((dep-n)/1000),d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60);
    el.textContent='Partenza tra '+(d?d+' g ':'')+h+' h '+('0'+m).slice(-2)+' min';}
  else if(n<end){el.textContent='Buon viaggio! Siete a Istanbul';}
  else{el.textContent='Viaggio concluso';}
}
tick();setInterval(tick,30000);

/* open/closed sections */
var openState=get('open',{});
[].forEach.call(document.querySelectorAll('details[data-key]'),function(d){
  var k=d.getAttribute('data-key');
  if(Object.prototype.hasOwnProperty.call(openState,k))d.open=!!openState[k];
  d.addEventListener('toggle',function(){openState[k]=d.open;set('open',openState);});
});

/* copy */
[].forEach.call(document.querySelectorAll('[data-copy]'),function(b){
  b.addEventListener('click',function(){
    var txt=document.getElementById(b.getAttribute('data-copy')).textContent;
    function ok(){b.textContent='Copiato ✓';setTimeout(function(){b.textContent='Copia';},2000);}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(ok,fallback);}else fallback();
    function fallback(){var ta=document.createElement('textarea');ta.value=txt;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');ok();}catch(e){}document.body.removeChild(ta);}
  });
});

/* nav highlight */
var navLinks=[].slice.call(document.querySelectorAll('nav a'));
var secs=navLinks.map(function(a){return document.getElementById(a.getAttribute('href').slice(1));});
function hl(){
  var y=window.scrollY+80,cur=0;
  secs.forEach(function(s,i){if(s&&s.offsetTop<=y)cur=i;});
  navLinks.forEach(function(a,i){a.classList.toggle('on',i===cur);});
  var on=navLinks[cur];if(on&&on.parentNode.scrollWidth>on.parentNode.clientWidth){
    var p=on.parentNode,l=on.offsetLeft-p.offsetLeft;if(l<p.scrollLeft||l+on.offsetWidth>p.scrollLeft+p.clientWidth)p.scrollLeft=l-16;}
}

/* scroll persistence */
if('scrollRestoration' in history)history.scrollRestoration='manual';
var saveT=null;
function saveScroll(){set('scroll',Math.round(window.scrollY));}
window.addEventListener('scroll',function(){if(saveT)clearTimeout(saveT);saveT=setTimeout(saveScroll,150);hl();},{passive:true});
window.addEventListener('pagehide',saveScroll);
document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden')saveScroll();});

render();
var y=get('scroll',0);
/* in-page links: scroll without leaving a #hash, so a reload returns to the saved position */
document.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a)return;
  var el=document.getElementById(a.getAttribute('href').slice(1));if(!el)return;
  e.preventDefault();var det=el.closest('details');if(det&&!det.open)det.open=true;
  el.scrollIntoView({behavior:'smooth',block:'start'});
});
if(location.hash&&history.replaceState){history.replaceState(null,'',location.pathname+location.search);}
var userMoved=false;
['touchstart','wheel','keydown'].forEach(function(ev){window.addEventListener(ev,function(){userMoved=true;},{passive:true,once:true});});
function restore(){if(!userMoved&&y>0)window.scrollTo(0,y);hl();}
restore();
window.addEventListener('load',function(){restore();setTimeout(restore,300);});
})();
