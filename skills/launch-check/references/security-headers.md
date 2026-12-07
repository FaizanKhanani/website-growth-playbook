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
| `Strict-Transport-Security` | Forces browsers to use HTTPS | Roll out in stages (see below). Target: `max-age=31536000; includeSubDomains` |
| `X-Content-Type-Options` | Stops browsers from guessing file types | `nosniff` |
| `Referrer-Policy` | Limits URL data sent to other sites | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | Turns off browser features you don't use | `camera=(), microphone=(), geolocation=()` |
| `Content-Security-Policy` | Controls which scripts, styles and frames can load. Strongest protection against XSS | Start with `frame-ancestors 'self'`, then build a full policy (section 6) |
| `X-Frame-Options` | Older clickjacking protection, for browsers without CSP `frame-ancestors` | `SAMEORIGIN` |

### Roll out HSTS in stages

Browsers remember HSTS for the whole `max-age`. If a subdomain (mail, staging, an old app, a client portal) still runs on plain HTTP and you send `includeSubDomains`, that subdomain breaks for every returning visitor until the timer runs out. You can't undo it from the server.

| Stage | Value | Move on when |
|---|---|---|
| 1 | `max-age=300` | The site works on HTTPS for a few days |
| 2 | `max-age=86400` | No issues for a week |
| 3 | `max-age=31536000` | Every subdomain you own has been checked for HTTPS |
| 4 | `max-age=31536000; includeSubDomains` | All subdomains confirmed. Only then consider `preload` |

The copy-paste blocks below use **stage 3**. Removal from browser preload lists is slow, so only add `preload` once you are certain ([hstspreload.org](https://hstspreload.org/)).

## 3. Copy-paste: Apache / LiteSpeed (`.htaccess`)

```apache
<IfModule mod_headers.c>
  Header always set Strict-Transport-Security "max-age=31536000"
  Header always set X-Content-Type-Options "nosniff"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"
  Header always set X-Frame-Options "SAMEORIGIN"
  Header always set Content-Security-Policy "frame-ancestors 'self'"
</IfModule>
```

## 4. Copy-paste: Nginx

```nginx
add_header Strict-Transport-Security "max-age=31536000" always;
add_header X-Content-Type-Options "nosniff" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header Permissions-Policy "camera=(), microphone=(), geolocation=()" always;
add_header X-Frame-Options "SAMEORIGIN" always;
add_header Content-Security-Policy "frame-ancestors 'self'" always;
```

> ⚠️ **Nginx gotcha:** `add_header` directives are inherited from the `server` block **only if the `location` block has no `add_header` of its own** ([Nginx docs](https://nginx.org/en/docs/http/ngx_http_headers_module.html#add_header)). If any `location` adds a header (for example `Cache-Control` for images), every security header disappears for those URLs. Put the block above in a file such as `/etc/nginx/snippets/security-headers.conf` and `include` it in the `server` block **and** in every `location` that uses `add_header`.

## 5. Copy-paste: Next.js (`next.config.mjs`)

```js
const securityHeaders = [
  { key: 'Strict-Transport-Security', value: 'max-age=31536000' },
  { key: 'X-Content-Type-Options', value: 'nosniff' },
  { key: 'Referrer-Policy', value: 'strict-origin-when-cross-origin' },
  { key: 'Permissions-Policy', value: 'camera=(), microphone=(), geolocation=()' },
  { key: 'X-Frame-Options', value: 'SAMEORIGIN' },
  { key: 'Content-Security-Policy', value: "frame-ancestors 'self'" },
];

/** @type {import('next').NextConfig} */
const nextConfig = {
  async headers() {
    return [{ source: '/(.*)', headers: securityHeaders }];
  },
};

export default nextConfig;
```

For `next.config.js` (CommonJS), replace the last line with `module.exports = nextConfig;`. On Vercel, HSTS is already sent for custom domains, so you can drop that line. See also [`templates/vercel.json`](../templates/vercel.json).

**Other platforms:** Shopify manages most headers for you. Cloudflare: **Rules → Transform Rules → Modify Response Header**. Netlify and Cloudflare Pages: a `_headers` file in the publish folder.

## 6. Build a full Content Security Policy

`frame-ancestors` only stops clickjacking. A full CSP is what blocks injected scripts. Build it in **Report-Only** mode so nothing breaks while you learn what the site loads:

```text
Content-Security-Policy-Report-Only:
  default-src 'self';
  script-src 'self' https://*.googletagmanager.com;
  connect-src 'self' https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com;
  img-src 'self' data: https:;
  style-src 'self' 'unsafe-inline';
  font-src 'self' data:;
  frame-src https://www.youtube-nocookie.com;
  frame-ancestors 'self';
  base-uri 'self';
  form-action 'self';
  object-src 'none';
  upgrade-insecure-requests
```

Send it as **one line** (the breaks above are only for reading). The Google sources shown are what Google lists for a GA4 tag; remove them if you don't use GA4. Then:

1. Open the site with DevTools → **Console** and click through key pages, forms and checkout. Every blocked resource shows as a CSP warning
2. Add each legitimate source you find (payment provider, chat widget, fonts, embeds) to the right directive
3. When the console stays clean for a week, rename the header to `Content-Security-Policy` to enforce it

Google Tag Manager setups that inject custom scripts usually need a nonce-based policy. See [Google's CSP guide for Tag Manager](https://developers.google.com/tag-platform/security/guides/csp). WordPress sites with many plugins often need `'unsafe-inline'` for scripts too, which weakens CSP a lot; removing plugins is usually the better fix. Reference: [MDN: Content-Security-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy).

## 7. Check your headers

- [Mozilla HTTP Observatory](https://developer.mozilla.org/en-US/observatory)
- [securityheaders.com](https://securityheaders.com/)
- Chrome DevTools → **Network** → select the page → **Headers**

## 8. If your site gets hacked

1. Take a full backup of the current state for investigation
2. Change all passwords: hosting, FTP/SFTP, database, CMS and email
3. Restore from a clean backup, or clean the files and database
4. Update everything and remove unknown admin users, plugins and files
5. Follow Google's [hacked sites guide](https://developers.google.com/search/docs/monitor-debug/security/hacked), then request a review in Search Console

---

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
