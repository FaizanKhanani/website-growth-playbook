# Email Deliverability: SPF, DKIM and DMARC

> Last reviewed: December 2026 · Main sources: [Gmail email sender guidelines](https://support.google.com/a/answer/81126), [Sender guidelines FAQ](https://support.google.com/a/answer/14229414), [Google: Set up DMARC](https://support.google.com/a/answer/2466580)

A website that "works" but whose contact-form notifications, quote replies and newsletters land in spam loses leads silently. Email authentication is a 30-minute DNS job that protects every lead the site generates.

[← Back to the playbook](../README.md)

---

## 1. Every domain that sends email

- [ ] **SPF** record lists every service that sends as your domain (Google Workspace, Microsoft 365, your web host, CRM, newsletter tool, form plugin). Only **one** SPF record per domain; merge them
- [ ] **DKIM** turned on in every sending service, with its DNS record published
- [ ] **DMARC** record published, starting with monitoring: `v=DMARC1; p=none; rua=mailto:dmarc@yourdomain.com`
- [ ] Website form emails are sent **through an authenticated service** (SMTP plugin or transactional email API), not PHP `mail()` from the web server
- [ ] The "From" address uses your own domain, never `@gmail.com` or another free mailbox
- [ ] Test with [Google Admin Toolbox Check MX](https://toolbox.googleapps.com/apps/checkmx/) or send a test to a Gmail account and use **Show original** to confirm SPF, DKIM and DMARC say `PASS`

## 2. Bulk senders (about 5,000+ messages a day to Gmail)

Gmail's sender guidelines add stricter rules once you send at volume. For marketing and subscribed messages, senders of more than 5,000 messages a day must support **one-click unsubscribe** ([Google](https://support.google.com/a/answer/81126)).

- [ ] SPF **and** DKIM set up, and DMARC published with at least `p=none`
- [ ] DMARC alignment: the visible From domain matches the SPF or DKIM domain
- [ ] One-click unsubscribe headers (`List-Unsubscribe` and `List-Unsubscribe-Post: List-Unsubscribe=One-Click`) on marketing email, plus a visible unsubscribe link
- [ ] Unsubscribes honored within 48 hours
- [ ] User-reported spam rate kept below 0.1% and never allowed to reach 0.3% ([Google](https://support.google.com/a/answer/14229414)). Monitor it in [Google Postmaster Tools](https://postmaster.google.com/)
- [ ] Sending uses TLS

## 3. Move DMARC to enforcement

`p=none` only reports. Once the reports show that every legitimate sender passes:

| Step | Record | Wait |
|---|---|---|
| 1 | `p=none; rua=...` | 2 to 4 weeks, fix every failing legitimate sender |
| 2 | `p=quarantine; pct=25; rua=...` | 1 to 2 weeks |
| 3 | `p=quarantine; rua=...` | 2 weeks |
| 4 | `p=reject; rua=...` | Ongoing monitoring |

This also stops scammers from sending fake invoices "from" your domain.

## 4. Lead-form specific

- [ ] Form notification emails reach the inbox on Gmail **and** Outlook (test both)
- [ ] Auto-reply to the visitor is short, branded, sent from your domain and sets expectations ("We reply within 2 business hours")
- [ ] A copy of every lead is stored somewhere other than email (CRM, spreadsheet, form plugin database), so a mail failure never loses a lead

---

**Next:** [Search Console and Bing Webmaster Tools →](../seo/search-console-and-bing.md)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
