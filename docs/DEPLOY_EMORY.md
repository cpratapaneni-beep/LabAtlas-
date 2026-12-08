# Hosting Lab Atlas inside Emory's network

Lab Atlas is **one static HTML file** (`Emory_Lab_Atlas_v121.html`, about 45 MB, about 15.5 MB with gzip). It needs no
database, no application server and no build step. Any web server Emory already runs can host it.

## What the page connects to

| Category | What it does |
|---|---|
| Third-party scripts, CDNs, fonts, images | **None.** Everything is inside the file. |
| Network requests when it loads or is used | **None** beyond the file itself (checked in a browser with every request logged, across every tab). |
| Cookies | None. |
| Analytics | Off. It can be turned on only by editing the file, and it never counts names or search text. It is skipped when the browser sends Do Not Track or Global Privacy Control. |
| Links people click | Ordinary outbound links: faculty pages, PubMed, NIH RePORTER, the ETD repository. They open in a new tab. |

The page enforces this itself. A `Content-Security-Policy` in the file's `<head>` limits it to the server it is
hosted on (`default-src 'self'`, no third-party origins, `object-src 'none'`). Even a modified copy could not load
outside code or send data to another site.

## Deploying it

1. Copy `Emory_Lab_Atlas_v121.html` and `og-image.png` to any static host, for example a departmental web server,
   an OIT-managed Apache or Nginx, IIS, SharePoint document hosting, or an S3 or Azure static site.
   - It can be renamed `index.html`.
   - It works behind Emory SSO (Shibboleth or Azure AD) with no changes, because the page makes no requests of its own.
2. Recommended server settings:
   - **Compression:** turn on gzip or Brotli for `text/html`. The transfer drops from 45 MB to about 15 MB.
   - **Caching:** `Cache-Control: public, max-age=86400`. The data changes about twice a semester.
   - **Security headers:** send the same policy as a header if you prefer (a header also allows `frame-ancestors`):
     ```
     Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval' blob:; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self' blob: data:; worker-src 'self' blob:; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self' https://*.emory.edu
     X-Content-Type-Options: nosniff
     Referrer-Policy: strict-origin-when-cross-origin
     ```
3. **Embedding** in an existing Emory page:
   `<iframe src="/lab-atlas/index.html" style="width:100%;height:100vh;border:0" title="Emory Lab Atlas"></iframe>`.
   Allow the parent site in `frame-ancestors`.

## Optional extras, all off by default

- **Meaning-based search.** The page can rerank search results with a small embedding model that runs **in the
  browser**. To turn it on, place the model files in a `models/` folder beside the page. Without them, keyword and
  related-term search runs silently (this is what you see today).
- **Sign-in and shared "My experience" records.** Students' entries stay in their own browser unless a small sign-in
  server is deployed beside the page. To turn it on, deploy that server at the same origin (`/api`, `/auth`; Emory SSO
  can front it) and set `<meta name="atlas-server" content="on">` in the file. With it off, the page never calls those
  paths.
- **Usage counts.** Fill in the `SITE.analytics` block in the file with a self-hosted endpoint.

## Updating the data

The data lives inside the file, and the scripts in `scripts/` rebuild it from public sources: PubMed, NIH
RePORTER, faculty profiles, Emory symposium books and Emory College honors theses. An update means replacing one
file on the server. We plan to do this twice a semester.

## Browser support

Current Chrome, Edge, Safari and Firefox on desktop and phone. On narrow screens the graph is shown as a list, with
a button to open the full map.
