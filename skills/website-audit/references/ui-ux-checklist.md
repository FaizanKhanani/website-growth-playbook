# UI/UX Design Checklist

> Last reviewed: December 2026 · Based on widely used usability principles, including [Nielsen Norman Group's 10 usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) and the [WCAG 2.2](https://www.w3.org/TR/WCAG22/) standard

Use this when designing a new site or app, or when reviewing an existing one before launch.

[← Back to the playbook](../README.md)

---

## 1. Clarity (the 5-second test)

Show the page to someone for 5 seconds. Can they answer these?

- [ ] What does this company or product do?
- [ ] Who is it for?
- [ ] What should I do next?

If not, rewrite the hero headline and primary call to action before you change anything else.

## 2. Visual hierarchy

- [ ] One clear focal point per screen. The most important element is the most visually dominant
- [ ] One **primary** button style per screen. Secondary actions look clearly secondary
- [ ] Size, weight, color and spacing guide the eye in a logical order
- [ ] Related items are grouped. Unrelated items have more space between them

## 3. Typography

- [ ] Body text is at least 16 px on mobile
- [ ] Line length is roughly 45 to 75 characters for comfortable reading
- [ ] Line height is about 1.4 to 1.6 for body text
- [ ] 2 font families maximum. A consistent type scale (for example 1.25 ratio) for headings
- [ ] Text has enough contrast with its background (4.5:1 for normal text). See the [accessibility checklist](accessibility-checklist.md)

## 4. Color

- [ ] A defined palette: primary, secondary, neutrals, plus success, warning and error colors
- [ ] Color is never the only way to show meaning (add icons, labels or patterns)
- [ ] Links look like links and are consistent across the site
- [ ] Brand colors are tested for contrast before they are used for text or buttons

## 5. Layout and spacing

- [ ] A consistent spacing scale (for example 4, 8, 16, 24, 32, 48, 64 px)
- [ ] A grid is used consistently across pages
- [ ] Enough white space. Crowded layouts feel cheaper and are harder to scan
- [ ] Content aligns to clear edges

## 6. Navigation

- [ ] Main navigation has 7 items or fewer where possible
- [ ] Labels use words customers use, not internal jargon
- [ ] The current page is clearly indicated
- [ ] Logo links to the homepage
- [ ] Search is available on content-heavy or eCommerce sites
- [ ] The footer contains contact info, key pages, legal links and social links

## 7. Mobile first

- [ ] Designed for the smallest screen first, then expanded
- [ ] Tap targets are at least 24 × 24 CSS px (WCAG 2.2 minimum). 44 × 44 px is a comfortable target for primary actions
- [ ] The primary action is reachable with a thumb
- [ ] No horizontal scrolling
- [ ] Forms use the correct input types (`email`, `tel`, `number`) to show the right keyboard
- [ ] Pop-ups don't cover content on mobile. Google treats intrusive interstitials as a poor page experience

## 8. Forms

- [ ] Ask only for what you truly need. Every extra field reduces completion
- [ ] Every field has a visible label. Placeholders are not labels
- [ ] Errors appear next to the field, explain what is wrong and how to fix it
- [ ] Input is not cleared when there is an error
- [ ] Clear success message after submission
- [ ] Autocomplete attributes are set (`autocomplete="email"`, `"name"`, `"tel"`)

## 9. Feedback and states

Every interactive element has designed states:

- [ ] Default, hover, focus, active and disabled
- [ ] Loading states for anything that takes more than about 1 second
- [ ] Empty states that explain what to do next
- [ ] Error states that help the user recover
- [ ] Success confirmations

## 10. Consistency

- [ ] A design system or component library (buttons, inputs, cards, modals) used everywhere
- [ ] The same action looks and behaves the same way on every page
- [ ] Icons come from one set, in one style
- [ ] Follow platform conventions (cart top right, logo top left) unless you have a strong reason not to

## 11. Trust

- [ ] Real photos of real people and work, not generic stock
- [ ] Testimonials with full names, photos or company names (with permission)
- [ ] Clear pricing, or a clear explanation of how pricing works
- [ ] Contact details, physical address and company info are easy to find
- [ ] Privacy policy and terms pages
- [ ] Security indicators near payment forms

## 12. Handoff to developers

- [ ] Designs for mobile, tablet and desktop breakpoints
- [ ] All component states designed
- [ ] Spacing, colors and type defined as tokens or styles, not one-off values
- [ ] Assets exported in the right formats (SVG for icons and logos, WebP for photos)
- [ ] Interactions and animations described (duration, easing, trigger)

---

**Next:** [Accessibility Checklist →](accessibility-checklist.md)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
