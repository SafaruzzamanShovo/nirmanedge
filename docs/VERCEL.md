# Put the website on Vercel

The project is ready for Vercel. You need three accounts and about six values to copy. Keep every key and password out of GitHub, email and screenshots.

Vercel's free Hobby plan is [for personal or non-commercial use only](https://vercel.com/legal/terms). A company website counts as commercial, so Vercel may pause it on that plan. Use Hobby to try the site, then move to Pro or another host before it becomes the company's real address.

## 1. GitHub

1. Sign in at https://github.com with the email address your commits use, or create an account with it. Vercel can refuse a private repository whose commits belong to someone else.
2. Create a new **private** repository named `nirmanedge`. Do not add a README.
3. In the VS Code terminal, run these lines with your own GitHub name:

~~~powershell
git remote add origin https://github.com/YOUR-NAME/nirmanedge.git
git push -u origin premium-redesign:main
~~~

## 2. Neon, the database

1. Sign up at https://neon.com. The free plan needs no card.
2. Create a project with Postgres in the **Singapore** region.
3. Press **Connect** and copy the address that starts with `postgresql://`. This is `DATABASE_URL`.

## 3. Cloudinary, the photo storage

1. Sign up at https://cloudinary.com. The free plan needs no card.
2. Open **API Keys** and copy the line `CLOUDINARY_URL=cloudinary://...` with the real key and secret in it. The value is the part after the `=`.

The website works without this. Only photo uploads stay off until it is added.

## 4. Vercel

1. Sign up at https://vercel.com with GitHub. Choose **Add New, Project** and import `nirmanedge`.
2. Leave the build settings alone. Open **Environment Variables** and add these for Production:

| Name | Value |
| --- | --- |
| `DJANGO_SECRET_KEY` | A long random text. Make one with the command below |
| `DATABASE_URL` | From Neon |
| `CLOUDINARY_URL` | From Cloudinary |
| `ADMIN_USERNAME` | The name you want to sign in with |
| `ADMIN_PASSWORD` | A new strong password |
| `ADMIN_EMAIL` | Your email, optional |

~~~powershell
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(64))"
~~~

3. Press **Deploy**. The first release creates the tables, adds the current website content and makes your account.
4. Open the address Vercel gives you, then the same address with `/admin/`.
5. After signing in once, delete `ADMIN_PASSWORD` from Vercel. It is used only when no administrator exists.

## 5. Your own domain, later

This replaces the current website at nirmanedge.bd, so do it when you are happy with the new one.

1. In Vercel open **Settings, Domains**, add `nirmanedge.bd` and `www.nirmanedge.bd`, and set the DNS records it shows at your domain provider. Leave any email (MX) records as they are.
2. Add `DJANGO_ALLOWED_HOSTS` with the value `nirmanedge.bd,www.nirmanedge.bd`.
3. Add `DJANGO_ALLOW_INDEXING` with the value `True`. Until then Google is told not to list the site.
4. Redeploy.

## After that

- Content edits in `/admin/` appear at once. No deployment is needed.
- A code change goes live with `git push origin premium-redesign:main`. If CSS or JavaScript in `assets/` changed, run `npm.cmd run build` first and commit `static/build`.
- Edits made on your computer stay on your computer. Edit the content on the live site.
- Contact messages are kept in the admin. Email alerts need an SMTP account and the variables listed in [.env.example](../.env.example).

## If something goes wrong

| What you see | What to do |
| --- | --- |
| Build fails at `DATABASE_URL` or `DJANGO_SECRET_KEY` | The variable is missing or has a spelling mistake. Fix it and redeploy |
| Build fails at `ADMIN_PASSWORD` | The password is too short or too common. Choose another and redeploy |
| "Photo storage is not connected yet" | Add `CLOUDINARY_URL` and redeploy |
| Bad Request (400) on your domain | Add the domain to `DJANGO_ALLOWED_HOSTS` and redeploy |
| The first visit after a quiet time is slow | The free database sleeps after five minutes and wakes in a moment |

## How it works

`config/vercel.py` extends the production settings and is selected when the host sets `VERCEL`. `vercel.json` runs `manage.py setup_site`, which migrates, seeds only an empty database, creates staff groups and creates the first administrator. Preview builds skip all of that. The built CSS and JavaScript are committed because the Python build has no Node.js step. `static/office/photos.js` makes photos smaller before upload because Vercel refuses requests over 4.5 MB.
