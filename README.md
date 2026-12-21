# Inovara website v3 (cleaned version of your progress build)

Static site. CSS is pre-compiled Tailwind, so no build step is needed to host it.
Rebuild CSS after editing any HTML:
  npx tailwindcss@3.4.17 -c tailwind.config.js -i input.css -o assets/css/site.css --minify

## What changed from your upload
- store.html: Tailwind CDN removed (now uses the compiled CSS); the request form sends to /api/contact/ and only
  shows success after the server confirms; consent box, spam trap and accessible modal; inline onclick handlers removed.
- site.js: no longer errors on pages without the homepage menu; one handler for all forms.
- site.css: rebuilt (it was missing about 124 classes used by your new sections).
- Wording made consistent with what is actually built: removed "battle-tested", predictive/churn/dynamic-pricing and
  risk-scoring claims, the "Systems Online v2.6" status (now "Core capabilities / Illustrative"), "Verified" certifications.
- Removed public subscription prices (KES 5,000-15,000/mo), the "50-65% core reuse" badges, and the exact ILCHAMUS price
  (now "From KES 40,000"). Statuses: Pre-launch, In development, Available now.
- "Request Pilot" is now "Request this solution"; "Request Capabilities PDF" is now "Ask a question".
- Store: canonical link added; mobile menu has aria-expanded; services block labelled as services; sitemap and privacy updated.
- Photo resized (127 KB to about 48 KB) with width, height and lazy loading. Backend view accepts phone and store requests.

## Still to do before launch
1. Deploy backend/inovara_contact_view.py at /api/contact/ (same domain) with working email settings; test all three forms.
2. Confirm you may name AMREF, Recon and Convy, and that the wording describes your actual role. Verify the 30% figure.
3. Add a verification link for the ProjectPro certificates, or remove the certificate IDs.
4. Replace the screenshot placeholders (Urvana, Project 1%, ILCHAMUS) with real images.
5. Confirm ILCHAMUS agrees to being shown. Use "Inovara Ltd" only after the company is registered.
6. Decide the location wording (Nairobi and Nakuru on the pages, Nairobi only in the structured data in index.html).
7. Have a Kenyan advocate review privacy.html and terms.html; register with the ODPC.
8. Serve over HTTPS with security headers; submit sitemap.xml to Google Search Console.
