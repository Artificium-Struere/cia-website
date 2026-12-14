# Community Insurance Advocates website

A static site of seven pages, hosted on GitHub Pages. Its forms save to a Google Sheet and email you through Google Apps Script.

```
docs/            the live site (GitHub Pages serves this folder)
  assets/config.js   form endpoint URL goes here
apps-script/Code.gs  form backend for Google Apps Script
build.py         regenerates docs/*.html from the content inside it
```

## Change text, name, phone or domain

Edit `CONFIG` and the page content in `build.py`, then run `python3 build.py`. It rewrites the pages, `CNAME`, `sitemap.xml` and `robots.txt`. It never overwrites `docs/assets/config.js`.

## Connect the form (about 10 minutes)

1. In Google Drive, create a Google Sheet named "Website leads".
2. In that sheet, open **Extensions > Apps Script**. Delete the starter code and paste in all of `apps-script/Code.gs`. If new-lead emails should go to an address other than your own, put it in `NOTIFY_EMAIL`. Save.
3. Click **Deploy > New deployment**. For the type, choose **Web app**. Set **Execute as** to *Me* and **Who has access** to *Anyone*. Click **Deploy**, then approve the permissions.
4. Copy the web app URL. It ends in `/exec`.
5. Paste that URL into `docs/assets/config.js`:
   `window.SITE_CONFIG = { FORM_ENDPOINT: 'https://script.google.com/macros/s/.../exec' };`
6. Commit and push. Each submission adds a row to the **Leads** tab and sends you an email.

If you later edit `Code.gs`, go to **Deploy > Manage deployments**, edit the deployment, choose **New version**, and deploy. That keeps the same URL.

## Host on GitHub Pages with your domain

1. Put the domain in `CONFIG["domain"]` in `build.py`, then run `python3 build.py`. This writes `docs/CNAME`.
2. Push to GitHub. In the repo, go to **Settings > Pages**. Set **Source** to *Deploy from a branch*, then choose the `main` branch and the `/docs` folder.
3. At your domain registrar, add these DNS records:
   - Apex domain (`example.com`): four **A** records pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`.
   - `www`: a **CNAME** record pointing to `<github-username>.github.io`.
4. Back in **Settings > Pages**, enter the domain. Once the check passes, turn on **Enforce HTTPS**. DNS can take up to a day to update.

## Google Business Profile

Set the website to the home page and the appointment link to `/inspection.html`. Use the 738-character description we drafted.
