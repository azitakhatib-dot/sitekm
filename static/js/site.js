(function () {
  var root = document.documentElement;
  root.classList.add('js');

  // لودر با درصد فارسی
  var loader = document.getElementById('siteLoader'), pct = document.getElementById('loaderPercent'), fa = '۰۱۲۳۴۵۶۷۸۹';
  function toFa(n) { return String(n).replace(/\d/g, function (d) { return fa[d]; }); }
  if (loader && !root.classList.contains('intro-seen')) {
    var n = 0, t = setInterval(function () {
      n += 4;
      if (n >= 100) { n = 100; clearInterval(t); setTimeout(function () { loader.classList.add('done'); }, 250); }
      if (pct) pct.textContent = toFa(n);
    }, 50);
  }

  var bar = document.getElementById('pageProgress'), header = document.getElementById('siteHeader'), burger = document.getElementById('mobileMenu');
  if (burger && header) burger.addEventListener('click', function () { header.classList.toggle('nav-open'); });

  // ظاهر شدن آرام
  var items = [].slice.call(document.querySelectorAll('[data-reveal]'));
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { threshold: .12 });
    items.forEach(function (el) { io.observe(el); });
  } else items.forEach(function (el) { el.classList.add('is-in'); });

  // نور موس روی کارت‌های دسته
  [].slice.call(document.querySelectorAll('.category-feature')).forEach(function (c) {
    c.addEventListener('pointermove', function (e) {
      var r = c.getBoundingClientRect();
      c.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      c.style.setProperty('--my', (e.clientY - r.top) + 'px');
    });
  });

  // کامی: راهنمای اسکرولی در همه صفحه‌ها
  var steps = [
    ['.hero-scene', 'سلام! من «کامی»ام، راهنمای تو توی کامیون‌کده. بیا پایین تا قطعه‌ها رو نشونت بدم.', -35],
    ['.manifesto', 'ما قطعه رو فقط از روی اسمش نمی‌فروشیم. مشخصاتش رو ببین، بعد انتخاب کن.', -60],
    ['.category-section', 'موتور، ترمز، فیلتر و روغن، برقی؛ از هر کدوم که کار داری شروع کن.', -20],
    ['.products-section', 'این‌ها قطعات منتخب فروشگاهه. روی هر کدوم بزنی، جزئیاتش رو می‌بینی.', -75],
    ['.statement-banner', 'قطعه‌ی بعدی رو پیدا کن و راه بیفت. جاده منتظره!', -45],
    ['.category-page-grid', 'یه دسته رو انتخاب کن تا قطعه‌هاش رو ببینی.', -40],
    ['.product-grid', 'قیمت و اسم هر قطعه همین‌جاست. برای جزئیات روی کارتش بزن.', -55],
    ['.detail-wrap', 'تعداد رو بنویس و بزن «افزودن به سبد خرید». همین‌قدر ساده.', -30],
    ['.detail-note', 'جزئیات رو بررسی کن و با اطمینان انتخاب کن.', -65],
    ['.cart-page', 'سبدت رو یه بار دیگه چک کن، بعد سفارش رو ثبت کن.', -40],
    ['.checkout-container', 'آدرس و اطلاعات گیرنده رو درست بنویس که بار به مقصد برسه.', -50],
    ['.account-card', 'فقط چند تا اطلاعات ساده بده، بعدش خودت صاحب‌خونه‌ای.', -35],
    ['.login-required-stage', 'اول باید وارد حساب بشی. من همین‌جا منتظرم.', -45],
    ['.site-footer', 'ممنون که سر زدی. قدرت در جزئیات است!', -25]
  ].map(function (s) { return { el: document.querySelector(s[0]), msg: s[1], ang: s[2] }; })
   .filter(function (s) { return s.el; });

  var kami = document.createElement('div');
  kami.id = 'kami';
  kami.setAttribute('aria-hidden', 'true');
  kami.innerHTML =
    '<div id="kamiSay"></div><svg viewBox="0 0 130 160" xmlns="http://www.w3.org/2000/svg">' +
    '<line x1="65" y1="2" x2="65" y2="14" stroke="#ff5b14" stroke-width="3"/><circle cx="65" cy="3" r="4" fill="#ff5b14"/>' +
    '<rect x="36" y="76" width="58" height="46" rx="18" fill="#171e27"/>' +
    '<circle id="kamiLight" cx="65" cy="99" r="7" fill="#ff5b14"/>' +
    '<rect x="12" y="84" width="26" height="12" rx="6" fill="#f2f5f8"/>' +
    '<rect x="28" y="22" width="74" height="58" rx="26" fill="#f2f5f8"/>' +
    '<path d="M32 32a33 26 0 0 1 66 0z" fill="#ff5b14"/><rect x="28" y="30" width="74" height="6" rx="3" fill="#e84a05"/>' +
    '<rect x="38" y="42" width="54" height="26" rx="13" fill="#0d1116"/>' +
    '<g id="kamiEye" fill="#ff9a52"><rect x="48" y="49" width="10" height="12" rx="5"/><rect x="72" y="49" width="10" height="12" rx="5"/></g>' +
    '<g id="kamiArm"><rect x="90" y="84" width="30" height="12" rx="6" fill="#f2f5f8"/><circle cx="122" cy="90" r="7" fill="#ff5b14"/></g>' +
    '<circle class="kw" cx="46" cy="138" r="14" fill="#0d1116" stroke="#f2f5f8" stroke-width="3"/><path class="kw" d="M46 128v20M36 138h20" stroke="#ff5b14" stroke-width="3"/>' +
    '<circle class="kw" cx="84" cy="138" r="14" fill="#0d1116" stroke="#f2f5f8" stroke-width="3"/><path class="kw" d="M84 128v20M74 138h20" stroke="#ff5b14" stroke-width="3"/>' +
    '</svg>';
  document.body.appendChild(kami);

  var say = document.getElementById('kamiSay'), arm = document.getElementById('kamiArm'), wheels = [].slice.call(kami.querySelectorAll('.kw')), cur = -1;
  function pick() {
    var line = innerHeight * .55, best = -1;
    for (var i = 0; i < steps.length; i++) {
      var r = steps[i].el.getBoundingClientRect();
      if (r.top < line && r.bottom > 0) best = i;
    }
    if (best === -1 && steps.length) best = 0;
    if (best !== cur && best > -1) {
      cur = best;
      say.classList.add('sw');
      setTimeout(function () { say.textContent = steps[best].msg; say.classList.remove('sw'); }, 200);
      arm.style.setProperty('--ang', steps[best].ang + 'deg');
    }
  }
  var tick = false;
  function onScroll() {
    if (tick) return;
    tick = true;
    requestAnimationFrame(function () {
      var h = root.scrollHeight - innerHeight;
      if (bar) bar.style.width = (h > 0 ? scrollY / h * 100 : 0) + '%';
      wheels.forEach(function (w) { w.style.transform = 'rotate(' + (scrollY * .5) + 'deg)'; });
      pick();
      tick = false;
    });
  }
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll);
  if (steps.length) pick(); else kami.remove();
  onScroll();
})();