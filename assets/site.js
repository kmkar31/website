(function(){
  var d=document, root=d.documentElement;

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

  // printing: open folded sections so they reach the paper, then fold them again
  var folded=[];
  addEventListener('beforeprint',function(){folded=[].slice.call(d.querySelectorAll('details:not([open])'));folded.forEach(function(x){x.open=true;});});
  addEventListener('afterprint',function(){folded.forEach(function(x){x.open=false;});});

  // images that fail to load (e.g. a dead hotlink) drop out instead of leaving empty boxes
  function gone(i){var f=i.closest('figure');
    // equations and tables carry the argument: leave a link in their place so no heading or lead-in is left empty
    if(f&&f.classList.contains('plain')){var a=i.closest('a');if(a&&!a.classList.contains('open-img')){a.className='open-img';a.removeAttribute('tabindex');a.removeAttribute('aria-hidden');a.appendChild(d.createTextNode(i.alt+' (open image)'));}return;}
    if(f){f.classList.add('broken-fig');var q=f.previousElementSibling;if(q&&q.tagName==='P'&&/:\s*$/.test(q.textContent)){q.hidden=true;}var r=f.parentNode;if(r&&r.classList.contains('fig-row')&&!r.querySelector('figure:not(.broken-fig)')){r.style.display='none';}var g=(r&&r.classList.contains('fig-row'))?r:f;if(!g.style||g.style.display==='none'||g.classList.contains('broken-fig')){var c=g.nextElementSibling;if(c&&c.classList.contains('cap')){c.hidden=true;}}}}
  d.querySelectorAll('.about-top .portrait').forEach(function(i){
    function nop(){i.parentNode.classList.add('no-portrait');}
    if(i.complete&&i.naturalWidth===0){nop();}else{i.addEventListener('error',nop);}
  });
  d.querySelectorAll('.row .thumb img').forEach(function(i){
    function nt(){var t=i.parentNode;if(t.classList.contains('plate-thumb')){t.classList.remove('has-photo');i.remove();return;}var a=i.closest('.row');if(a){a.classList.add('no-thumb');}}
    if(i.complete&&i.naturalWidth===0){nt();}else{i.addEventListener('error',nt);}
  });
  d.querySelectorAll('.project figure img').forEach(function(i){
    var za=i.closest('a.zoom');
    function hold(){if(za){za.setAttribute('tabindex','-1');za.setAttribute('aria-hidden','true');}}
    function free(){if(za){za.removeAttribute('tabindex');za.removeAttribute('aria-hidden');}}
    if(i.complete&&i.naturalWidth>0){return;}
    if(i.complete){hold();gone(i);return;}
    hold();
    if(za){za.classList.add('wait');}
    i.addEventListener('load',function(){if(za){za.classList.remove('wait');}});
    i.addEventListener('load',free);
    i.addEventListener('error',function(){hold();gone(i);});
  });

  // Hasselhoff stamp: hold it and the 99 seconds run down. Static for reduced motion; text is restored on release.
  var st=d.querySelector('.facts div.stamped dd');
  if(st&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)){
    var dd=st,orig=dd.textContent,tm=null,left=99;st=d.createElement('button');st.type='button';st.textContent=orig;dd.textContent='';dd.appendChild(st);
    function stop(){if(tm){clearInterval(tm);tm=null;}st.textContent=orig;left=99;}
    function go(){if(tm)return;left=99;tm=setInterval(function(){left=Math.max(0,left-1);st.textContent=left?left+' seconds':'Time\u2019s up';if(left===0){clearInterval(tm);tm=null;}},100);}
    st.setAttribute('aria-label',orig+'. Hold to run the clock.');
    var hint=d.createElement('span');hint.className='hold-hint';hint.textContent='Hold the stamp to run the clock.';dd.parentNode.appendChild(hint);
    st.addEventListener('contextmenu',function(e){e.preventDefault();});
    st.addEventListener('pointerdown',go);
    st.addEventListener('keydown',function(e){if(e.key===' '||e.key==='Enter'){e.preventDefault();go();}});
    st.addEventListener('keyup',function(e){if(e.key===' '||e.key==='Enter'){stop();}});
    st.addEventListener('blur',stop);
    ['pointerup','pointerleave','pointercancel'].forEach(function(n){st.addEventListener(n,stop);});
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
    function mark(){try{history.pushState({lb:1},'');pushed=true;}catch(e){pushed=false;}}
    function hide(){lb.hidden=true;if(opener){opener.focus({preventScroll:true});opener=null;}}
    function close(){hide();if(pushed){pushed=false;leaving=true;history.back();}}
    addEventListener('popstate',function(){
      if(leaving){leaving=false;if(!lb.hidden){mark();}return;}
      if(!lb.hidden&&!(history.state&&history.state.lb)){pushed=false;hide();}
    });
    // reloaded while the overlay was open: drop its leftover entry so Back is not a dead press
    if(history.state&&history.state.lb){leaving=true;history.back();}
    lbi.addEventListener('load',layout);
    addEventListener('resize',layout);
    d.addEventListener('click',function(e){
      var a=e.target.closest&&e.target.closest('.project a.zoom');
      if(a){var im=a.querySelector('img');if(!roomy(im)){return;}e.preventDefault();opener=a;lbi.src=a.href;lbi.alt=im?im.alt:'';
        plain=!!a.closest('figure.plain');lb.classList.toggle('plain',plain);lb.classList.remove('zoomable');
        lb.hidden=false;size(false);closeBtn.focus();if(!leaving){mark();}}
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
