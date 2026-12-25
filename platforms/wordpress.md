# WordPress Checklist: SEO, Security, Speed and Leads

> Last reviewed: December 2026 · Main sources: [Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/), [WordPress optimization](https://developer.wordpress.org/advanced-administration/performance/optimization/), [WordPress requirements](https://wordpress.org/about/requirements/)

What WordPress itself recommends, plus the Google rules that WordPress sites most often break.

[← Back to the playbook](../README.md)

---

## 1. Hosting and versions

- [ ] PHP **8.3 or greater**, and MariaDB 10.11+ or MySQL 8.4+, as WordPress.org recommends ([source](https://wordpress.org/about/requirements/)). The hosting handbook goes further and recommends PHP 8.4 or later in production ([source](https://make.wordpress.org/hosting/handbook/server-environment/))
- [ ] HTTPS on the whole site, including the admin area
- [ ] Running the latest WordPress version. Older versions don't get security fixes
- [ ] PHP upgrades tested on staging first, because old plugins can break

> WordPress still **runs** on PHP 7.4, but that version has reached end of life and may expose the site to vulnerabilities.

## 2. Indexing

- [ ] **Settings → Reading → Search engine visibility** is not ticked on the live site. When it is, WordPress also turns off its own sitemap ([source](https://make.wordpress.org/core/2020/07/22/new-xml-sitemaps-functionality-in-wordpress-5-5/))
- [ ] **One** sitemap system in use. WordPress has a built-in sitemap at `/wp-sitemap.xml`. If an SEO plugin makes its own, submit the plugin's version only
- [ ] **One** SEO plugin, not two. Two plugins often print duplicate titles, canonicals and schema
- [ ] Permalinks are readable, for example `/services/web-design/`, not `/?p=123`
- [ ] Thin tag, author, date and attachment pages are set to `noindex` if they add nothing for visitors
- [ ] Sitemap submitted in Google Search Console and Bing ([setup guide](../seo/search-console-and-bing.md))

## 3. Security (WordPress hardening guide)

All from [Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/) unless noted.

- [ ] Automatic updates on, for core and for plugins you trust
- [ ] Plugins and themes come only from WordPress.org or well-known companies. Unused ones are **deleted**, not just deactivated
- [ ] Two-step authentication for every administrator
- [ ] No account uses the username `admin`, and few people have the Administrator role ([source](https://developer.wordpress.org/advanced-administration/security/brute-force/))
- [ ] Login attempts are rate limited, ideally at the host or CDN
- [ ] `xmlrpc.php` disabled if nothing uses it, or restricted if Jetpack or the mobile app needs it ([source](https://developer.wordpress.org/advanced-administration/security/brute-force/))
- [ ] Folders set to `755`, files to `644`, and `wp-config.php` to `440` or `400`
- [ ] Dashboard file editor turned off
- [ ] Each site has its own database and database user
- [ ] Several dated backups, including the database, and one restore has been tested

Add to `wp-config.php`, above the line that says to stop editing:

```php
define( 'DISALLOW_FILE_EDIT', true );
```

> Changing the `wp_` table prefix is obscurity, not real protection, according to the same guide. Do the items above first.

## 4. Speed

- [ ] Page caching is on, using **one** caching plugin or the host's own cache
- [ ] Images are resized and compressed before or during upload
- [ ] Hero image is not lazy loaded by the theme or an optimization plugin ([how to check](../performance/core-web-vitals.md#fixing-lcp-slow-loading))
- [ ] Heavy plugins, sliders and unused page builder add-ons removed
- [ ] Core Web Vitals judged on field data, not only a Lighthouse score ([why](../performance/core-web-vitals.md#field-data-vs-lab-data))

## 5. Leads

- [ ] Every form tested on the live site, and the email arrives in the inbox, not in spam
- [ ] Mail is sent through an authenticated service with SPF, DKIM and DMARC ([guide](../email/email-deliverability.md))
- [ ] Entries are also saved in the dashboard or CRM, so a failed email doesn't lose a lead
- [ ] Forms have spam protection
- [ ] Form, call and WhatsApp clicks tracked as conversions ([guide](../analytics/analytics-and-consent.md))

---

**Next:** [MERN Checklist →](mern.md)

**Want this done on your site?** [Talk to TekShove](https://tekshove.com/?utm_source=github&utm_medium=guide&utm_campaign=wordpress)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
