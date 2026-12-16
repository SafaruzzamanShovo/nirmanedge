---
name: django-admin
description: Configure or audit NirmanEdge Django admin editing, publication permissions and private enquiry handling.
---

# Django Admin

1. Identify who may view, edit, publish and delete each record. Model those permissions with groups and explicit publish checks. Keep enquiry access separate.
2. Group editorial fields by identity, content, evidence and visibility. Show status and updated date in lists. Keep audit fields read-only. Exclude message bodies and personal details from broad search and list screens.
3. Enforce publication prerequisites on the server for individual saves, crafted POSTs and bulk actions. Disable bulk publishing if it bypasses validation. Require rights and suitable alternative text for informative media.
4. Test anonymous, unprivileged staff, editor and publisher access with synthetic records. Check direct change URLs, actions and related selectors. Confirm denied edits leave state unchanged and drafts remain private.
