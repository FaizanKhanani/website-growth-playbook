# Accessibility Checklist (WCAG 2.2 Level AA)

> Last reviewed: December 2026 · Main sources: [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/), [WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/)

Accessibility makes your site usable for people with visual, hearing, motor and cognitive disabilities. It also improves usability for everyone, supports SEO, and is a legal requirement in many markets.

> ⚖️ This checklist is practical guidance, not legal advice. Requirements depend on your country and sector (for example the ADA in the US, the Equality Act in the UK, the AODA in Ontario, the DDA in Australia and the European Accessibility Act in the EU). Check with a qualified professional for compliance decisions.

[← Back to the playbook](../README.md)

---

## Quick test in 15 minutes

1. **Keyboard only:** unplug your mouse. Can you reach and use every link, button, menu and form with `Tab`, `Shift+Tab`, `Enter`, `Space` and arrow keys?
2. **Zoom to 200%:** does everything still work without horizontal scrolling or overlapping text?
3. **Run [WAVE](https://wave.webaim.org/) or Lighthouse Accessibility:** fix every error.
4. **Check contrast** with the [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/).

Automated tools catch only part of the issues. Manual checks are essential.

---

## 1. Perceivable

**Images and media**
- [ ] Informative images have meaningful `alt` text describing their purpose
- [ ] Decorative images use `alt=""`
- [ ] Images of text are avoided (logos are the exception)
- [ ] Videos have captions. Audio-only content has a transcript

**Color and contrast**
- [ ] Normal text contrast is at least **4.5:1**
- [ ] Large text (24 px regular, or 18.66 px bold and above) contrast is at least **3:1**
- [ ] UI components and meaningful graphics (input borders, icons, focus rings) have at least **3:1** contrast against adjacent colors
- [ ] Color is not the only way to convey information (errors, required fields, chart data, links in text)

**Structure**
- [ ] Headings (`h1` to `h6`) follow a logical outline
- [ ] Lists use `<ul>`, `<ol>` and `<li>`
- [ ] Data tables use `<th>` with `scope`
- [ ] Landmarks are used: `<header>`, `<nav>`, `<main>`, `<footer>`
- [ ] The page has a `lang` attribute: `<html lang="en">`

**Responsive and zoom**
- [ ] Content reflows at 320 CSS px wide without horizontal scrolling
- [ ] Text can be resized to 200% without loss of content
- [ ] Pinch zoom is not disabled (no `user-scalable=no` or `maximum-scale=1`)

## 2. Operable

**Keyboard**
- [ ] Everything works with the keyboard alone
- [ ] No keyboard traps (you can always tab out of a component)
- [ ] Focus order follows the visual order
- [ ] A "Skip to main content" link is the first focusable element

**Focus (strengthened in WCAG 2.2)**
- [ ] A clearly **visible focus indicator** on every interactive element. Never `outline: none` without a replacement
- [ ] Focused elements are not hidden behind sticky headers, footers or cookie banners (2.4.11 Focus Not Obscured)

**Targets and gestures (new in WCAG 2.2)**
- [ ] Clickable targets are at least **24 × 24 CSS px**, or have enough spacing around them (2.5.8 Target Size Minimum)
- [ ] Anything that uses dragging also has a single-pointer alternative, such as buttons (2.5.7 Dragging Movements)

**Time and motion**
- [ ] Auto-playing carousels and animations that run longer than 5 seconds can be paused
- [ ] Nothing flashes more than 3 times per second
- [ ] `prefers-reduced-motion` is respected for non-essential animation
- [ ] Session timeouts warn the user and allow them to extend

**Links and titles**
- [ ] Every page has a unique, descriptive `<title>`
- [ ] Link text makes sense on its own. Avoid repeated "Read more" without context

## 3. Understandable

**Forms**
- [ ] Every input has a programmatically linked `<label>`
- [ ] Required fields are marked in text, not only with color or an asterisk
- [ ] Errors are identified in text, linked to the field, and explain how to fix them
- [ ] Information already entered is not requested again in the same process (3.3.7 Redundant Entry, new in 2.2)
- [ ] Logins don't rely only on memory or puzzle tests. Allow password managers and paste (3.3.8 Accessible Authentication, new in 2.2)

**Consistency**
- [ ] Navigation is in the same place on every page
- [ ] Components that do the same thing are labeled the same way
- [ ] Help and contact options appear in the same place on every page (3.2.6 Consistent Help, new in 2.2)
- [ ] Nothing changes context unexpectedly on focus or input (no auto-submitting select menus)

## 4. Robust

- [ ] HTML is valid with no duplicate IDs
- [ ] Native elements are used first: `<button>` for actions, `<a href>` for navigation
- [ ] Custom components use correct ARIA roles, states and properties. **No ARIA is better than wrong ARIA**
- [ ] Status messages (for example "Added to cart") are announced to screen readers with `role="status"` or `aria-live`
- [ ] Tested with at least one screen reader: NVDA (Windows, free), VoiceOver (Mac and iOS, built in) or TalkBack (Android, built in)

---

**Next:** [Landing Page Conversion Checklist →](../conversion/landing-page-checklist.md)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
