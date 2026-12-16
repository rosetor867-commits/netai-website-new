# Region Switcher - Canada/USA Implementation

## ✅ What Was Implemented

### Toggle Button (Top Right)
- 🇨🇦 Canada / 🇺🇸 USA flag dropdown
- Appears next to "Open wallet" button
- Mobile-responsive (shows flag only on small screens)
- Remembers user's choice in localStorage

### Dynamic Content Switching

**Currency Changes:**
- CA$ ↔ US$ (automatic conversion in all text)
- All prices update dynamically
- Examples:
  - CA$10 → US$10
  - CA$12,480.32 → US$12,480.32

**Footer Changes:**
- Canada: "Made in Canada"
- USA: "Available in USA"

**What Stays the Same:**
- Logo (unchanged)
- Phone number: +1 (825) 564-9939
- All text content
- Design and layout

## 📁 Files Created

1. `js/region-switcher.js` - Main JavaScript logic
2. `css/region-switcher.css` - Styling for toggle button

## 🔧 Files Modified

**All 9 HTML pages updated:**
- index.html
- aboutus.html
- contact.html
- faq.html
- features.html
- help.html
- privacy.html
- security.html
- terms.html

**Changes made to each:**
- Added `<link>` to region-switcher.css
- Added `<script>` for region-switcher.js
- Wrapped "Made in Canada" in `<span data-region-footer>`

## 🎯 How It Works

1. **User clicks flag dropdown** in top-right
2. **Selects Canada or USA**
3. **JavaScript instantly updates:**
   - All CA$ → US$ (or vice versa)
   - Footer text changes
   - Preference saved to localStorage
4. **Next visit:** Site remembers their choice

## 💡 Technical Details

- **Default Region:** Canada (CA$)
- **Storage:** localStorage key `netai_region`
- **Currency Format:**
  - Canada: CA$10, CA$12,480.32
  - USA: $10, $12,480.32
- **No page reloads** - instant switching
- **SEO-friendly** - no duplicate pages

## 🧪 Testing

Open any page and:
1. Look for 🇨🇦 Canada button top-right
2. Click it and select 🇺🇸 USA
3. Watch all CA$ change to $
4. Footer changes to "Available in USA"
5. Refresh page - choice is remembered

## 🔄 To Add More Regions Later

Edit `js/region-switcher.js` and add to the `regions` object:

```javascript
uk: {
    name: 'UK',
    flag: '🇬🇧',
    currency: '£',
    currencySymbol: '£',
    footer: 'Available in UK',
    minAmount: '8'
}
```

Then add HTML option in `createToggleButton()` function.

## 📝 Notes

- Currency amounts stay the same (US$10 = CA$10 for simplicity)
- Real exchange rate conversion can be added later
- All text content remains identical between regions
- Phone number stays Canadian for now (can be changed per region later)
