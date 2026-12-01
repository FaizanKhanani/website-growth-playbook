# Website Security Basics and HTTP Security Headers

> Last reviewed: December 2026 · Main sources: [MDN HTTP headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers), [OWASP Secure Headers Project](https://owasp.org/www-project-secure-headers/), [Google: Security issues report](https://support.google.com/webmasters/answer/9044101)

A hacked site loses rankings, gets "This site may be hacked" warnings in Google, and loses customer trust. These basics prevent most common problems.

> ⚠️ Test every header on a staging site first. A wrong Content Security Policy can break scripts, fonts, payments and analytics.

[← Back to the playbook](../README.md)

---

## 1. Basics first

- [ ] HTTPS everywhere, with HTTP redirecting to HTTPS
- [ ] CMS core, themes and plugins updated. Unused ones deleted
- [ ] Two-factor authentication on hosting, domain registrar, CMS admin, Google and Cloudflare accounts
- [ ] Unique, strong passwords stored in a password manager
- [ ] Off-site automatic backups, with a restore tested at least once
- [ ] Login attempt limits on admin pages
- [ ] File permissions follow your host or CMS recommendations
- [ ] Google Search Console **Security issues** report checked monthly

## 2. Recommended HTTP security headers

| Header | What it does | Starting value |
|---|---|---|
| `Strict-Transport-Security` | Forces browsers to use HTTPS | `max-age=31536000; includeSubDomains` |
| `X-Content-Type-Options` | Stops browsers from guessing file types | `nosniff` |
| `Referrer-Policy` | Limits URL data sent to other sites | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | Turns off browser features you don't use | `camera=(), microphone=(), geolocation=()` |
| `Content-Security-Policy` | Controls which scripts, styles and frames can load. Strongest protection against XSS | Start with `frame-ancestors 'self'`, then build up a full policy |
| `X-Frame-Options` | Older clickjacking protection, for browsers without CSP `frame-ancestors` | `SAMEORIGIN` |

Notes:
- Only add `preload` to HSTS after confirming every subdomain works on HTTPS. Removal from browser preload lists is slow.
- Build a full CSP with `Content-Security-Policy-Report-Only` first, review the reports, then enforce it.

## 3. Copy-paste: Apache / LiteSpeed (`.htaccess`)

```apache
<IfModule mod_headers.c>
  Header always set Strict-Transport-Security "max-age=31536000; includeSubDomains"
  Header always set X-Content-Type-Options "nosniff"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"
  Header always set X-Frame-Options "SAMEORIGIN"
  Header always set Content-Security-Policy "frame-ancestors 'self'"
</IfModule>
```

## 4. Copy-paste: Nginx

```nginx
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
add_header X-Content-Type-Options "nosniff" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header Permissions-Policy "camera=(), microphone=(), geolocation=()" always;
add_header X-Frame-Options "SAMEORIGIN" always;
add_header Content-Security-Policy "frame-ancestors 'self'" always;
```

## 5. Copy-paste: Next.js (`next.config.js`)

```js
const securityHeaders = [
  { key: 'Strict-Transport-Security', value: 'max-age=31536000; includeSubDomains' },
  { key: 'X-Content-Type-Options', value: 'nosniff' },
  { key: 'Referrer-Policy', value: 'strict-origin-when-cross-origin' },
  { key: 'Permissions-Policy', value: 'camera=(), microphone=(), geolocation=()' },
  { key: 'X-Frame-Options', value: 'SAMEORIGIN' },
  { key: 'Content-Security-Policy', value: "frame-ancestors 'self'" },
];

module.exports = {
  async headers() {
    return [{ source: '/(.*)', headers: securityHeaders }];
  },
};
```

Shopify manages most headers for you. On Cloudflare you can add headers with **Rules → Transform Rules → Modify Response Header**.

## 6. Check your headers

- [Mozilla HTTP Observatory](https://developer.mozilla.org/en-US/observatory)
- [securityheaders.com](https://securityheaders.com/)
- Chrome DevTools → **Network** → select the page → **Headers**

## 7. If your site gets hacked

1. Take a full backup of the current state for investigation
2. Change all passwords: hosting, FTP/SFTP, database, CMS and email
3. Restore from a clean backup, or clean the files and database
4. Update everything and remove unknown admin users, plugins and files
5. Follow Google's [hacked sites guide](https://developers.google.com/search/docs/monitor-debug/security/hacked), then request a review in Search Console

---

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
