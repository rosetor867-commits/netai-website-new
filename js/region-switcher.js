// Region Switcher - CA/US Toggle
// Dynamically switches currency and regional content

(function() {
    'use strict';
    
    // Default region
    const DEFAULT_REGION = 'ca';
    
    // Get saved region or use default
    let currentRegion = localStorage.getItem('netai_region') || DEFAULT_REGION;
    
    // Region data
    const regions = {
        ca: {
            name: 'Canada',
            flag: '🇨🇦',
            currency: 'CA$',
            currencySymbol: 'CA$',
            footer: 'Made in Canada',
            minAmount: '10',
            logoSrc: 'img/logo-ca.png',
            logoEmoji: '🇨🇦',
            accentColor: '#FF6FA5', // Pink accent for Canada
            gradientStart: '#18214A',
            gradientEnd: '#0A0D18'
        },
        us: {
            name: 'USA',
            flag: '🇺🇸',
            currency: 'US$',
            currencySymbol: '$',
            footer: 'Available in USA',
            minAmount: '10',
            logoSrc: 'img/logo-us.png',
            logoEmoji: '🇺🇸',
            accentColor: '#4F6AFF', // Blue accent for USA
            gradientStart: '#1A2347',
            gradientEnd: '#0D1020'
        }
    };
    
    // Initialize on page load
    function init() {
        createToggleButton();
        applyRegion(currentRegion);
    }
    
    // Create the toggle button
    function createToggleButton() {
        const header = document.querySelector('.site-header .header-inner');
        if (!header) return;
        
        const toggleHTML = `
            <div class="region-switcher" id="region-switcher">
                <button type="button" class="region-toggle" id="region-toggle" aria-label="Switch region">
                    <span class="region-flag" id="region-flag">${regions[currentRegion].flag}</span>
                    <span class="region-name" id="region-name">${regions[currentRegion].name}</span>
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
                </button>
                <div class="region-dropdown" id="region-dropdown">
                    <button type="button" class="region-option" data-region="ca">
                        <span class="region-flag">🇨🇦</span>
                        <span>Canada</span>
                    </button>
                    <button type="button" class="region-option" data-region="us">
                        <span class="region-flag">🇺🇸</span>
                        <span>USA</span>
                    </button>
                </div>
            </div>
        `;
        
        // Insert before nav toggle button (mobile menu)
        const navToggle = header.querySelector('.nav-toggle');
        if (navToggle) {
            navToggle.insertAdjacentHTML('beforebegin', toggleHTML);
        }
        
        // Add event listeners
        const toggleBtn = document.getElementById('region-toggle');
        const dropdown = document.getElementById('region-dropdown');
        const options = document.querySelectorAll('.region-option');
        
        toggleBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            dropdown.classList.toggle('active');
        });
        
        options.forEach(option => {
            option.addEventListener('click', () => {
                const region = option.dataset.region;
                switchRegion(region);
                dropdown.classList.remove('active');
            });
        });
        
        // Close dropdown when clicking outside
        document.addEventListener('click', (e) => {
            if (!e.target.closest('#region-switcher')) {
                dropdown.classList.remove('active');
            }
        });
    }
    
    // Switch region
    function switchRegion(region) {
        if (region === currentRegion) return;
        
        currentRegion = region;
        localStorage.setItem('netai_region', region);
        
        // Update toggle button
        document.getElementById('region-flag').textContent = regions[region].flag;
        document.getElementById('region-name').textContent = regions[region].name;
        
        // Apply region changes
        applyRegion(region);
    }
    
    // Apply region-specific content
    function applyRegion(region) {
        const data = regions[region];
        
        // Update all currency symbols
        document.querySelectorAll('[data-currency]').forEach(el => {
            const amount = el.dataset.currency;
            el.textContent = data.currencySymbol + amount;
        });
        
        // Update "Made in" footer text
        document.querySelectorAll('[data-region-footer]').forEach(el => {
            el.textContent = data.footer;
        });
        
        // Update minimum amount references (CA$10 / US$10)
        document.querySelectorAll('[data-min-amount]').forEach(el => {
            el.textContent = data.currencySymbol + data.minAmount;
        });
        
        // Update inline currency in paragraphs (CA$ -> US$ or vice versa)
        updateInlineCurrency(region);
        
        // Apply region-specific theming (only on index page)
        if (window.location.pathname.endsWith('index.html') || window.location.pathname === '/') {
            applyRegionTheming(region);
        }
    }
    
    // Apply region-specific theming
    function applyRegionTheming(region) {
        const data = regions[region];
        
        // Update logo accent color in SVG
        const accentCircle = document.querySelector('.brand-mark circle[data-region-accent]');
        if (accentCircle) {
            accentCircle.setAttribute('fill', data.accentColor);
        }
        
        // Update CSS custom properties for theming
        document.documentElement.style.setProperty('--region-accent', data.accentColor);
        document.documentElement.style.setProperty('--region-gradient-start', data.gradientStart);
        document.documentElement.style.setProperty('--region-gradient-end', data.gradientEnd);
        
        // Add region class to body
        document.body.classList.remove('region-ca', 'region-us');
        document.body.classList.add(`region-${region}`);
        
        // Update logo with flag emoji
        const brandNameEl = document.querySelector('.site-header .brand-name');
        if (brandNameEl) {
            const currentText = brandNameEl.textContent.replace(/🇨🇦|🇺🇸/g, '').trim();
            brandNameEl.textContent = `${data.logoEmoji} ${currentText}`;
        }
    }
    
    // Update inline currency mentions in text
    function updateInlineCurrency(region) {
        const data = regions[region];
        const walker = document.createTreeWalker(
            document.body,
            NodeFilter.SHOW_TEXT,
            null,
            false
        );
        
        const nodes = [];
        while (walker.nextNode()) {
            const node = walker.currentNode;
            // Skip script/style tags and already processed nodes
            if (node.parentElement.tagName !== 'SCRIPT' && 
                node.parentElement.tagName !== 'STYLE' &&
                !node.parentElement.hasAttribute('data-region-processed')) {
                nodes.push(node);
            }
        }
        
        nodes.forEach(node => {
            if (/CA\$|US\$|\$CAD|\$USD/.test(node.textContent)) {
                // Replace CA$ with current currency
                let newText = node.textContent
                    .replace(/CA\$(\d+)/g, data.currencySymbol + '$1')
                    .replace(/US\$(\d+)/g, data.currencySymbol + '$1')
                    .replace(/\$(\d+)\s*CAD/g, data.currencySymbol + '$1')
                    .replace(/\$(\d+)\s*USD/g, data.currencySymbol + '$1');
                
                // For generic CA$ or US$ without numbers
                newText = newText
                    .replace(/\bCA\$/g, data.currency)
                    .replace(/\bUS\$/g, data.currency);
                
                node.textContent = newText;
            }
        });
    }
    
    // Run on DOM ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }
    
})();
