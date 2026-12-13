(function(){
  var d=document, root=d.documentElement;

  // a header that has wrapped past the 80px kept clear above linked headings stops sticking
  var hd=d.querySelector('.site-header');
  if(hd&&window.ResizeObserver){new ResizeObserver(function(){hd.classList.toggle('tall',hd.offsetHeight>80);}).observe(hd);}

  // theme toggle
  var tb=d.getElementById('theme');
  if(tb){tb.addEventListener('click',function(){
    var cur=root.getAttribute('data-theme');
    if(!cur){cur=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}
    var next=cur==='dark'?'light':'dark';
    root.setAttribute('data-theme',next);
    d.querySelectorAll('meta[name=theme-color]').forEach(function(m){m.setAttribute('content',next==='dark'?'#1f1a15':'#efe7d6')});
    try{localStorage.setItem('theme',next)}catch(e){}
  });}

  // project filter, with a spoken result count
  var fs=d.querySelectorAll('.filter');
  if(fs.length){
    var rows=d.querySelectorAll('#project-list li'), empty=d.getElementById('empty'), live=d.getElementById('filter-status');
    function apply(b){
      fs.forEach(function(x){x.classList.remove('active');x.setAttribute('aria-pressed','false');});
      b.classList.add('active');b.setAttribute('aria-pressed','true');
      var f=b.getAttribute('data-filter'), shown=0;
      rows.forEach(function(c){
        var ok=f==='all'||(' '+c.getAttribute('data-tags')+' ').indexOf(' '+f+' ')>-1;
        c.hidden=!ok; if(ok){shown++;}
      });
      empty.hidden=shown>0;
      if(live){live.textContent='Showing '+shown+' of '+rows.length+' projects';}
    }
    // the chosen filter lives in the URL (#space), so it can be linked and survives Back
    function fromHash(){
      var h=location.hash.slice(1), m=null;
      fs.forEach(function(b){if(b.getAttribute('data-filter')===h){m=b;}});
      if(m){apply(m);}else if(!h){apply(fs[0]);}
    }
    fs.forEach(function(b){b.addEventListener('click',function(){
      apply(b);
      var f=b.getAttribute('data-filter');
      try{history.replaceState(null,'',f==='all'?location.pathname+location.search:'#'+f)}catch(e){}
    });});
    if(location.hash){fromHash();}
    addEventListener('hashchange',fromHash);
  }

  // resized copies fall back to the original once; only if that fails too does the image drop out.
  // "complete and no width" filters out a stale error event from the copy that was just replaced.
  function retry(i){var u=i.getAttribute('data-full');if(!u)return false;i.removeAttribute('data-full');i.src=u;return true;}
  function broken(i){return i.complete&&i.naturalWidth===0;}
  function watch(i,drop){
    function check(){if(broken(i)&&!retry(i)){drop();}}
    i.addEventListener('error',check);check();
  }

  // images that fail to load (e.g. a dead hotlink) drop out instead of leaving empty boxes
  function gone(i){var f=i.closest('figure');
    // equations and tables carry the argument: leave a link in their place so no heading or lead-in is left empty
    if(f&&f.classList.contains('plain')){var a=i.closest('a');if(a&&!a.classList.contains('open-img')){a.className='open-img';a.removeAttribute('tabindex');a.removeAttribute('aria-hidden');a.appendChild(d.createTextNode(i.alt+' (open image)'));}return;}
    // a caption with a link outlives its picture
    if(f&&f.querySelector('figcaption a')){f.classList.add('lost-img');return;}
    if(f){f.classList.add('broken-fig');var q=f.previousElementSibling;if(q&&q.tagName==='P'&&/:\s*$/.test(q.textContent)){q.hidden=true;}var r=f.parentNode;if(r&&r.classList.contains('fig-row')&&!r.querySelector('figure:not(.broken-fig)')){r.style.display='none';}var g=(r&&r.classList.contains('fig-row'))?r:f;if(!g.style||g.style.display==='none'||g.classList.contains('broken-fig')){var c=g.nextElementSibling;if(c&&c.classList.contains('cap')){c.hidden=true;}}}}
  d.querySelectorAll('.about-top .portrait').forEach(function(i){
    function nop(){
      // arriving by a link to a section: keep the picture's space, so the heading does not move under the header
      if(location.hash){i.style.visibility='hidden';return;}
      i.parentNode.classList.add('no-portrait');
    }
    watch(i,nop);
  });
  d.querySelectorAll('.row .thumb img').forEach(function(i){
    function nt(){var t=i.parentNode;if(t.classList.contains('plate-thumb')){t.classList.remove('has-photo');i.remove();return;}var a=i.closest('.row');if(a){a.classList.add('no-thumb');}}
    watch(i,nt);
  });
  d.querySelectorAll('.project figure img').forEach(function(i){
    var za=i.closest('a.zoom');
    function hold(){if(za){za.setAttribute('tabindex','-1');za.setAttribute('aria-hidden','true');}}
    function free(){if(za){za.removeAttribute('tabindex');za.removeAttribute('aria-hidden');}}
    if(i.complete&&i.naturalWidth>0){return;}
    hold();
    if(za){za.classList.add('wait');}
    i.addEventListener('load',function(){if(za){za.classList.remove('wait');}free();});
    watch(i,function(){hold();gone(i);});
  });

  // animated GIFs get a Pause button: pausing swaps in a canvas holding the first frame
  // (drawing an animated image to a canvas paints its first frame). Reduced motion starts paused.
  d.querySelectorAll('.project figure img[src$=".gif"]').forEach(function(i){
    var f=i.closest('figure'), still=null, b=null;
    function play(){if(still){still.remove();still=null;}i.style.display='';b.textContent='Pause';b.setAttribute('aria-label','Pause animation: '+i.alt);}
    function pause(){
      var c=d.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;
      var x=c.getContext('2d');if(!x){return;}x.drawImage(i,0,0);
      c.className='still';c.setAttribute('role','img');c.setAttribute('aria-label',i.alt+' (paused, first frame)');
      i.parentNode.insertBefore(c,i);i.style.display='none';still=c;b.textContent='Play';b.setAttribute('aria-label','Play animation: '+i.alt);
    }
    function ready(){
      if(b||!i.naturalWidth){return;}
      b=d.createElement('button');b.type='button';b.className='gif-toggle';
      f.appendChild(b);play();
      b.addEventListener('click',function(){if(still){play();}else{pause();}});
      if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches){pause();}
    }
    if(i.complete){ready();}else{i.addEventListener('load',ready);}
  });

  // Hasselhoff stamp: tap or hold it and the 99 seconds run down. Static for reduced motion.
  var st=d.querySelector('.facts div.stamped dd');
  if(st&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)){
    var dd=st,orig=dd.textContent,tm=null,rest=null,left=99,press=null,ended=0;st=d.createElement('button');st.type='button';st.textContent=orig;dd.textContent='';dd.appendChild(st);
    function stop(){clearInterval(tm);clearTimeout(rest);tm=rest=null;st.textContent=orig;}
    function go(){stop();left=99;tm=setInterval(function(){left-=1;st.textContent=left?left+'\u00a0seconds':'Time’s up';if(!left){clearInterval(tm);tm=null;if(!press){rest=setTimeout(stop,2000);}}},100);}
    // a quick press leaves the clock running and the next one resets it; a long press runs it only while held
    function down(){if(press){return;}press={at:Date.now(),was:!!(tm||rest)};if(!press.was){go();}}
    function up(){if(!press){return;}var p=press;press=null;ended=Date.now();if(p.was||ended-p.at>=350){stop();}else if(!tm){rest=setTimeout(stop,2000);}}
    function cancel(){if(press){press=null;ended=Date.now();stop();}}
    var hint=d.createElement('span');hint.className='hold-hint';hint.id='clock-hint';hint.textContent='Tap or hold the stamp to run the clock, ten times fast.';st.setAttribute('aria-describedby',hint.id);
    var more=d.createElement('span');more.className='sr-only';more.textContent=' Press again to reset.';hint.appendChild(more);dd.parentNode.appendChild(hint);
    st.addEventListener('contextmenu',function(e){e.preventDefault();});
    st.addEventListener('pointerdown',function(e){if(!e.button){down();}});
    st.addEventListener('pointerup',up);
    ['pointerleave','pointercancel'].forEach(function(n){st.addEventListener(n,cancel);});
    st.addEventListener('keydown',function(e){if(e.key===' '||e.key==='Enter'){e.preventDefault();if(!e.repeat){down();}}});
    st.addEventListener('keyup',function(e){if(e.key===' '||e.key==='Enter'){e.preventDefault();up();}});
    // assistive tools often send only a click; clicks that trail a handled press are ignored
    st.addEventListener('click',function(){if(press||Date.now()-ended<400){return;}if(tm||rest){stop();}else{go();}});
    st.addEventListener('blur',function(){press=null;stop();});
  }

  // image lightbox: figure images are real links to the full image, so they work without JS.
  // On phones, or whenever the overlay could not show the image at least as large as the page does,
  // the link is left alone: the browser opens the full file, pinch-zoom works and Back returns.
  function roomy(im){
    // equations and tables always use the overlay: a bare transparent PNG can open as black ink on a dark page
    if(im&&im.closest('figure.plain'))return true;
    if(matchMedia('(max-width:620px)').matches)return false;
    if(!im||!im.naturalWidth)return true;
    var cs=getComputedStyle(im), shown=im.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
    var fit=Math.min(innerWidth-20, im.naturalWidth, (innerHeight-124)*im.naturalWidth/im.naturalHeight);
    return fit>=shown-1;
  }
  var lb=d.getElementById('lightbox');
  if(lb){
    var lbi=lb.querySelector('img'), box=lb.querySelector('.lb-box'), closeBtn=lb.querySelector('.lb-close'),
        bar=lb.querySelector('.lb-bar'), sizeBtn=lb.querySelector('.lb-size'), hint=lb.querySelector('.lb-hint'),
        opener=null, plain=false, actual=false, pushed=false, leaving=false;
    function pans(){return box.scrollWidth>box.clientWidth+1||box.scrollHeight>box.clientHeight+1;}
    // offer "Actual size" only when fitting had to shrink the image; say how to move only when there is more to see
    function layout(){
      if(lb.hidden||!plain){bar.hidden=true;return;}
      if(!actual){var more=lbi.naturalWidth>0&&Math.min(lbi.naturalWidth+24,1200)>lbi.getBoundingClientRect().width+1;bar.hidden=!more;lb.classList.toggle('zoomable',more);}
      else{bar.hidden=false;}
      sizeBtn.textContent=actual?'Fit to screen':'Actual size';
      hint.hidden=!(actual&&pans());
      if(actual&&pans()){box.tabIndex=0;box.setAttribute('role','group');box.setAttribute('aria-label','Image, scrollable');}
      else{box.removeAttribute('tabindex');box.removeAttribute('role');box.removeAttribute('aria-label');}
    }
    function size(on){actual=on;lb.classList.toggle('actual',on);box.scrollTop=0;box.scrollLeft=0;layout();}
    // the open overlay owns one history entry, so the phone's Back button closes it instead of leaving the page
    function links(){return [].slice.call(d.querySelectorAll('.project a.zoom'));}
    function mark(){try{history.pushState({lb:1,i:links().indexOf(opener)},'');pushed=true;}catch(e){pushed=false;}}
    function show(a){var im=a.querySelector('img');opener=a;lbi.src=a.href;lbi.alt=im?im.alt:'';
      plain=!!a.closest('figure.plain');lb.classList.toggle('plain',plain);lb.classList.remove('zoomable');
      lb.hidden=false;size(false);closeBtn.focus({preventScroll:true});}
    function hide(){lb.hidden=true;if(opener){opener.focus({preventScroll:true});opener=null;}}
    function close(){hide();if(pushed){pushed=false;leaving=true;history.back();}}
    addEventListener('popstate',function(){
      if(leaving){leaving=false;if(!lb.hidden){mark();}return;}
      var s=history.state;
      if(!lb.hidden){if(!(s&&s.lb)){pushed=false;hide();}}
      // Forward onto the overlay's entry: show that image again, so the next Back has something to close
      else if(s&&s.lb){var a=links()[s.i];if(a){pushed=true;show(a);}else{leaving=true;history.back();}}
    });
    // reloaded while the overlay was open: drop its leftover entry so Back is not a dead press
    if(history.state&&history.state.lb){leaving=true;history.back();}
    lbi.addEventListener('load',layout);
    addEventListener('resize',layout);
    d.addEventListener('click',function(e){
      var a=e.target.closest&&e.target.closest('.project a.zoom');
      if(a){if(!roomy(a.querySelector('img'))){return;}e.preventDefault();show(a);if(!leaving){mark();}}
      else if(lb.hidden){return;}
      // a pan or stray tap must not dismiss an equation; only Close, Escape or Back do
      else if(!plain||e.target.closest('.lb-close')){close();}
      else if(e.target.closest('.lb-size')||(e.target===lbi&&!bar.hidden)){size(!actual);}
    });
    d.addEventListener('keydown',function(e){
      if(lb.hidden)return;
      if(e.key==='Escape'){close();}
      else if(e.key==='Tab'){e.preventDefault();
        var stops=[closeBtn];if(!bar.hidden){stops.push(sizeBtn);}if(box.hasAttribute('tabindex')){stops.push(box);}
        var n=stops.indexOf(d.activeElement)+(e.shiftKey?-1:1);stops[(n+stops.length)%stops.length].focus();}
    });
  }
})();
