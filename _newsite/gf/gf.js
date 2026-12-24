/* CTIKS case study: read-more blocks and carousels (event delegation, so it works whenever the case study is built) */
(function(){
  function go(c,i){var n=+c.dataset.n;i=((i%n)+n)%n;c.dataset.i=i;c.querySelector('.gct').style.setProperty('--i',i);
    c.querySelectorAll('.gcn .d').forEach(function(d,k){d.classList.toggle('on',k===i)})}
  document.addEventListener('click',function(e){
    var t=e.target; if(!t.closest) return;
    var m=t.closest('.gm-b');
    if(m){var g=m.closest('.gmore');g.classList.toggle('open');m.querySelector('span').textContent=g.classList.contains('open')?'Collapse':'Read more';return}
    var b=t.closest('.gcar [data-dir],.gcar [data-go]');
    if(b){var c=b.closest('.gcar');go(c,b.dataset.go!=null?+b.dataset.go:+c.dataset.i+(+b.dataset.dir))}
  });
  var sx=null,sy=0,sc=null;
  document.addEventListener('touchstart',function(e){var t=e.target;if(!t.closest)return;var c=t.closest('.gcar');if(!c||t.closest('.ccmp'))return;sc=c;sx=e.touches[0].clientX;sy=e.touches[0].clientY},{passive:true});
  document.addEventListener('touchend',function(e){if(!sc)return;var dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;
    if(Math.abs(dx)>44&&Math.abs(dx)>Math.abs(dy))go(sc,+sc.dataset.i+(dx<0?1:-1));sc=null},{passive:true});
})();
