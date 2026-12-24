# cttech360.github.io

Personal site, plain HTML and CSS (no build step).

## Publish
1. Create a **public** repo named exactly `cttech360.github.io` under your account (the name makes it your user site).
2. Push this folder to `main`.
3. Settings, Pages, "Deploy from a branch", `main`, `/ (root)`.
4. Live at `https://cttech360.github.io/` within a minute or two.

## Edit
- Replace "cttech360" with your name where you want it.
- Add a public contact link in the Contact section.
- Update the Sports Cam (working title) project link when the app site's repo name and the app name are final.

## Custom domain (caseytomlinson.com)
The `CNAME` file tells GitHub Pages to serve this site at `caseytomlinson.com`. DNS records (at your DNS host):

| Type | Name | Value |
|---|---|---|
| A | `@` | `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` (four records) |
| CNAME | `www` | `cttech360.github.io` |

Set each record to **DNS only** (Cloudflare only; Namecheap has no proxy) until GitHub has issued the HTTPS certificate. Then in the repo: Settings, Pages, Custom domain `caseytomlinson.com`, tick **Enforce HTTPS**. Check the IP list against GitHub's Pages documentation before you rely on it. The app's site repo is served under this domain at `/app-site/` automatically once this site uses the custom domain.
