(function () {
    'use strict';

    /* Mobile navigation */
    var toggle = document.querySelector('.nav-toggle');
    var nav = document.getElementById('site-nav');
    function setNav(open) {
        if (!toggle || !nav) return;
        nav.classList.toggle('is-open', open);
        document.documentElement.style.overflow = open ? 'hidden' : '';
        toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
        toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    }
    if (toggle && nav) {
        toggle.addEventListener('click', function () { setNav(toggle.getAttribute('aria-expanded') !== 'true'); });
        nav.addEventListener('click', function (e) { if (e.target.closest('a')) setNav(false); });
        document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { setNav(false); toggle.focus(); } });
        window.matchMedia('(min-width: 860px)').addEventListener('change', function (m) { if (m.matches) setNav(false); });
    }

    /* Header border once the page scrolls */
    var header = document.querySelector('.site-header');
    function onScroll() { if (header) header.classList.toggle('is-scrolled', window.scrollY > 4); }
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();

    /* Footer year */
    document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

    /* FAQ: open the question that matches the URL hash, and keep the hash in sync */
    function openFromHash() {
        if (!location.hash) return;
        var target = document.getElementById(location.hash.slice(1));
        if (target && target.tagName === 'DETAILS') { target.open = true; }
    }
    window.addEventListener('hashchange', openFromHash);
    openFromHash();

    /* Contact form: validates, then opens the visitor's email app with the message filled in.
       (This site has no server. To receive messages directly, point the form at a form service.) */
    var form = document.getElementById('contact-form');
    if (form) {
        var TO = form.getAttribute('data-to');
        var status = document.getElementById('form-status');
        var emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        function setError(field, bad) { field.closest('.field').classList.toggle('has-error', bad); field.setAttribute('aria-invalid', bad ? 'true' : 'false'); }

        form.addEventListener('submit', function (e) {
            e.preventDefault();
            var name = form.elements['name'], email = form.elements['email'], message = form.elements['message'];
            var okName = name.value.trim().length > 1;
            var okEmail = emailRe.test(email.value.trim());
            var okMsg = message.value.trim().length > 9;
            setError(name, !okName); setError(email, !okEmail); setError(message, !okMsg);
            status.className = 'form-status'; status.textContent = '';
            if (!(okName && okEmail && okMsg)) {
                var first = form.querySelector('.has-error input, .has-error textarea');
                if (first) first.focus();
                return;
            }
            var subject = 'NETAI enquiry from ' + name.value.trim();
            var body = message.value.trim() + '\n\n-- \n' + name.value.trim() + '\n' + email.value.trim();
            window.location.href = 'mailto:' + TO + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
            status.className = 'form-status is-success';
            status.textContent = 'Your email app should open with your message ready to send. If it doesn\u2019t, email us directly at ' + TO + '.';
        });
        form.querySelectorAll('input, textarea').forEach(function (el) {
            el.addEventListener('input', function () { if (el.closest('.field').classList.contains('has-error')) setError(el, false); });
        });
    }
})();
