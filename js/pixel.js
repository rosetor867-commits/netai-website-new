// Facebook Pixel Configuration
// Update the pixel ID here and it will apply to all pages automatically

(function() {
    'use strict';
    
    // ============================================
    // PASTE YOUR FACEBOOK PIXEL CODE BELOW
    // ============================================
    
    // Facebook Pixel ID
    const pixelId = '29205393119132477';
    
    // Facebook Pixel Base Code
    !function(f,b,e,v,n,t,s)
    {if(f.fbq)return;n=f.fbq=function(){n.callMethod?
    n.callMethod.apply(n,arguments):n.queue.push(arguments)};
    if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
    n.queue=[];t=b.createElement(e);t.async=!0;
    t.src=v;s=b.getElementsByTagName(e)[0];
    s.parentNode.insertBefore(t,s)}(window, document,'script',
    'https://connect.facebook.net/en_US/fbevents.js');
    
    // Initialize with your pixel ID
    fbq('init', pixelId);
    
    // Track PageView
    fbq('track', 'PageView');
    
    // Add noscript fallback image
    var noscript = document.createElement('noscript');
    var img = document.createElement('img');
    img.height = 1;
    img.width = 1;
    img.style.display = 'none';
    img.src = 'https://www.facebook.com/tr?id=' + pixelId + '&ev=PageView&noscript=1';
    noscript.appendChild(img);
    document.body.appendChild(noscript);
    
    // ============================================
    // ADD CUSTOM EVENTS BELOW (OPTIONAL)
    // ============================================
    
    // Example: Track button clicks to wallet
    document.addEventListener('click', function(e) {
        // Track "Open Wallet" button clicks
        if (e.target.closest('a[href*="wallet.netainetwork.net"]')) {
            fbq('track', 'Lead', {
                content_name: 'Wallet Button Click',
                content_category: 'Engagement'
            });
        }
        
        // Track "Sign Up" button clicks
        if (e.target.closest('a[href*="/auth/register"]')) {
            fbq('track', 'CompleteRegistration', {
                content_name: 'Sign Up Button',
                status: 'initiated'
            });
        }
    });
    
})();
