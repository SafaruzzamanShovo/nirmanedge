# Release and recovery plan

Production settings exist for isolated validation. [Vercel](VERCEL.md) is prepared as a target and nothing has been deployed. Keep the existing website and DNS untouched. Use local isolation or already authorized infrastructure with no new charges.

## Prepare

1. Record the candidate commit, previous release, operator, target, dependency pins and recovery window. Resolve Python compatibility. Choose a supported application server behind an HTTPS reverse proxy. Reserve Django's development server for local work.
2. Supply secrets through protected runtime configuration. Disable debug, restrict allowed hosts, configure trusted origins narrowly and verify secure cookies and proxy trust. Keep staging access restricted and outbound delivery disabled.
3. Review the [Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/) for the chosen release, switching documentation versions as needed. Verify backup retention, access and restore procedures for database and media.

## Isolated rehearsal

Use the selected interpreter in a disposable checkout. Confirm isolated database and storage destinations first. Run tests with test settings and deployment checks with production-like settings.

~~~text
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
python manage.py check --deploy
python manage.py migrate --plan
python manage.py collectstatic --dry-run --noinput
~~~

Review warnings, schema locks and compatibility with the prior release. Restore a protected backup to an isolated destination, verify record counts and media samples, then rehearse migrations and static collection. Start the candidate and test HTTPS, redirects, static files, admin permissions, draft exclusion, 404s and synthetic enquiries. Record duration and results in [QA](QA_REPORT.md).

## Future authorized release

Require explicit production authorization, a tested recovery point and agreed stop criteria. Deploy the tested revision and compatible schema, switch traffic only after readiness checks and monitor errors, response times and delivery failures. Exclude personal data from logs.

For exposure, repeated server errors or broken critical journeys, halt rollout and isolate affected traffic. Return to the preceding build only if schema and assets remain compatible. Otherwise restrict writes and plan a forward repair or separately authorized restore with reconciliation of newer records. Verify critical paths again and record the incident. Never blindly reverse migrations or overwrite new data.

## Runtime configuration

Select DJANGO_SETTINGS_MODULE=config.production explicitly for every Linux
command including Gunicorn (gunicorn config.wsgi:application). Inject a unique
DJANGO_SECRET_KEY, comma-separated DJANGO_ALLOWED_HOSTS and a PostgreSQL
DATABASE_URL. The production module ignores local .env files. Supply
DJANGO_CSRF_TRUSTED_ORIGINS only for approved cross-origin requests. Enable
DJANGO_TRUST_PROXY only behind a trusted proxy that replaces X-Forwarded-Proto
and sets or appends the visitor address in X-Forwarded-For. The enquiry limit
then uses the last X-Forwarded-For entry, so this supports exactly one proxy hop.
With a CDN in front of another proxy, restore the visitor address at the inner
proxy first. Leaving it off behind a proxy makes all visitors share one limit.
Review subdomain HTTPS coverage and preload eligibility before extending HSTS.

Run npm ci and npm run build before collectstatic --noinput. WhiteNoise serves
collected static assets. Supplying CLOUDINARY_URL selects Cloudinary image
storage. Otherwise provision persistent media storage and serve authorized
uploads separately. Keep private media out of public storage. Review final assets, editorial approvals and indexing before any release.


## Backend release checks

Apply the reviewed migrations in rehearsal, then follow [backend operations](BACKEND.md) for initial content, groups and browser checks. Back up the database and media before any authorized release. Never expose the private inbox to general editorial accounts. Verify trusted peer addresses, SMTP configuration, privacy notice and retention policy in the target environment. No notification destination is configured by default.

## Indexing gate

Follow the [SEO release checks](SEO_GUIDE.md). Keep DJANGO_ALLOW_INDEXING unset or false in staging and protect it with access controls. Enable it only on the authorized canonical public release after verifying host forwarding and redirects. Rebuild and collect assets first.
