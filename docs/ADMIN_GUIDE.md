# NirmanEdge administrator guide

Open [the local admin](http://127.0.0.1:8000/admin/) with your individual staff account. Sign out through the account menu when finished. Changes affect the database of the site you signed into. Local edits stay local.

## The changes you make most

| I want to | Do this |
| --- | --- |
| Change a phone number, WhatsApp, address or homepage text | Overview, **Change phone, address or homepage text**, edit, **Save** |
| Add photos to a project | Open the project, **Add photos**, choose several at once, tick the permission box, **Save** |
| Add a person | Overview, **Add a team member**. A portrait on a plain white background blends in like the others |
| Change the order of people, services or pictures | Open the list, drag a row by its handle or change its number, **Save** |
| Hide something without deleting it | Open it, switch off **Show on website**, **Save** |
| See the result | Press **View on site** at the top of the page you are editing |
| Read a message and answer | **Messages**, open it, **Reply by email** |

Photos straight from a phone are fine. They are made smaller before upload and their hidden location data is left out. If you leave **Describe the photo** empty, the title is used.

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

1. Search by title and filter by what is shown or hidden. Lists show 20 records per page.
2. Add an entry or open one. The web address is made from the title. Keep it the same after publication so old links work. Only services, projects and articles have one, under **Address and Google**.
3. Write plain text and check the [content inventory](CONTENT_INVENTORY.md) and [asset inventory](ASSET_INVENTORY.md). Keep unconfirmed claims hidden.
4. **Show on website** controls visibility. A future **Show from** time, in Bangladesh time, waits until then. A hidden parent, such as a department, hides everything in it. Editing a visible entry changes the website on save.
5. To change several entries, select rows and choose **Show selected on the website** or **Hide selected from the website**. If one record has a problem, none are changed.
6. **History** on an entry lists changes. Prefer hiding over deletion. Deletion can remove attached images.

## Website

- **Contact details and texts** contains one shared record. Keep **Use these settings** switched on. Edit the brand, subtitle, location, office address, email, business phones (one per line), WhatsApp link (https://wa.me/ followed by international digits), homepage headline, emphasis and practice text. Update About, Services, Team, Why us and Contact text here. Verify contact links after saving.
- **Homepage pictures** control the homepage imagery. Supply an image and describe the view accurately. Keep reference studies clearly labelled. The original court and concrete slides also supply About and Why us imagery.
- **Principles** appear on the homepage and About. Publish a heading and approved explanation only after review.
- **How a project takes shape** appears on Why us. Set the title, description and position in reading order.

## Images

Choose a bundled asset or upload a cleared still JPEG, PNG or WebP up to 8 MiB and 24 million pixels. The file takes precedence over the bundled choice. Confirm rights, describe the photo and credit the creator when required. Save and inspect the preview. Clearing the upload restores any bundled selection. Media URLs may remain reachable even for drafts. Never upload confidential plans. For withdrawn media arrange approved removal from storage and caches.

## Portfolio

1. Create and publish a **Building type** if needed. Hiding a category also hides its assigned projects.
2. In **Projects**, enter the verified location, year, type, scope and summary. Choose **Proposed**, **Ongoing** or **Completed** independently of publication. Keep Kamal Palace proposed until evidence supports an update. Only enable client permission with documented consent and an approved name.
3. Select associated services only when confirmed. Project Managers can choose public services. If existing links include a hidden service, an Administrator must edit those links.
4. Use **Add photos** for several at once. Under **Photos**, click a row to change its caption or picture and drag rows to reorder. Save the project to save the rows. Check image order and the public lightbox. **Project photos** also allows individual changes and bulk publication.

## Practice

- **Services** require a title, category (Design, Review or Site) and brief. Add the detailed description and adjust position. Use **Service photos** to attach individual images to the correct service and publish them separately.
- **Departments** organize the team. Publish the department before its members.
- **Team members** use the verified name as title. Select a department, enter the exact role and approved biography, then add a portrait if cleared.
- **Advisors** use the same name, role, biography and portrait workflow without a department. The first eligible profile by position is displayed. Omit unverified qualifications.

## Journal

Publish **Blog categories** before assigning **Articles**. Add optional **Tags** for topics and publish them separately. Enter an article title, summary, category and body. Separate sections with blank lines. Place each heading on its own line immediately above the paragraph. Check the article and its links after publication.

## Inbox

Open **Messages** or **Consultations**. Search by numeric reference and filter by read state, workflow status or date. Both lists omit private contact details. Open one record to review it privately. A preferred consultation date is a request, not a confirmed appointment.

Set **Is read** explicitly or use **Mark selected as read** or **Mark selected as unread**. Opening a message alone leaves it unchanged. Read state is shared by staff. Older records start unread after migration. Move workflow status from **New** to **Reviewing** to **Closed** as appropriate. These changes do not send replies. **Reply by email** opens your own mail program. Submitted fields remain read-only. Keep personal data out of screenshots, logs and editorial content. Follow the approved retention and response process.
## Choosing the opening image

The initial bundled dusk slide also enables an introductory AI study called Cantilever with a drawing switch. Put a different published slide first or upload a replacement on that first slide to lead with your own image and omit the paired study. Check the caption, alternative text and mobile crop after saving. Keep illustrative studies distinct from commissioned work.

## Local collection | 17 December 2026

[Demo management](DEMO_CONTENT_GUIDE.md) covers the separate preview sidebar and [content replacement](CONTENT_REPLACEMENT_GUIDE.md) covers uploads, draft status and advisor fields. Standard publication actions cannot publish entries in this collection.
