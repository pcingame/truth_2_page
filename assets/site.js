(function(d){d.documentElement.classList.add('js');var h=d.querySelector('header.top'),
els=d.querySelectorAll('.card,.shots figure,.paper,main h2,.steps li,.cast figure,.tier,.try');
els.forEach(function(e){e.classList.add('rv')});
if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')})}else{
var o=new IntersectionObserver(function(a){a.forEach(function(x){if(x.isIntersecting){var e=x.target,i=[].indexOf.call(e.parentNode.children,e);e.style.transitionDelay=Math.min(i,4)*70+'ms';e.classList.add('in');o.unobserve(e)}})},{threshold:.12});
els.forEach(function(e){o.observe(e)})}
addEventListener('scroll',function(){h.classList.toggle('scrolled',scrollY>8)},{passive:true});
var hero=d.querySelector('.hero');if(hero){var l=d.createElement('div');l.className='light';hero.appendChild(l);
hero.addEventListener('pointermove',function(e){var r=hero.getBoundingClientRect();l.style.setProperty('--mx',e.clientX-r.left+'px');l.style.setProperty('--my',e.clientY-r.top+'px')})}
})(document);
