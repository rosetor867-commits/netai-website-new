# Facebook Pixel Setup

## Central Configuration

All Facebook Pixel tracking is managed through a **single file**: `js/pixel.js`

This file is automatically loaded on **every page** of the website, so you only need to update the pixel code in one place.

---

## How to Update the Pixel ID

1. Open `js/pixel.js`
2. Find this line near the top:
   ```javascript
   const pixelId = '29205393119132477';
   ```
3. Replace the ID with your new Facebook Pixel ID
4. Save the file
5. Done! All pages will use the new pixel ID automatically.

---

## What's Tracked Automatically

### Standard Events
- **PageView**: Tracked on every page load automatically

### Custom Events (Button Clicks)
- **Lead Event**: Triggered when users click any "Open Wallet" button
- **CompleteRegistration Event**: Triggered when users click "Sign Up" buttons

---

## How to Add More Tracking Events

Open `js/pixel.js` and scroll to the "ADD CUSTOM EVENTS BELOW" section.

### Example: Track Contact Form Submissions
```javascript
document.querySelector('form').addEventListener('submit', function(e) {
    fbq('track', 'Contact', {
        content_name: 'Contact Form',
        content_category: 'Engagement'
    });
});
```

### Example: Track Specific Link Clicks
```javascript
document.addEventListener('click', function(e) {
    if (e.target.closest('a[href*="features.html"]')) {
        fbq('track', 'ViewContent', {
            content_name: 'Features Page',
            content_category: 'Navigation'
        });
    }
});
```

---

## Standard Facebook Events Reference

| Event | When to Use |
|-------|-------------|
| `PageView` | Automatic page loads |
| `Lead` | User shows interest (e.g., clicks wallet button) |
| `CompleteRegistration` | User signs up |
| `AddToCart` | User adds item to cart |
| `InitiateCheckout` | User begins checkout |
| `Purchase` | User completes purchase |
| `ViewContent` | User views important content |
| `Contact` | User submits contact form |

---

## Files Modified

All 9 HTML pages now include the pixel script:
- `index.html`
- `aboutus.html`
- `contact.html`
- `faq.html`
- `features.html`
- `help.html`
- `privacy.html`
- `security.html`
- `terms.html`

Each page loads `js/pixel.js` automatically at the bottom, right before `js/site.js`.

---

## Testing

1. Open your website in a browser
2. Install [Facebook Pixel Helper](https://chrome.google.com/webstore/detail/facebook-pixel-helper/fdgfkebogiimcoedlicjlajpkdmockpc) Chrome extension
3. Visit any page on your site
4. The extension icon should turn blue and show your pixel ID
5. Click on the extension to see which events are firing

---

## Important Notes

- **No need to edit HTML files**: Just update `js/pixel.js`
- **Custom events are optional**: The basic PageView tracking works automatically
- **Privacy**: Make sure to update your privacy policy to mention Facebook Pixel tracking
- **Testing Mode**: Facebook has a Test Events feature in Events Manager to test before going live
