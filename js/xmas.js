/* NETAI Christmas theme: snowfall, live CAD price ticker, falling-coins sign-up section.
   No dependencies. Everything fails soft: if something breaks, the page still works. */
(function () {
    'use strict';
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }

    /* =====================================================================
       1. Snowfall + toggle
       ===================================================================== */
    (function snow() {
        var btn = document.querySelector('.xm-snow-toggle');
        if (!btn) return;
        var on = store('xm-snow') !== 'off' && !reduce;
        var cv = document.createElement('canvas'); cv.className = 'xm-snow'; cv.setAttribute('aria-hidden', 'true');
        document.body.appendChild(cv);
        var ctx = cv.getContext('2d'), flakes = [], W = 0, H = 0, dpr = 1, raf = 0, last = 0;
        function size() {
            dpr = Math.min(window.devicePixelRatio || 1, 2); W = window.innerWidth; H = window.innerHeight;
            cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            var n = Math.round(Math.min(110, Math.max(36, W / 14)));
            while (flakes.length < n) flakes.push(make(true));
            flakes.length = n;
        }
        function make(anywhere) {
            return { x: Math.random() * W, y: anywhere ? Math.random() * H : -10, r: 1 + Math.random() * 2.6,
                vy: 22 + Math.random() * 46, ph: Math.random() * 6.28, sw: 8 + Math.random() * 22, a: 0.45 + Math.random() * 0.5 };
        }
        function frame(t) {
            raf = requestAnimationFrame(frame);
            var dt = Math.min(0.05, (t - last) / 1000 || 0.016); last = t;
            ctx.clearRect(0, 0, W, H);
            for (var i = 0; i < flakes.length; i++) {
                var f = flakes[i];
                f.y += f.vy * dt * (0.6 + f.r / 3); f.ph += dt * 0.9; f.x += Math.sin(f.ph) * f.sw * dt;
                if (f.y > H + 8) { flakes[i] = make(false); flakes[i].x = Math.random() * W; continue; }
                ctx.globalAlpha = f.a; ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, 6.283); ctx.fill();
            }
            ctx.globalAlpha = 1;
        }
        function start() { if (!raf) { last = performance.now(); raf = requestAnimationFrame(frame); } cv.style.display = ''; }
        function stop() { if (raf) cancelAnimationFrame(raf); raf = 0; ctx.clearRect(0, 0, W, H); cv.style.display = 'none'; }
        function set(v) { on = v; btn.setAttribute('aria-pressed', v ? 'true' : 'false'); store('xm-snow', v ? 'on' : 'off'); v ? start() : stop(); }
        size(); window.addEventListener('resize', size);
        document.addEventListener('visibilitychange', function () { if (document.hidden) { if (raf) { cancelAnimationFrame(raf); raf = 0; } } else if (on) start(); });
        btn.addEventListener('click', function () { set(!on); });
        set(on);
    })();

    /* =====================================================================
       2. Live CAD price ticker (CoinGecko, the same source the wallet uses)
       ===================================================================== */
    (function ticker() {
        var root = document.querySelector('[data-xm-ticker]');
        if (!root) return;
        var COINS = [
            { id: 'bitcoin', sym: 'BTC', name: 'Bitcoin', c: '#F7931A' },
            { id: 'ethereum', sym: 'ETH', name: 'Ethereum', c: '#8DA0FF' },
            { id: 'tether', sym: 'USDT', name: 'Tether', c: '#26A17B' },
            { id: 'binancecoin', sym: 'BNB', name: 'BNB', c: '#F3BA2F' }
        ];
        var URL = 'https://api.coingecko.com/api/v3/simple/price?ids=' + COINS.map(function (c) { return c.id; }).join(',') + '&vs_currencies=cad&include_24hr_change=true';
        var section = root.closest('.xm-ticker'), row = root.querySelector('.xm-row');
        function item(c) {
            return '<div class="xm-item is-wait" data-id="' + c.id + '"><span class="coin" style="--c:' + c.c + '">' + c.sym + '</span>' +
                '<div class="xm-name"><strong>' + c.name + '</strong><span>' + c.sym + '</span></div>' +
                '<span class="xm-price">&mdash;</span><span class="xm-chg">&mdash;</span></div>';
        }
        var one = COINS.map(item).join('');
        row.innerHTML = '<div class="xm-set" style="display:flex">' + one + '</div><div class="xm-set" style="display:flex" aria-hidden="true">' + one + '</div>';
        section.hidden = false;

        function money(n) {
            return 'CA$' + n.toLocaleString('en-CA', { minimumFractionDigits: 2, maximumFractionDigits: n < 10 ? 4 : 2 });
        }
        function paint(data) {
            COINS.forEach(function (c) {
                var d = data && data[c.id]; if (!d || typeof d.cad !== 'number') return;
                var ch = typeof d.cad_24h_change === 'number' ? d.cad_24h_change : null;
                row.querySelectorAll('[data-id="' + c.id + '"]').forEach(function (el) {
                    el.classList.remove('is-wait');
                    el.querySelector('.xm-price').textContent = money(d.cad);
                    var chg = el.querySelector('.xm-chg');
                    if (ch === null) { chg.textContent = '—'; chg.className = 'xm-chg'; return; }
                    chg.textContent = (ch >= 0 ? '▲ ' : '▼ ') + Math.abs(ch).toFixed(2) + '%';
                    chg.className = 'xm-chg ' + (ch >= 0 ? 'up' : 'down');
                });
            });
            section.classList.remove('is-off');
        }
        function load() {
            if (document.hidden) return;
            var ctrl = window.AbortController ? new AbortController() : null;
            var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 9000);
            fetch(URL, { cache: 'no-store', signal: ctrl ? ctrl.signal : undefined })
                .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
                .then(function (data) { clearTimeout(timer); paint(data); store('xm-px', JSON.stringify({ t: Date.now(), d: data })); })
                .catch(function () { clearTimeout(timer); section.classList.add('is-off'); });
        }
        /* Show a very recent cached quote instantly (under 10 minutes old); never anything older */
        try { var c = JSON.parse(store('xm-px') || 'null'); if (c && Date.now() - c.t < 600000) paint(c.d); } catch (e) {}
        load(); setInterval(load, 60000);
        document.addEventListener('visibilitychange', function () { if (!document.hidden) load(); });
    })();

    /* =====================================================================
       3. Falling coins that pile up behind the sign-up button
       ===================================================================== */
    (function drop() {
        var sec = document.querySelector('.xm-drop'); if (!sec) return;
        var cv = sec.querySelector('canvas'), ctx = cv.getContext('2d');
        var TYPES = [
            { t: 'BTC', a: '#FFB347', b: '#F7931A', k: '#7a4300' }, { t: 'ETH', a: '#B7C4FF', b: '#6F86F2', k: '#1d2a7a' },
            { t: 'USDT', a: '#59E0AE', b: '#1F9B73', k: '#06382a' }, { t: 'BNB', a: '#FFE27A', b: '#E5A91A', k: '#5a3d00' },
            { t: 'CA$', a: '#FF7385', b: '#D62839', k: '#fff' }
        ];
        var W = 0, H = 0, dpr = 1, coins = [], raf = 0, last = 0, still = 0, playing = false, ptr = { x: -999, y: -999, px: -999, py: -999 };
        function size() {
            var r = sec.getBoundingClientRect(); dpr = Math.min(window.devicePixelRatio || 1, 2);
            W = Math.round(r.width); H = Math.round(r.height);
            cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            coins.forEach(function (c) { c.x = Math.min(W - c.r, Math.max(c.r, c.x)); c.y = Math.min(H - c.r, c.y); });
            if (!raf && coins.length) draw();
        }
        function build() {
            var n = Math.round(Math.min(72, Math.max(34, W / 20))), rBase = W < 600 ? 22 : 30;
            coins = [];
            for (var i = 0; i < n; i++) {
                var ty = TYPES[i % TYPES.length], r = rBase * (0.85 + Math.random() * 0.35);
                coins.push({ x: r + Math.random() * (W - 2 * r), y: -r - Math.random() * 900 - i * 14, vx: (Math.random() - 0.5) * 60, vy: 0, r: r, a: Math.random() * 6.28, w: (Math.random() - 0.5) * 4, ty: ty });
            }
        }
        function step(dt) {
            var G = 1900, e = 0.34, i, j, c, d;
            for (i = 0; i < coins.length; i++) {
                c = coins[i]; c.vy += G * dt; c.x += c.vx * dt; c.y += c.vy * dt; c.a += c.w * dt;
                if (c.x < c.r) { c.x = c.r; c.vx = -c.vx * e; } else if (c.x > W - c.r) { c.x = W - c.r; c.vx = -c.vx * e; }
                if (c.y > H - c.r) { c.y = H - c.r; c.vy = -c.vy * e; c.vx *= 0.985; c.w = c.vx / c.r; if (Math.abs(c.vy) < 30) c.vy = 0; }
                /* pointer shoves nearby coins */
                var dx = c.x - ptr.x, dy = c.y - ptr.y, dd = dx * dx + dy * dy, R = c.r + 46;
                if (dd < R * R && dd > 1) { var m = Math.sqrt(dd), s = Math.min(900, (Math.abs(ptr.x - ptr.px) + Math.abs(ptr.y - ptr.py)) * 22 + 120); c.vx += dx / m * s * dt * 4; c.vy += dy / m * s * dt * 4 - 40; still = 0; }
            }
            for (var it = 0; it < 3; it++) {
                for (i = 0; i < coins.length; i++) for (j = i + 1; j < coins.length; j++) {
                    var a = coins[i], b = coins[j], ox = b.x - a.x, oy = b.y - a.y, md = a.r + b.r;
                    if (ox > md || ox < -md || oy > md || oy < -md) continue;
                    d = Math.sqrt(ox * ox + oy * oy); if (d >= md || d === 0) continue;
                    var nx = ox / d, ny = oy / d, ov = (md - d) / 2;
                    a.x -= nx * ov; a.y -= ny * ov; b.x += nx * ov; b.y += ny * ov;
                    var rv = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny;
                    if (rv < 0) { var jn = -(1 + e) * rv / 2; a.vx -= jn * nx; a.vy -= jn * ny; b.vx += jn * nx; b.vy += jn * ny; var tx = -ny, ty = nx, tv = (b.vx - a.vx) * tx + (b.vy - a.vy) * ty; a.vx += tv * 0.02 * tx; a.vy += tv * 0.02 * ty; b.vx -= tv * 0.02 * tx; b.vy -= tv * 0.02 * ty; a.w += tv * 0.002; b.w += tv * 0.002; }
                }
            }
            var maxv = 0; for (i = 0; i < coins.length; i++) { c = coins[i]; c.w *= 0.995; var v = Math.abs(c.vx) + Math.abs(c.vy); if (c.y > 0 && v > maxv) maxv = v; }
            return maxv;
        }
        function coin(c) {
            ctx.save(); ctx.translate(c.x, c.y); ctx.rotate(c.a);
            var g = ctx.createRadialGradient(-c.r * .35, -c.r * .4, c.r * .1, 0, 0, c.r);
            g.addColorStop(0, c.ty.a); g.addColorStop(1, c.ty.b);
            ctx.beginPath(); ctx.arc(0, 0, c.r, 0, 6.283); ctx.fillStyle = g; ctx.fill();
            ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(0,0,0,.28)'; ctx.stroke();
            ctx.beginPath(); ctx.arc(0, 0, c.r * .78, 0, 6.283); ctx.lineWidth = 1.5; ctx.strokeStyle = 'rgba(255,255,255,.4)'; ctx.stroke();
            ctx.fillStyle = c.ty.k; ctx.font = '800 ' + Math.round(c.r * (c.ty.t.length > 3 ? .5 : .62)) + 'px Inter, system-ui, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(c.ty.t, 0, 1);
            ctx.restore();
        }
        function draw() { ctx.clearRect(0, 0, W, H); for (var i = 0; i < coins.length; i++) coin(coins[i]); }
        function frame(t) {
            raf = requestAnimationFrame(frame);
            var dt = Math.min(0.033, (t - last) / 1000 || 0.016); last = t;
            var mv = 0; for (var k = 0; k < 2; k++) mv = step(dt / 2);
            ptr.px = ptr.x; ptr.py = ptr.y; draw();
            still = mv < 14 ? still + dt : 0;
            if (still > 1.2) { cancelAnimationFrame(raf); raf = 0; }
        }
        function wake() { still = 0; if (!raf && playing) { last = performance.now(); raf = requestAnimationFrame(frame); } }
        function begin() {
            size(); build();
            if (reduce) { for (var i = 0; i < 360; i++) step(1 / 60); draw(); return; }
            playing = true; wake();
        }
        var seen = false;
        if ('IntersectionObserver' in window) {
            new IntersectionObserver(function (es) {
                es.forEach(function (e) {
                    if (e.isIntersecting && e.intersectionRatio > 0.3) { if (!seen) { seen = true; begin(); } }
                    else if (!e.isIntersecting && seen && !reduce) { seen = false; if (raf) cancelAnimationFrame(raf); raf = 0; playing = false; }
                });
            }, { threshold: [0, 0.3] }).observe(sec);
        } else { begin(); }
        window.addEventListener('resize', function () { size(); wake(); });
        window.addEventListener('pointermove', function (e) {
            var r = sec.getBoundingClientRect(); ptr.x = e.clientX - r.left; ptr.y = e.clientY - r.top;
            if (ptr.x > 0 && ptr.x < W && ptr.y > 0 && ptr.y < H) wake();
        }, { passive: true });
        window.addEventListener('scroll', function () { ptr.x = ptr.y = -999; }, { passive: true });
    })();
})();
