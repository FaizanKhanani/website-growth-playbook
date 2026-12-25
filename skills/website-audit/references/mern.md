# MERN Checklist: SEO, Security and Production

> Last reviewed: December 2026 · Main sources: [Google: JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics), [Express security checklist](https://expressjs.com/en/security/), [MongoDB security checklist](https://www.mongodb.com/docs/manual/administration/security-checklist/), [React docs](https://react.dev/learn/creating-a-react-app)

For apps built with MongoDB, Express, React and Node.js. Most MERN tutorials ship a client-only app with an open API. This covers what they leave out.

[← Back to the playbook](../README.md)

---

## 1. Choose the right React setup

- [ ] New projects start with a framework, which is what the React team recommends. Frameworks can still build static or client-only apps, and let you add server rendering per route later ([source](https://react.dev/learn/creating-a-react-app))
- [ ] No new project uses Create React App. It is deprecated, and existing apps are encouraged to move to a framework or a build tool such as Vite ([source](https://react.dev/blog/2025/02/14/sunsetting-create-react-app))
- [ ] Public pages that must rank are server rendered or pre-rendered. Google still recommends this because it is faster for users and not every bot runs JavaScript ([source](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics))
- [ ] Logged-in dashboards can stay client-only. They don't need to rank

> **AI search:** if your text only appears after JavaScript runs, any crawler that doesn't run JavaScript sees an empty page. Check with `curl https://yoursite.com/` and look for your main heading in the output.

## 2. JavaScript SEO

All from [Google's JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics).

- [ ] Links are real `<a href="/path">` elements, not `onClick` handlers
- [ ] Routes use real paths with the History API, not `#/products`
- [ ] Missing pages return a real `404`. In a client-only app, redirect to a URL that returns 404, or add `noindex` to the error view
- [ ] The original HTML of a page you want indexed never contains `noindex`. Google may skip rendering, so removing it with JavaScript may not work
- [ ] One canonical per page. If JavaScript sets it, leave it out of the original HTML or keep both identical
- [ ] Each route has its own title and meta description
- [ ] JS and CSS filenames contain a content hash (`main.2bb85551.js`), because Google caches aggressively

Return real 404s from Express when React is served as a single page app:

```js
// Express 5. Put this after API routes and express.static().
// Dynamic routes such as /products/:slug also need a database check.
const appRoutes = new Set(['/', '/about', '/contact']);

app.use((req, res) => {
  if (req.path.startsWith('/api/')) {
    return res.status(404).json({ error: 'Not found' });
  }
  res
    .status(appRoutes.has(req.path) ? 200 : 404)
    .sendFile('index.html', { root: 'dist' });
});
```

## 3. Express and Node.js security

From the [Express security checklist](https://expressjs.com/en/security/).

- [ ] Supported Express version. Versions 2 and 3 are no longer maintained
- [ ] `NODE_ENV=production` set, so error responses don't expose stack traces
- [ ] Every value from `req.body`, `req.query`, `req.params`, headers and cookies is validated before use
- [ ] Request fields copied by name. Never pass `req.body` straight into a database query or update
- [ ] Security headers set (Helmet does this) and `X-Powered-By` removed
- [ ] Rate limiting on login and other expensive routes
- [ ] Cookies use `Secure`, `HttpOnly` and `SameSite`
- [ ] Session store is not the default `MemoryStore`
- [ ] CSRF protection on cookie-authenticated routes that change data
- [ ] CORS uses an explicit list of allowed origins
- [ ] `trust proxy` matches your real hosting setup
- [ ] Uploads limited in size and stored outside any public folder
- [ ] An error handler is registered after all routes
- [ ] `npm audit` runs in CI, and someone acts on it

## 4. React security

- [ ] React Server Components packages are on a patched version. React disclosed a critical remote code execution flaw, first fixed in 19.0.1, 19.1.2 and 19.2.1. Use the newest patch release, not only these ([source](https://react.dev/blog))
- [ ] No secrets in React code or in build variables exposed to the browser. Everything sent to the browser is public
- [ ] User-supplied HTML is sanitized before it is rendered as HTML

## 5. MongoDB

- [ ] Access control and authentication are enabled ([source](https://www.mongodb.com/docs/manual/administration/security-checklist/))
- [ ] The database is not open to the internet. Only trusted networks can connect
- [ ] On Atlas, the IP access list names your servers. By default Atlas blocks all access, so don't open it to everyone with `0.0.0.0/0` ([source](https://www.mongodb.com/docs/atlas/architecture/current/network-security/))
- [ ] The app's database user has only the permissions it needs
- [ ] The connection string lives in an environment variable, never in Git
- [ ] Backups are on, and one restore has been tested

## 6. Leads

- [ ] Forms are validated on the **server** as well as in React
- [ ] Each lead is saved to the database **before** the notification email is sent
- [ ] Form submissions and route changes are tracked in analytics
- [ ] [Launch checklist](../launch/website-launch-checklist.md) completed before go-live

---

**Next:** [Website Launch Checklist →](../launch/website-launch-checklist.md)

**Want help building or fixing your app?** [Talk to TekShove](https://tekshove.com/?utm_source=github&utm_medium=guide&utm_campaign=mern)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
