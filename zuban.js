
// ZubanAi tools on PakToolkit: prompt tabs/copy + Urdu voice typing. Har hissa apne element ki maujoodgi par chalta hai.
(function(){
  // Prompt tabs + copy
  document.querySelectorAll('.zv-tabs').forEach(function(tabs){
    var box = tabs.closest('.toolbox'); if(!box) return;
    tabs.querySelectorAll('.zv-tab').forEach(function(btn){
      btn.addEventListener('click', function(){
        tabs.querySelectorAll('.zv-tab').forEach(function(x){x.classList.remove('on');});
        btn.classList.add('on');
        box.querySelectorAll('.zv-panel').forEach(function(p){
          p.hidden = p.getAttribute('data-zv-panel') !== btn.getAttribute('data-zv-tab');
        });
      });
    });
  });
  document.querySelectorAll('[data-zv-copy]').forEach(function(b){
    b.addEventListener('click', function(){
      var panel = b.closest('.zv-panel'); if(!panel) return;
      var t = panel.querySelector('.zv-prompt');
      navigator.clipboard.writeText(t.innerText).then(function(){
        var old = b.textContent; b.textContent = '✓ Copy ho gaya';
        setTimeout(function(){ b.textContent = old; }, 1500);
      });
    });
  });
  // Voice typing
  var ta = document.getElementById('zv-text'); if(!ta) return;
  var status = document.getElementById('zv-status'), mic = document.getElementById('zv-mic'),
      langSel = document.getElementById('zv-lang'), cont = document.getElementById('zv-cont'),
      count = document.getElementById('zv-count'), undoBtn = document.getElementById('zv-undo');
  var lastDeleted = '';
  var micLabel = document.getElementById('zv-mic-label');
  function upd(){ var t = ta.value.trim(); count.textContent = (t ? t.split(/\s+/).length : 0) + ' alfaaz · ' + ta.value.length + ' haroof'; }
  function save(){ try{ localStorage.setItem('zubanai-text', ta.value); }catch(e){} upd(); }
  try{ ta.value = localStorage.getItem('zubanai-text') || ''; }catch(e){}
  upd(); ta.addEventListener('input', save);
  var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  var rec = null, wantOn = false, listening = false;
  if(!SR){ status.textContent = 'Is browser mein voice typing nahi chalti — Chrome istemal karein.'; mic.disabled = true; }
  else{
    rec = new SR(); rec.interimResults = true; rec.continuous = true;
    rec.onresult = function(ev){
      var fin = '', interim = '';
      for(var i = ev.resultIndex; i < ev.results.length; i++){
        if(ev.results[i].isFinal) fin += ev.results[i][0].transcript; else interim += ev.results[i][0].transcript;
      }
      if(fin){ ta.value = (ta.value ? ta.value.replace(/\s+$/, '') + ' ' : '') + fin; save(); }
      status.textContent = interim ? ('Sun raha hai: ' + interim) : 'Sun raha hai…';
    };
    rec.onend = function(){
      if(wantOn && cont.checked){ try{ rec.start(); }catch(e){} return; }
      listening = false; mic.textContent = '🎙'; micLabel.textContent = 'Start';
      status.textContent = 'Ruk gaya. Start dabane se phir shuru hoga.';
    };
    rec.onerror = function(ev){
      if(ev.error === 'not-allowed'){ wantOn = false; listening = false; mic.textContent = '🎙'; micLabel.textContent = 'Start';
        status.textContent = 'Mic ki ijazat nahi mili — browser ke address bar se mic allow karein.'; }
    };
  }
  mic.addEventListener('click', function(){
    if(!rec) return;
    if(listening){ wantOn = false; rec.stop(); return; }
    rec.lang = langSel.value; wantOn = true; listening = true;
    try{ rec.start(); }catch(e){}
    mic.textContent = '⏹'; micLabel.textContent = 'Stop'; status.textContent = 'Sun raha hai… rokne ke liye Stop dabayein.';
  });
  document.getElementById('zv-copy').addEventListener('click', function(){
    navigator.clipboard.writeText(ta.value).then(function(){ status.textContent = 'Copy ho gaya.'; });
  });
  document.getElementById('zv-clear').addEventListener('click', function(){
    lastDeleted = ta.value; ta.value = ''; save(); undoBtn.style.display = '';
    status.textContent = 'Saaf ho gaya — wapis lane ke liye Undo dabayein.';
  });
  undoBtn.addEventListener('click', function(){ ta.value = lastDeleted; lastDeleted = ''; save(); undoBtn.style.display = 'none'; });
  document.getElementById('zv-share').addEventListener('click', function(){
    window.open('https://wa.me/?text=' + encodeURIComponent(ta.value), '_blank');
  });
  function dl(name, content, type){
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([content], {type: type})); a.download = name; a.click();
    setTimeout(function(){ URL.revokeObjectURL(a.href); }, 2000);
  }
  document.getElementById('zv-txt').addEventListener('click', function(){ dl('urdu-text.txt', ta.value, 'text/plain'); });
  document.getElementById('zv-doc').addEventListener('click', function(){ dl('urdu-text.doc', ta.value, 'application/msword'); });
  document.getElementById('zv-pdf').addEventListener('click', function(){
    var w = window.open('', '_blank');
    w.document.write('<pre style="font-size:16px;white-space:pre-wrap">' + ta.value.replace(/</g, '&lt;') + '</pre>');
    w.document.close(); w.print();
  });
  var fs = 19;
  document.getElementById('zv-fplus').addEventListener('click', function(){ fs = Math.min(30, fs + 2); ta.style.fontSize = fs + 'px'; });
  document.getElementById('zv-fminus').addEventListener('click', function(){ fs = Math.max(14, fs - 2); ta.style.fontSize = fs + 'px'; });
})();
