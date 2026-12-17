# Final creative review | 17 December 2026

## Five-second reading

These are editorial judgements from navigation and screenshot inspection. No participant interviews or user-study timings were collected.

| Visitor | Initial reading | What the revision changes |
| --- | --- | --- |
| Homeowner | Clear location and business name. The service taxonomy assumes specialist vocabulary. | A first-person question points to the design disciplines. |
| Developer | Strong conceptual architecture. Delivery evidence is limited to one proposal. | Status stays visible even inside the enlarged gallery. The demo collection remains separate. |
| Engineer | Clear technical services, little visible detail in the initial illustration. | Compare roof projection, glazing and screen lines at the same viewpoint. The drawing is illustrative. |
| Architect | The headline and rendering have a strong silhouette. The faint trace loses material context. | The moving section retains both geometry and surface on screen. |
| Design critic | Restrained brand with a repetitive two-column demo catalogue. | Break the sequence with two large editorial spreads and use a separate journal index. |
| Phone visitor | A good crop, small menu labels and a phone number well below the form. | Numbered menu rows, immediate phone access on Contact and swipe navigation reduce steps. |
| First enquiry | The firm and location are clear. It takes another decision to work out what to send. | The introduction asks for a site location and a project question, with a privacy reminder. |

## Internal scoring

Each point reflects design judgement. Scores are independent of Lighthouse and carry no external endorsement. The baseline is the populated local site before this pass, including the existing manually operated drawing switch.

| Criterion | Weight | Before | After | Reason for deductions and change |
| --- | ---: | ---: | ---: | --- |
| Art direction | 15 | 11 | 13 | The faded tracing lost the material contrast. The new sectional comparison joins both views. Later slides remain less distinctive. |
| Visual identity | 10 | 7 | 9 | The old treatment hid the drafting vocabulary until later in the page. The visible ink panel now links the opening to the model. The mark still needs owner confirmation. |
| Typography | 10 | 8 | 8 | Small technical captions and a system italic face limit control. Title arrows and the narrow counter now stay together. Bangla needs a separate content review. |
| Layout and composition | 10 | 7 | 8 | The empty left side of the practice spread now has useful links. Projects and articles have distinct rhythms. The one-project public list still offers little depth. |
| Photography and assets | 10 | 6 | 6 | One proposal, seven missing staff portraits and no approved advisor portrait. Concept artwork cannot establish completed work. |
| Interaction and animation | 10 | 7 | 9 | The old trace needed a visual memory of the rendering. Direct comparison, gestures and keyboard controls help. Detailed comparison is paired only with the lead study. |
| Mobile | 10 | 7 | 9 | Split digits, long contact route and excessive empty gallery area were addressed. Real phone and landscape keyboard coverage is incomplete. |
| Business communication | 5 | 3 | 4 | The old introduction repeated the services without helping a visitor choose. The three routes give a starting point. Verified case histories are still scarce. |
| Accessibility | 5 | 4 | 4 | Focus restoration and touch controls improved. Screen-reader, text zoom and physical-device review remain outstanding. |
| Performance | 5 | 4 | 4 | Strong local delivery, but sensitivity to SVG work and no field data. |
| Originality | 5 | 3 | 4 | A familiar catalogue now has a hand-drafted comparison tied to this particular building. The underlying range control is familiar. |
| Technical craft | 5 | 4 | 4 | Reused Django components and added interaction assertions. Some CSS cascade complexity remains and alternate browser engines were not tested. |
| Total | 100 | 71 | 82 | The largest outstanding constraint is authentic project and people photography. |

## Review cycles

1. Opened the sitemap pages and followed the demo detail links in both modes. Saved initial desktop and mobile captures under .qa/jury-before-public and .qa/jury-before-demo.
2. Replaced the faded trace with a movable cut between the rendering and a hand-drawn navy elevation. Compared two divider positions. Chose a position that leaves the concrete soffit visible on phones.
3. Inspected narrow layouts. Corrected a two-line counter at 320 px, menu spacing and the top edge of the blue field. Added task shortcuts and differentiated the project and journal indexes.
4. Rechecked the service destination, found focus reverting to the document and moved focus directly to the active filter. Changed isolated arrows into separately aligned marks. Tested a simulated touch drag and swipe on both galleries. Deferred layout of the offscreen building model.
5. Reviewed enlarged views. Used the full phone width and limited empty space based on gallery proportions. Retained visible status, previous, next and close controls. See the [QA record](QA_REPORT.md) for test evidence.

## Image decisions

Reviewed the existing rendered imagery and the generated contact sheet. Retain the approved Kamal Palace renderings at their original proportions. The key differences between elevation, overhead and street images belong to the proposal. Fictional project studies remain grouped by subject. The preview tower and bridge studies have limited detail when enlarged. Their value is compositional. The shallow office and interior views benefit from restrained image widths. Generated editorial images recur across the demonstration and are clearly separated from company records. No stronger approved originals were supplied. Retained the authentic staff image, initials and the advisor monogram. No unrelated stock portraits or invented credentials were added.

## Before deployment

- [x] Verify both local modes, asset loading, demo separation and the public proposal label.
- [x] Verify the development build, model drift, Django checks and browser interaction tests.
- [ ] Obtain owner review of the provisional logo, generated studies, publication copy and business details. Obtain consent for any new portraits.
- [ ] Keep the deployment settings independent of local demo settings. Verify sample URLs and uploads are inaccessible in the release environment.
- [ ] Confirm the production database backup and restore, upload persistence, HTTPS coverage and HSTS policy. Review secrets, trusted origins, HTTPS redirects and proxy settings.
- [ ] Rehearse the release in private staging. Verify collection of hashed assets, migrations, permissions, contact storage, mail delivery using a controlled recipient and rate limits.
- [ ] Test physical devices, VoiceOver or TalkBack, keyboard zoom and alternate browser engines. Check field performance when authorised traffic is available.
- [ ] Confirm the production hostname, sitemap, canonical links and indexing policy only when publication is approved.

The [deployment guide](DEPLOYMENT.md) governs release rehearsal. No external deployment or customer contact was performed.
