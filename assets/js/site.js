/* Rob Vettese site script: shared by every page. Each block checks that its elements exist. */
(function(){
  /* Forms: set FORM_ENDPOINT to a Formspree URL (https://formspree.io/f/xxxx) to receive submissions by email.
     Until then, forms open a pre-filled email to Rob so nothing is lost. */
  var FORM_ENDPOINT='';
  var EMAIL='Robv@remaxniagara.ca';
  var $=function(id){return document.getElementById(id)};
  var reviews;window.RV_REVIEWS=reviews=[
    {name:"Vanja K.",meta:"Buyer",title:"Attentive, Professional and Proactive",text:[
      "We had the pleasure of working with Rob for over a year in our search for a new home. From day one, Rob was incredibly attentive to our needs, even as our priorities shifted and the market evolved throughout the process. He was consistently professional, courteous, and always seemed to have an answer to our questions or took the time to find one.",
      "We particularly appreciated the extensive market research he conducted on our behalf and the insight he provided along the way. As we narrowed our search and ultimately found the right home, Rob was proactive in moving things along in a timely manner while working to secure the best possible deal for us.",
      "We’re excited to settle into our new home and are incredibly grateful for all of Rob’s time and effort! We’ll certainly be working with him again in the future and would highly recommend him to anyone looking to buy or sell a home."]},
    {name:"Teresa B.",meta:"Seller · Ridgeway, ON",title:"An Outstanding Real Estate Agent",text:[
      "Rob Vettese is truly an exceptional real estate agent, and we couldn’t have asked for a better person to guide us through the sale of our home in Ridgeway, Ontario. His professionalism was absolutely amazing from start to finish. We were so impressed with his knowledge, honesty, communication, and the confidence he gave us throughout the entire process. Rob genuinely cares about his clients, and that really shines through in everything he does.",
      "One of the things we appreciated most was his honest advice on pricing our home realistically for the current market. His knowledge of the local market helped us make an informed decision and gave us confidence that we were taking the right approach.",
      "Throughout the sale, Rob kept us informed, answered our questions, and reassured us every step of the way. We always felt we were in good hands and truly appreciated his patience, dedication, and genuine care. He made what can often be a stressful experience feel so much easier.",
      "We would wholeheartedly recommend Rob to anyone looking to buy or sell a home in Ridgeway or the surrounding area. If you’re looking for an agent who is 100% professional, knowledgeable, trustworthy, and committed to his clients, Rob is absolutely the person to call.",
      "Thank you, Rob, for everything you did for us. We truly appreciate your hard work and dedication, and we wouldn’t hesitate to recommend you to our family and friends. You made a real difference in our experience, and we are so grateful to have had you as our agent! ❤️"]},
    {name:"Jainil S.",meta:"Investor · Niagara Region",title:"Data Driven and Highly Experienced",text:[
      "Rob is one of the best realtors in the area. He is really data driven and highly experienced in the local market (with his experience as an investor for a long time and as a realtor helping others reach their goals). Love his attention to details and the hard working nature. He truly has his clients' needs as the top priority. With us having serious doubts about the timing of investment and worries about interest rate hikes, he guided us through everything with focus on data and the overall market trends. That gave us a lot of confidence on our decision.",
      "We would recommend him for anyone who is buying or selling residential real estate in the Niagara region"]},
    {name:"Jim G.",meta:"Investment Property Owner",title:"No Nonsense, Down to Business",text:[
      "Rob has looked after our investment property for years and ensured that only the best tenants were selected. Every single tenant paid every months rent on time, and this is totally attributed to his strict selection standards. When we decided to sell the property, we automatically only thought of Rob. He worked hard for us in this market and made sure that we got the best deal possible.",
      "If you are looking for an experienced, realtor with a no nonsense/down to business attitude, Rob’s the right person for you. My family and I highly recommend his services!"]},
    {name:"Keydler G.",meta:"Buyer",title:"Rob Made It Look Easy",text:[
      "Buying a home can be overwhelming, but Rob made it look easy. Their guidance and support were top-notch throughout the entire process. They went above and beyond to ensure everything stayed on track and kept me informed every step of the way. If you are looking for someone who is patient, expert, and truly cares about their clients, look no further!"]},
    {name:"Kristin L.",meta:"Seller & Buyer",title:"Easy and Stress Free",text:[
      "Rob was a pleasure to work with and I would highly recommend him and his team! He is extremely knowledgeable and went above and beyond to ensure our needs were met throughout the process of selling and buying our new home. He was able to connect us with contractors for renovations and other trustworthy professionals when needed, which made the entire process easy and stress free. He truly puts his clients first and is someone you can trust!",
      "Thank you, Rob!"]},
    {name:"Advanced Exhibitions",meta:"Seller · 2026",title:"Sold Within Three Weeks",text:[
      "Working with Rob to sell my property was a great experience. He's professional, reliable, and always on top of market trends. Selling in 2026 wasn't easy, but Rob sold my home within three weeks at the price he had promised. When issues came up, he handled them quickly and kept them from becoming bigger problems. He also connected me with trusted contractors who got the property market-ready fast. I highly recommend him!"]}
  ];
  var pulls=[
    {q:"From day one, Rob was incredibly attentive to our needs.",n:"Vanja K.",m:"Buyer"},
    {q:"His professionalism was absolutely amazing from start to finish.",n:"Teresa B.",m:"Seller · Ridgeway"},
    {q:"He is really data driven and highly experienced in the local market.",n:"Jainil S.",m:"Investor · Niagara"},
    {q:"Buying a home can be overwhelming, but Rob made it look easy.",n:"Keydler G.",m:"Buyer"},
    {q:"He worked hard for us in this market and made sure that we got the best deal possible.",n:"Jim G.",m:"Investment Property Owner"},
    {q:"He truly puts his clients first and is someone you can trust!",n:"Kristin L.",m:"Seller & Buyer"},
    {q:"He's professional, reliable, and always on top of market trends.",n:"Advanced Exhibitions",m:"Seller"}
  ];
  var esc=function(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML};
  var ini=function(n){return n.split(/\s+/).map(function(w){return w[0]}).slice(0,2).join('').toUpperCase()};
  var pad=function(n){return (n<10?'0':'')+n};

  // Quote strip (duplicated for seamless loop)
  var qt=$('qTrack');
  if(qt){var qh=pulls.map(function(p){return '<div class="q"><blockquote>“'+esc(p.q)+'”</blockquote><div class="who"><div class="av">'+ini(p.n)+'</div><div><strong>'+esc(p.n)+'</strong><span>'+esc(p.m)+'</span></div></div></div>'}).join('');
    qt.innerHTML=qh+qh;qt.querySelectorAll('.q').forEach(function(el,i){if(i>=pulls.length)el.setAttribute('aria-hidden','true')})}

  // Reviews carousel (homepage)
  var main=$('rvMain');
  function slideHTML(r,i,cls){return '<article class="'+cls+'" aria-label="Review '+(i+1)+' of '+reviews.length+'"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><h3>“'+esc(r.title)+'”</h3><div class="txt">'+r.text.map(function(t){return '<p>'+esc(t)+'</p>'}).join('')+'</div><button class="more" type="button">Read Full Review</button><div class="who"><div class="av">'+ini(r.name)+'</div><div><strong>'+esc(r.name)+'</strong><span>'+esc(r.meta)+'</span></div></div></article>'}
  if(main){
    main.innerHTML=reviews.map(function(r,i){return slideHTML(r,i,'slide'+(i===0?' on':''))}).join('');
    main.querySelectorAll('.slide').forEach(function(s){s.setAttribute('aria-roledescription','slide')});
    var cur=0,slides=main.querySelectorAll('.slide');
    if($('rvTot'))$('rvTot').textContent=pad(slides.length);
    var go=function(i){var dir=i<cur?'left':'';cur=(i+slides.length)%slides.length;slides.forEach(function(s,k){s.classList.remove('left');if(k!==cur&&s.classList.contains('on')&&dir)s.classList.add('left');s.classList.toggle('on',k===cur)});$('rvNum').textContent=pad(cur+1)};
    if($('rvPrev'))$('rvPrev').addEventListener('click',function(){go(cur-1)});
    if($('rvNext'))$('rvNext').addEventListener('click',function(){go(cur+1)});
  }
  // Testimonials page: every review, in full
  var all=$('rvAll');
  if(all){all.innerHTML=reviews.map(function(r,i){return slideHTML(r,i,'tm-card rv-up expanded')}).join('')}
  document.addEventListener('click',function(e){var b=e.target.closest('.more');if(!b)return;var sl=b.closest('.slide');if(!sl)return;var x=sl.classList.toggle('expanded');b.textContent=x?'Show Less':'Read Full Review'});
  function markShort(){document.querySelectorAll('.slide').forEach(function(sl){var t=sl.querySelector('.txt');sl.classList.toggle('short',t.scrollHeight<=t.clientHeight+4&&!sl.classList.contains('expanded'))})}
  window.addEventListener('resize',markShort);setTimeout(markShort,50);

  // Nav
  var nav=$('nav'),burger=$('burger');
  if(nav&&burger){
    burger.addEventListener('click',function(){var o=nav.classList.toggle('open');burger.setAttribute('aria-expanded',o);document.body.classList.toggle('menu-open',o)});
    nav.querySelectorAll('.mmenu a').forEach(function(a){a.addEventListener('click',function(){nav.classList.remove('open');burger.setAttribute('aria-expanded',false);document.body.classList.remove('menu-open')})});
    var onScroll=function(){nav.classList.toggle('scrolled',window.scrollY>10)};window.addEventListener('scroll',onScroll,{passive:true});onScroll();
    // Dropdowns: open on hover (CSS) and on keyboard/tap via the toggle button
    nav.querySelectorAll('.has-dd > button').forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();var li=b.parentElement,o=!li.classList.contains('dd-open');nav.querySelectorAll('.has-dd').forEach(function(x){x.classList.remove('dd-open');x.querySelector('button').setAttribute('aria-expanded',false)});li.classList.toggle('dd-open',o);b.setAttribute('aria-expanded',o)})});
    document.addEventListener('click',function(e){if(!e.target.closest('.has-dd'))nav.querySelectorAll('.has-dd').forEach(function(x){x.classList.remove('dd-open')})});
    // Touch screens (tablets in landscape): first tap on a menu label opens its dropdown, second tap follows the link
    if(window.matchMedia('(hover: none)').matches){
      nav.querySelectorAll('.has-dd > a').forEach(function(a){a.addEventListener('click',function(e){var li=a.parentElement;
        if(!li.classList.contains('dd-open')){e.preventDefault();nav.querySelectorAll('.has-dd').forEach(function(x){x.classList.remove('dd-open')});li.classList.add('dd-open');li.querySelector('button').setAttribute('aria-expanded',true)}})});
    }
    document.addEventListener('keydown',function(e){if(e.key==='Escape')nav.querySelectorAll('.has-dd').forEach(function(x){x.classList.remove('dd-open')})});
  }

  // Segmented controls
  function moveInd(group){if(!group)return;var on=group.querySelector('button.on'),ind=group.querySelector('.seg-ind');if(!on||!ind)return;ind.style.width=on.offsetWidth+'px';ind.style.transform='translateX('+on.offsetLeft+'px)'}
  var segs=document.querySelectorAll('[data-seg]');
  segs.forEach(moveInd);window.addEventListener('resize',function(){segs.forEach(moveInd)});
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){segs.forEach(moveInd)});
  var seg=document.querySelector('.seg');
  function showGuide(g){if(!seg)return;
    seg.querySelectorAll('button').forEach(function(b){var o=b.dataset.g===g;b.classList.toggle('on',o);b.setAttribute('aria-selected',o)});
    moveInd(seg);
    document.querySelectorAll('.guide').forEach(function(el){var o=el.id==='g-'+g;if(el.classList.contains('on')&&!o)el.classList.add('out');if(o)el.classList.remove('out');el.classList.toggle('on',o)});
  }
  if(seg)seg.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){showGuide(b.dataset.g)})});
  document.querySelectorAll('[data-guide]').forEach(function(a){a.addEventListener('click',function(){showGuide(a.dataset.guide)})});

  // Interest shortcuts → contact form (same page, or contact.html?interest=…)
  var sel=$('c-int'),msg=$('c-msg');
  var prompts={"Buying":"Tell me a little about what you're looking for and your timeline…","Selling":"Tell me about your property and when you're hoping to sell…","Investing":"What kind of investment are you considering?","Home Evaluation":"Your property address and anything I should know about your home…","Neighbourhood Sold Prices":"Which address or street are you curious about?","Listing Alerts":"Areas, price range, bedrooms and anything else that matters to you…","Buyer's Guide":"Anything you'd like to ask about buying?","Seller's Guide":"Tell me a little about your property if you like.","Something Else":"How can I help?"};
  function setInterest(v){if(!sel)return;sel.value=v;if(msg)msg.placeholder=prompts[v]||prompts["Something Else"]}
  if(sel){sel.addEventListener('change',function(){setInterest(sel.value)});
    var qi=new URLSearchParams(location.search).get('interest');if(qi&&prompts[qi])setInterest(qi)}
  document.querySelectorAll('[data-interest]').forEach(function(el){el.addEventListener('click',function(e){
    if(!sel){if(el.tagName==='BUTTON'){location.href='contact.html?interest='+encodeURIComponent(el.dataset.interest)}return}
    setInterest(el.dataset.interest);
    if(el.tagName==='BUTTON'){e.preventDefault();window.__rvScroll=1;$('contact').scrollIntoView({behavior:'smooth'})}
  })});

  // FAQ
  document.querySelectorAll('.qa > button').forEach(function(b){
    b.addEventListener('click',function(){var q=b.parentElement,o=q.classList.toggle('open');b.setAttribute('aria-expanded',o)});
  });

  // Search → listings (MLS® placeholder until IDX is connected)
  if($('search'))$('search').addEventListener('submit',function(e){e.preventDefault();location.href='recip.html'});

  // Forms: every form with data-form="Subject" sends its labelled fields to Rob
  function fieldsOf(form){var out=[],groups={},order=[];form.querySelectorAll('input,select,textarea').forEach(function(f){
    if(f.type==='submit'||f.type==='button')return;
    var lab=(f.getAttribute('aria-label')||(f.id&&form.querySelector('label[for="'+f.id+'"]')||{}).textContent||'').trim();
    if(f.type==='checkbox'){
      var g=f.name&&f.name.indexOf(': ')>0?f.name.split(': ')[0]:null;
      if(g){if(!(g in groups)){groups[g]=[];order.push([g,out.length]);out.push(null)}if(f.checked)groups[g].push(f.name.split(': ')[1]);return}
      if(lab)out.push([lab,f.checked?'Yes':'No']);return}
    if(lab&&f.value.trim())out.push([lab,f.value.trim()])});
  order.forEach(function(o){out[o[1]]=[o[0],groups[o[0]].join(', ')||'Any']});
  return out.filter(Boolean)}
  document.querySelectorAll('form[data-form]').forEach(function(form){
    form.addEventListener('submit',function(e){e.preventDefault();
      var subject=form.dataset.form+' — robvettese.com',fields=fieldsOf(form),note=form.querySelector('.fmsg');
      var say=function(t){if(note)note.textContent=t};
      if(FORM_ENDPOINT){
        var fd=new FormData();fd.append('_subject',subject);fields.forEach(function(p){fd.append(p[0],p[1])});
        var btn=form.querySelector('[type=submit]');if(btn)btn.disabled=true;say('Sending…');
        fetch(FORM_ENDPOINT,{method:'POST',body:fd,headers:{Accept:'application/json'}}).then(function(r){
          if(!r.ok)throw 0;form.reset();say("Thanks! I'll get back to you personally, usually within one business day.")
        }).catch(function(){say("Sorry, that didn't send. Please call (416) 540-0175 or email "+EMAIL+".")}).then(function(){if(btn)btn.disabled=false});
      }else{
        var body=fields.map(function(p){return p[0]+': '+p[1]}).join('\n');
        location.href='mailto:'+EMAIL+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);
        say("Your email app should open with your message ready to send. If it doesn't, email "+EMAIL+" or call (416) 540-0175.");
      }
    })});

  // Mortgage calculator (Canadian fixed-rate: semi-annual compounding, monthly payments)
  var money=function(n){return '$'+Math.round(n).toLocaleString('en-CA')};
  if($('m-price')){
    var years=25,shown=null,raf,typedPrice=null;
    var tween=function(to){var from=shown==null?to:shown,t0=null;cancelAnimationFrame(raf);
      if(window.matchMedia('(prefers-reduced-motion: reduce)').matches||from===to){shown=to;$('o-pay').textContent=money(to);return}
      (function step(t){if(!t0)t0=t;var k=Math.min(1,(t-t0)/220),e=1-Math.pow(1-k,3);var v=from+(to-from)*e;$('o-pay').textContent=money(v);shown=v;if(k<1)raf=requestAnimationFrame(step)})(performance.now())};
    var calc=function(){
      var price=typedPrice!=null?typedPrice:+$('m-price').value,downPct=+$('m-down').value,rate=+$('m-rate').value/100;
      var down=price*downPct/100,loan=price-down,n=years*12,i=Math.pow(1+rate/2,1/6)-1;
      var pay=i>0?loan*i/(1-Math.pow(1+i,-n)):loan/n;
      if(document.activeElement!==$('m-price-in'))$('m-price-in').value=Math.round(price).toLocaleString('en-CA');$('o-down').textContent=downPct+'%';$('o-rate').textContent=(rate*100).toFixed(2)+'%';
      tween(pay);$('o-downamt').textContent=money(down);$('o-loan').textContent=money(loan);$('o-int').textContent=money(pay*n-loan);
    };
    $('m-price').addEventListener('input',function(){typedPrice=null;calc()});
    $('m-price-in').addEventListener('input',function(){var v=parseInt(this.value.replace(/[^0-9]/g,''),10);if(!v){return}v=Math.min(v,20000000);typedPrice=v;$('m-price').value=Math.max(+$('m-price').min,Math.min(+$('m-price').max,v));calc()});
    $('m-price-in').addEventListener('blur',function(){var v=typedPrice!=null?typedPrice:+$('m-price').value;if(v<50000){v=50000;typedPrice=v}this.value=Math.round(v).toLocaleString('en-CA');calc()});
    $('m-price-in').addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();this.blur()}});
    ['m-down','m-rate'].forEach(function(id){$(id).addEventListener('input',calc)});
    $('amort').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;years=+b.dataset.y;$('amort').querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===b)});moveInd($('amort'));calc()});
    calc();
  }

  // Property tax calculator
  if($('t-mun'))(function(){var mun=$('t-mun'),val=$('t-val'),rate=$('t-rate');
    function num(x){return parseFloat(String(x).replace(/[^0-9.]/g,''))||0}
    function run(){var v=num(val.value),r=num(rate.value);var y=v*r/100;$('t-year').textContent=money(y);$('t-month').textContent=money(y/12);$('t-ruse').textContent=r?r.toFixed(4).replace(/0+$/,'').replace(/\.$/,'')+'%':'—';$('t-src').textContent='Source: '+mun.selectedOptions[0].dataset.src}
    mun.addEventListener('change',function(){if(mun.value){rate.value=mun.value}else{rate.value='';rate.focus()}run()});
    val.addEventListener('input',run);rate.addEventListener('input',function(){run()});
    val.addEventListener('blur',function(){var v=num(val.value);val.value=v?Math.round(v).toLocaleString('en-CA'):''});
    run()})();
  if($('yr'))$('yr').textContent=new Date().getFullYear();

  // Reveal on scroll
  var els=document.querySelectorAll('.rv-up');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:0,rootMargin:'0px 0px 15% 0px'});
    els.forEach(function(el){io.observe(el)});
  } else els.forEach(function(el){el.classList.add('in')});
})();
