# Analytics, Conversion Tracking and Consent Mode v2

> Last reviewed: December 2026 · Main sources: [GA4: consent settings](https://support.google.com/analytics/answer/14275483), [Consent mode updates for the EEA](https://support.google.com/google-ads/answer/13695607), [Tag Manager CSP guide](https://developers.google.com/tag-platform/security/guides/csp)

If you can't measure leads, you can't prove ROI, fix a leaky page or know which channel works. This guide covers the minimum setup for a lead-generation or eCommerce site, done in a way that respects privacy law.

> ⚠️ Not legal advice. Privacy rules differ by country and change often. Confirm your obligations (GDPR, UK GDPR, PECR, CCPA/CPRA, PIPEDA, the Australian Privacy Act) with a qualified advisor.

[← Back to the playbook](../README.md)

---

## 1. Measurement plan first (15 minutes)

- [ ] Write down the 3 to 5 actions that matter: form submit, call click, WhatsApp click, booking, purchase, quote request
- [ ] Name each one the same way everywhere (for example `generate_lead`, `click_call`, `purchase`)
- [ ] Decide which ones count as **key events** (conversions) in GA4 and which are imported into Google Ads
- [ ] Note where each lead lands (inbox, CRM) so you can reconcile analytics numbers with real leads monthly

## 2. Install analytics

- [ ] One tagging method only: Google Tag Manager **or** the Google tag (gtag.js) **or** a CMS plugin. Two methods double-count
- [ ] GA4 property created, data stream added, real-time report shows your own visit
- [ ] Internal traffic (your office IP) filtered out
- [ ] Cross-domain measurement set up if checkout or booking happens on another domain
- [ ] Data retention set to the longest period your privacy policy allows
- [ ] Search Console linked to GA4 so you can see queries next to on-site behavior
- [ ] Privacy-first alternatives (Plausible, Matomo, Fathom) considered if you don't run Google Ads and want a lighter, cookieless setup

## 3. Track conversions

- [ ] Form submits fire **only after a successful submit** (thank-you page view or a success event), not on button click
- [ ] `tel:` and WhatsApp link clicks tracked as events
- [ ] eCommerce: `purchase` event with value, currency and transaction ID (prevents duplicates on refresh)
- [ ] Test every event with GA4 **DebugView** or Tag Assistant before launch
- [ ] UTM tags on every link you control (emails, social posts, Google Business Profile website link, ads that are not auto-tagged)
- [ ] AI assistant referrals visible: create a channel group or exploration that matches `chatgpt.com`, `perplexity.ai`, `copilot.microsoft.com`, `gemini.google.com`, `claude.ai`

## 4. Consent Mode v2 (EEA and UK visitors)

Google added two consent parameters, `ad_user_data` and `ad_personalization`, alongside `ad_storage` and `analytics_storage`. For end users in the EEA, Google says you must collect consent and send these signals to keep using its measurement, ad personalization and remarketing features ([Google](https://support.google.com/analytics/answer/14275483)).

- [ ] A consent banner (CMP) that blocks non-essential tags until the visitor chooses. Google lists certified CMPs; using one is the simplest path
- [ ] Default consent is set **before** any Google tag loads
- [ ] The banner updates consent when the visitor accepts or rejects
- [ ] "Reject" is as easy as "Accept"
- [ ] Verified in Tag Assistant: the consent state shows `denied` before the choice and updates after it

Default state for EEA/UK visitors (place in `<head>` **before** the Google tag or GTM snippet):

```html
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('consent', 'default', {
    'ad_storage': 'denied',
    'ad_user_data': 'denied',
    'ad_personalization': 'denied',
    'analytics_storage': 'denied',
    'wait_for_update': 500,
    'region': ['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IS','IE','IT','LV','LI','LT','LU','MT','NL','NO','PL','PT','RO','SK','SI','ES','SE','GB','CH']
  });
</script>
```

Your CMP then calls `gtag('consent', 'update', {...})` with `'granted'` for the categories the visitor accepts. Most certified CMPs do this for you once Consent Mode is switched on in their settings.

## 5. Legal pages that go with tracking

- [ ] Privacy Policy names the tools you use (analytics, ads, chat, forms), what they collect and how to opt out
- [ ] Cookie Policy or cookie table where required (EEA, UK)
- [ ] Forms that collect personal data link to the Privacy Policy, and marketing opt-ins are unticked by default
- [ ] Policy pages are linked in the footer of every page

## 6. Monthly check

- [ ] Analytics leads vs real leads in the inbox or CRM. A gap above about 20% means tracking or spam problems
- [ ] Top landing pages by conversion rate, not only by traffic
- [ ] Any tracking that broke after a site update (events at zero)

---

**Next:** [Email Deliverability →](../email/email-deliverability.md)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
