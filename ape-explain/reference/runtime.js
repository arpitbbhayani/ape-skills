/* ape-explain runtime: stepper and its filmstrip, live-figure helper, linked highlight, theme toggle, side nav. No dependencies. */
(function(){
  if(window.__apeExplain)return;window.__apeExplain=1;   /* idempotent: a host may re-run scripts */
  var $=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};

  /* ---- reduced motion: freeze SMIL packets (CSS cannot reach them) ---- */
  if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches){
    $('svg').forEach(function(s){if(s.pauseAnimations)s.pauseAnimations()});
  }

  /* ---- theme: auto -> light -> dark ---- */
  var root=document.documentElement,tbtn=document.querySelector('[data-theme-toggle]');
  var modes=['auto','light','dark'];
  function setTheme(m){
    if(m==='auto')root.removeAttribute('data-theme');else root.setAttribute('data-theme',m);
    if(tbtn)tbtn.textContent='Theme: '+m;
    try{localStorage.setItem('ape-theme',m)}catch(e){}
  }
  var hostTheme=root.hasAttribute('data-slashdocs-theme');   /* Slashdocs sets the theme; do not fight it */
  if(!hostTheme){
    var saved=root.getAttribute('data-theme')||'auto';try{saved=localStorage.getItem('ape-theme')||saved}catch(e){}
    setTheme(modes.indexOf(saved)<0?'auto':saved);
    if(tbtn)tbtn.addEventListener('click',function(){
      var cur=root.getAttribute('data-theme')||'auto';setTheme(modes[(modes.indexOf(cur)+1)%3]);
    });
  }else if(tbtn){tbtn.hidden=true}

  /* ---- stepper: figure.stepper > .stage [data-s | data-at] + ol.cap > li ---- */
  $('.stepper').forEach(function(fig){
    var caps=$('.cap>li',fig),n=caps.length,cur=1,timer=null;
    if(!n)return;
    var ctl=document.createElement('div');ctl.className='ctl';
    ctl.innerHTML='<button class="btn" data-a="prev" aria-label="Previous step">&larr; Back</button>'+
      '<button class="btn primary" data-a="play">Play</button>'+
      '<button class="btn" data-a="next" aria-label="Next step">Next &rarr;</button>'+
      '<span class="count" aria-live="polite"></span><span class="dots"></span>';
    fig.insertBefore(ctl,fig.querySelector('figcaption')||null);
    var dots=ctl.querySelector('.dots'),count=ctl.querySelector('.count'),play=ctl.querySelector('[data-a=play]');
    caps.forEach(function(_,i){
      var b=document.createElement('button');b.setAttribute('aria-label','Step '+(i+1));
      b.addEventListener('click',function(){stop();go(i+1)});dots.appendChild(b);
    });
    caps.forEach(function(c,i){
      c.tabIndex=0;c.setAttribute('role','button');
      c.addEventListener('click',function(){stop();go(i+1)});
      c.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){stop();go(i+1);e.preventDefault()}});
    });
    function go(k){
      cur=Math.max(1,Math.min(n,k));
      $('[data-s]',fig).forEach(function(el){el.classList.toggle('on',+el.getAttribute('data-s')<=cur)});
      $('[data-at]',fig).forEach(function(el){
        el.classList.toggle('on',el.getAttribute('data-at').split(' ').indexOf(String(cur))>-1)});
      caps.forEach(function(c,i){c.classList.toggle('on',i+1===cur)});
      $('button',dots).forEach(function(b,i){b.classList.toggle('on',i+1===cur);b.classList.toggle('past',i+1<cur)});
      count.textContent='STEP '+cur+' / '+n;
      ctl.querySelector('[data-a=prev]').disabled=cur===1;
      ctl.querySelector('[data-a=next]').disabled=cur===n;
    }
    function stop(){clearInterval(timer);timer=null;play.textContent=cur===n?'Replay':'Play'}
    function start(){
      if(cur===n)go(1);play.textContent='Pause';
      timer=setInterval(function(){if(cur>=n){stop();return}go(cur+1);if(cur>=n)stop()},3200);
    }
    ctl.addEventListener('click',function(e){
      var a=e.target.getAttribute&&e.target.getAttribute('data-a');if(!a)return;
      if(a==='prev'){stop();go(cur-1)}
      if(a==='next'){stop();go(cur+1)}
      if(a==='play'){timer?stop():start()}
    });
    fig.tabIndex=0;
    fig.addEventListener('keydown',function(e){
      if(e.target!==fig)return;
      if(e.key==='ArrowRight'){stop();go(cur+1);e.preventDefault()}
      if(e.key==='ArrowLeft'){stop();go(cur-1);e.preventDefault()}
    });
    fig.classList.add('armed');go(1);
    fig.__ape={go:go,cur:function(){return cur},n:n};
  });

  /* ---- filmstrip: every step of a stepper as a static frame. Hidden on screen; shown in print and when
     <html data-film> is set (look.sh FILM=1), so the whole sequence can be read without clicking. ---- */
  $('.stepper').forEach(function(fig){
    var stage=fig.querySelector('.stage'),svg=stage&&stage.querySelector('svg'),caps=$('.cap>li',fig);
    if(!svg||!caps.length||fig.querySelector('.film'))return;
    var film=document.createElement('div');film.className='film';film.setAttribute('aria-hidden','true');
    caps.forEach(function(cap,i){
      var k=i+1,frame=document.createElement('div'),b=document.createElement('b'),c=svg.cloneNode(true);
      frame.className='frame';
      var title=cap.querySelector('strong');b.textContent=k+'. '+(title?title.textContent:'');
      $('[data-s]',c).forEach(function(el){if(+el.getAttribute('data-s')>k)el.remove()});
      $('[data-at]',c).forEach(function(el){if(el.getAttribute('data-at').split(' ').indexOf(String(k))<0)el.remove()});
      $('[data-s],[data-at]',c).forEach(function(el){el.removeAttribute('data-s');el.removeAttribute('data-at');el.classList.remove('on')});
      $('[id]',c).forEach(function(el){el.removeAttribute('id')});
      c.removeAttribute('id');c.removeAttribute('role');c.removeAttribute('aria-label');
      frame.appendChild(b);frame.appendChild(c);film.appendChild(frame);
    });
    stage.parentNode.insertBefore(film,stage.nextSibling);
  });

  /* ---- live figures: apeLive(root, compute, draw) wires the controls so each page writes only its model.
     compute(values) gets {name: number} for every input in root and returns an object. Each key fills the
     element with data-out="key"; `status` and `tone` (good | mid | bad) fill .status. draw(values, result, root)
     is optional, for redrawing the SVG. It runs once at load and on every input. ---- */
  window.apeLive=function(root,compute,draw){
    if(typeof root==='string')root=document.querySelector(root);
    if(!root)return null;
    var inputs=$('input,select',root);
    function values(){var v={};inputs.forEach(function(i){v[i.name||i.id]=i.type==='checkbox'?(i.checked?1:0):+i.value});return v}
    function run(){
      var v=values();
      inputs.forEach(function(i){
        var o=i.id&&root.querySelector('output[for="'+i.id+'"]');if(o)o.textContent=i.value});
      var r=compute(v)||{};
      $('[data-out]',root).forEach(function(el){var k=el.getAttribute('data-out');if(k in r)el.textContent=r[k]});
      var st=root.querySelector('.status');
      if(st&&r.status!=null){st.textContent=r.status;st.className='status'+(r.tone?' '+r.tone:'')}
      if(draw)draw(v,r,root);
      return r;
    }
    inputs.forEach(function(i){i.addEventListener('input',run);i.addEventListener('change',run)});
    run();
    return {run:run,values:values,set:function(name,val){
      inputs.forEach(function(i){if((i.name||i.id)===name)i.value=val});return run()}};
  };

  /* ---- linked highlight: .ref[data-ref="x"] lights every [data-ref~=x] ---- */
  function link(on,ref){
    document.body.classList.toggle('linking',on);
    $('[data-ref]').forEach(function(el){
      var hit=on&&(' '+el.getAttribute('data-ref')+' ').indexOf(' '+ref+' ')>-1;
      el.classList.toggle('hl',hit);
    });
  }
  $('.ref').forEach(function(t){
    var r=t.getAttribute('data-ref').split(' ')[0];
    t.tabIndex=0;
    ['mouseenter','focus'].forEach(function(ev){t.addEventListener(ev,function(){link(true,r)})});
    ['mouseleave','blur'].forEach(function(ev){t.addEventListener(ev,function(){link(false)})});
  });

  /* ---- side nav for 4+ sections ---- */
  var secs=$('section[id][data-nav]');
  if(secs.length>=4){
    var nav=document.createElement('nav');nav.className='rail-nav';nav.setAttribute('aria-label','Sections');
    secs.forEach(function(s){
      var a=document.createElement('a');a.href='#'+s.id;a.textContent=s.getAttribute('data-nav');nav.appendChild(a)});
    document.body.appendChild(nav);
    if('IntersectionObserver' in window){
      var io=new IntersectionObserver(function(en){
        en.forEach(function(e){if(e.isIntersecting){
          $('a',nav).forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)})}});
      },{rootMargin:'-30% 0px -60% 0px'});
      secs.forEach(function(s){io.observe(s)});
    }
  }
})();
