// ICONICS – Navigation, Videos, Setlist-Suche, Anfrage-Formular
(function(){
var h=document.querySelector('.hdr');
function s(){h.classList.toggle('solid',scrollY>30)}addEventListener('scroll',s,{passive:true});s();
var mn=document.getElementById('mnav');
document.querySelectorAll('[data-menu]').forEach(function(b){b.addEventListener('click',function(){mn.classList.toggle('open');document.body.style.overflow=mn.classList.contains('open')?'hidden':''})});
mn.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){mn.classList.remove('open');document.body.style.overflow=''})});

// YouTube erst nach Klick laden (Datenschutz + Ladezeit)
document.querySelectorAll('.yt').forEach(function(el){el.addEventListener('click',function(){
  el.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+el.dataset.id+'?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="'+el.dataset.title+'"></iframe>';
},{once:true})});

// Setlist-Suche
var q=document.getElementById('setq');
if(q)q.addEventListener('input',function(){var v=q.value.toLowerCase();document.querySelectorAll('.setlist li').forEach(function(li){li.style.display=li.textContent.toLowerCase().indexOf(v)>-1?'':'none'})});

// Anfrage-Formular
var M=document.getElementById('anfrage');if(!M)return;
var steps=[].slice.call(M.querySelectorAll('.ws')),cur=0,bar=M.querySelector('.prog i');
function show(i){steps.forEach(function(s,k){s.classList.toggle('on',k===i)});cur=i;bar.style.width=((i+1)/(steps.length-1)*100)+'%'}
function open(pre){M.classList.add('open');document.body.style.overflow='hidden';if(pre){var r=M.querySelector('input[name=anlass][value="'+pre+'"]');if(r)r.checked=true}show(0)}
function close(){M.classList.remove('open');document.body.style.overflow=''}
document.querySelectorAll('[data-anfrage]').forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();open(b.dataset.anfrage)})});
M.addEventListener('click',function(e){if(e.target===M)close()});
M.querySelector('.x').addEventListener('click',close);
addEventListener('keydown',function(e){if(e.key==='Escape')close()});
if(location.hash==='#anfrage')open();
function val(n){var el=M.querySelector('[name='+n+']:checked')||M.querySelector('[name='+n+']');return el?el.value.trim():''}
function vals(n){return [].map.call(M.querySelectorAll('[name='+n+']:checked'),function(x){return x.value}).join(', ')}
function ok(){var s=steps[cur],bad=null;s.querySelectorAll('[required]').forEach(function(f){
  if(bad)return;if(f.type==='radio'){if(!s.querySelector('[name='+f.name+']:checked'))bad=f}else if(f.type==='checkbox'){if(!f.checked)bad=f}else if(!f.checkValidity())bad=f});
  var m=s.querySelector('.msg');if(bad){m.className='msg err';m.textContent='Bitte fülle die markierten Angaben aus.';return false}m.textContent='';return true}
M.querySelectorAll('[data-next]').forEach(function(b){b.addEventListener('click',function(){if(ok())show(cur+1)})});
M.querySelectorAll('[data-back]').forEach(function(b){b.addEventListener('click',function(){show(cur-1)})});
M.querySelector('form').addEventListener('submit',async function(e){
  e.preventDefault();if(!ok())return;var m=steps[cur].querySelector('.msg'),btn=e.submitter;
  m.className='msg';m.textContent='Anfrage wird gesendet …';btn.disabled=true;
  var d={name:val('name'),email:val('email'),telefon:val('telefon'),datum:val('datum'),anlass:'ICONICS – '+val('anlass'),
    paketText:'ICONICS Band: '+val('besetzung')+(vals('teile')?' | Programm: '+vals('teile'):''),budget:val('budget'),ort:val('ort'),region:'ICONICS-Website',gaeste:val('gaeste'),
    nachricht:'[Anfrage über iconicsband.de] '+val('nachricht')};
  try{var r=await fetch(M.dataset.url,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({source:'website',data:d})});
    var j=await r.json();if(!j.ok)throw new Error(j.error||'Fehler');show(steps.length-1)}
  catch(err){m.className='msg err';m.innerHTML='Das hat leider nicht geklappt. Schreib uns direkt an <a href="mailto:info@iconicsband.de">info@iconicsband.de</a> oder per WhatsApp.';btn.disabled=false}
});
})();
