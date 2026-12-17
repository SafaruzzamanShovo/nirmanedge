# NirmanEdge administrator guide

Open [the local admin](http://127.0.0.1:8000/admin/) with your individual staff account. Sign out through the account menu when finished. Changes affect the database of the site you signed into. Local edits stay local.

## Initial access

Follow the [setup instructions](../README.md) first. An authorized operator can run these commands in PowerShell from the workspace root.

~~~powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py setup_roles
.\.venv\Scripts\python.exe manage.py createsuperuser
~~~

Use the interactive prompt only if a bootstrap account is needed. Store credentials privately. A superuser can open **Access → Users**, create a named account, open its permissions, enable **Active** and **Staff status**, assign the smallest suitable group and save. Leave superuser status and individual permissions off for regular staff. Test the account in a separate browser session. Disable inactive accounts promptly.

| Group | Scope |
| --- | --- |
| Administrator | Manage and publish all site content and settings, delete editorial records where allowed, handle both inboxes |
| Content Manager | Add, edit and publish website sections, services, people and journal entries, excluding site settings and portfolio |
| Project Manager | Add, edit and publish projects, categories and gallery images |
| Inquiry Manager | Read and update inquiries and consultation requests |

None of these groups administer accounts or delete submissions. Managers cannot delete content. Permissions from multiple groups accumulate. Existing **Editors** can work on drafts across sections, **Publishers** can manage all editorial content and **Inquiry handlers** can handle both inboxes. The setup command creates missing groups and preserves existing memberships and grants. Review customized groups separately.

## Daily workflow

**Overview** shows only sections you can access. Published projects includes visible proposals and ongoing projects. Service and team totals include drafts. Unread inquiries excludes consultations. Select a count to open its list. Recent updates includes drafts and scheduled entries. Use quick actions for common tasks or the sidebar for the full list.

1. Search by title or slug. Filter by publication state and relevant categories. Select a column heading to sort. Lists show 20 records per page.
2. Add an entry or open one. Check the generated slug for uniqueness and readability. Keep existing public slugs stable to preserve links. Lower **Position** numbers appear first on ordered pages.
3. Write plain text and check the [content inventory](CONTENT_INVENTORY.md) and [asset inventory](ASSET_INVENTORY.md). Use SEO title and meta description where appropriate. Keep unconfirmed claims in drafts.
4. Clear **Is published** and save a draft. For release, enable it and choose **Publish at** in Asia/Dhaka time. Future dates produce a scheduled entry. A hidden parent must also be published. Editing a published entry changes it on save. There is no separate review copy.
5. To change multiple entries, select rows and choose **Publish selected** or **Return selected to draft**. Check the selection before applying. Publishing preserves future dates. If validation fails the whole batch rolls back. Fix the named record and retry.
6. Check the public page while signed out. Use **History** on an entry to review changes. Prefer returning content to draft over deletion. Deletion can remove associated images and rerunning the seed command can recreate deleted seed entries.

## Website

- **Site settings** contains one shared record. Keep it published and current. Edit the brand, subtitle, location, office address, email, business phones (one per line), WhatsApp link (https://wa.me/ followed by international digits), homepage headline, emphasis and practice text. Update About, Services, Team, Why us and Contact text here. Verify contact links after saving.
- **Hero slides** control the homepage imagery. Supply an image and describe the view accurately. Keep reference studies clearly labelled. The original court and concrete slides also supply About and Why us imagery.
- **Core values** appear on About. Publish a heading and approved explanation only after review.
- **Process steps** appear on Why us. Set the title, description and position in reading order.

## Images

Choose a bundled asset or upload a cleared still JPEG, PNG or WebP up to 8 MiB and 24 million pixels. Remove sensitive metadata before upload. The file takes precedence over the bundled choice. Confirm rights, enter descriptive alternative text and credit the creator when required. Save and inspect the preview. Clearing the upload restores any bundled selection. Media URLs may remain reachable even for drafts. Never upload confidential plans. For withdrawn media arrange approved removal from storage and caches.

## Portfolio

1. Create and publish a **Project category** if needed. Hiding a category also hides its assigned projects.
2. In **Projects**, enter the verified location, year, type, scope and summary. Choose **Proposed**, **Ongoing** or **Completed** independently of publication. Keep Kamal Palace proposed until evidence supports an update. Only enable client permission with documented consent and an approved name.
3. Select associated services only when confirmed. Project Managers can choose public services. If existing links include a hidden service, an Administrator must edit those links.
4. In the project image section add or edit gallery rows. Each requires its own title, unique slug, position, image evidence and publication settings. Save the project to save the rows. Check image order and the public lightbox. **Gallery images** also allows individual changes and bulk publication.

## Practice

- **Services** require a title, category (Design, Review or Site) and brief. Add the detailed description and adjust position. Use **Service images** to attach individual images to the correct service and publish them separately.
- **Departments** organize the team. Publish the department before its members.
- **Team members** use the verified name as title. Select a department, enter the exact role and approved biography, then add a portrait if cleared.
- **Advisors** use the same name, role, biography and portrait workflow without a department. The first eligible profile by position is displayed. Omit unverified qualifications.

## Journal

Publish **Blog categories** before assigning **Articles**. Add optional **Tags** for topics and publish them separately. Enter an article title, summary, category and body. Separate sections with blank lines. Place each heading on its own line immediately above the paragraph. Check the article and its links after publication.

## Inbox

Open **Inquiries** or **Consultations**. Search by numeric reference and filter by read state, workflow status or date. Both lists omit private contact details. Open one record to review it privately. A preferred consultation date is a request, not a confirmed appointment.

Set **Is read** explicitly or use **Mark selected as read** or **Mark selected as unread**. Opening a message alone leaves it unchanged. Read state is shared by staff. Older records start unread after migration. Move workflow status from **New** to **Reviewing** to **Closed** as appropriate. These changes do not send replies. Submitted fields remain read-only. Keep personal data out of screenshots, logs and editorial content. Follow the approved retention and response process.
## Choosing the opening image

The initial bundled dusk slide also enables an introductory AI study called Cantilever with a drawing switch. Put a different published slide first or upload a replacement on that first slide to lead with your own image and omit the paired study. Check the caption, alternative text and mobile crop after saving. Keep illustrative studies distinct from commissioned work.

## Local collection | 17 December 2026

[Demo management](DEMO_CONTENT_GUIDE.md) covers the separate preview sidebar and [content replacement](CONTENT_REPLACEMENT_GUIDE.md) covers uploads, draft status and advisor fields. Standard publication actions cannot publish entries in this collection.
