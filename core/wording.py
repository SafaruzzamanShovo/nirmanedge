"""Plain labels and hints for the administration. Field names in the code stay as they are."""

COMMON = {
    "title": ("Title", ""),
    "slug": ("Web address name", "The last part of the page address. It is filled in for you. "
             "Keep it the same once the page is public, so old links still work."),
    "description": ("Text", ""),
    "position": ("Order", "Lower numbers show first."),
    "is_published": ("Show on website", "Untick to hide this without deleting it."),
    "publish_at": ("Show from", "Bangladesh time. A future time keeps this hidden until then."),
    "image": ("Upload a photo", "JPG, PNG or WebP. Large photos are made smaller for you."),
    "bundled_image": ("Or use a built-in picture", "Used only when no photo is uploaded."),
    "image_alt": ("Describe the photo", "A few words for visitors who cannot see it, and for Google. "
                  "If you leave this empty, the title is used."),
    "image_credit": ("Photo credit", "Optional. Shown on the photo."),
    "rights_confirmed": ("We have permission to use this photo", "Needed before the photo can show."),
    "seo_title": ("Title in Google", "Optional. The page title is used if this is empty."),
    "meta_description": ("Text in Google", "Optional. One or two sentences."),
}

# Model name: wording that differs from the common list.
MODELS = {
    "sitesettings": {
        "title": ("Full company name", ""),
        "brand": ("Short name", "Shown beside the logo."),
        "subtitle": ("Line under the name", ""),
        "description": ("Company in one sentence", "Shown at the top of the About page."),
        "location": ("City and country", "Shown above the big headline."),
        "address": ("Office address", ""),
        "email": ("Email", ""),
        "phones": ("Phone numbers", "One number on each line. The first is the main number."),
        "whatsapp": ("WhatsApp link", "https://wa.me/ and then the number with 880 and no + or "
                     "spaces, such as https://wa.me/8801712345678. All WhatsApp buttons use it."),
        "headline": ("Big headline, first line", ""),
        "emphasis": ("Big headline, second line", "The blue dot is added for you."),
        "hero_text": ("Text under the headline", ""),
        "practice_title": ("Heading on the night photo", ""),
        "practice_text": ("Text on the night photo", ""),
        "services_heading": ("Heading above the services", ""),
        "values_heading": ("Heading above the principles", ""),
        "team_heading": ("Heading above the team", ""),
        "strengths_heading": ("Heading above the client reasons", "Also the Why us page title."),
        "closing_heading": ("Heading at the bottom of every page", ""),
        "closing_text": ("Text at the bottom of every page", ""),
        "about_heading": ("About page heading", ""),
        "about_text": ("About page text", "Leave an empty line between paragraphs."),
        "services_intro": ("Services page introduction", ""),
        "team_intro": ("Team page introduction", ""),
        "why_intro": ("Why us page introduction", ""),
        "contact_heading": ("Contact page title", ""),
        "is_published": ("Use these settings", "Keep this ticked. The name, phones and headings "
                         "disappear from the website without it."),
    },
    "project": {
        "title": ("Project name", ""), "description": ("Short description", ""),
        "category": ("Type of building", ""), "status": ("Stage", ""),
        "client_name": ("Client name", "Stays private unless the next box is ticked."),
        "client_permission": ("The client agreed to show their name", ""),
        "design_scope": ("What we designed", "Optional."),
        "project_type": ("More about the type", "Optional."),
        "services": ("Services used", "Optional."),
    },
    "projectimage": {"title": ("Caption", "Such as Front view or Roof garden.")},
    "serviceimage": {"title": ("Caption", "")},
    "teammember": {
        "title": ("Full name", ""), "role": ("Job title", ""),
        "description": ("Qualification", "Such as B.Sc. in Civil Engineering, BUET."),
        "image": ("Upload a photo", "Best with a plain white background and the face in the middle. "
                  "White turns into the same light blue as the other photos."),
    },
    "advisor": {
        "title": ("Full name", ""), "role": ("Job title", ""),
        "description": ("Short introduction", ""),
        "education": ("Education", "One on each line."),
        "experience": ("Project experience", "One on each line. The homepage shows these."),
        "specialization": ("Specialization", "One on each line."),
        "training": ("Training", "One on each line."),
        "memberships": ("Memberships", "One on each line."),
        "image": ("Upload a photo", "A PNG with the background removed rises out of the card. "
                  "Other photos show as a normal picture."),
    },
    "service": {
        "title": ("Service name", ""), "description": ("Short description", ""),
        "category": ("Group", "Design, Review or Site. Used by the buttons on the Services page."),
        "brief": ("What the client should prepare", ""),
    },
    "article": {
        "description": ("Short summary", ""),
        "body": ("Article", "Write a heading on one line and its paragraph on the next line. "
                 "Leave an empty line before the next heading."),
    },
    "heroslide": {
        "title": ("Name of the picture", "Shown as its caption."),
        "position": ("Order", "The first picture leads the homepage."),
    },
    "department": {"title": ("Department name", "")},
    "strength": {"title": ("Reason", "")},
    "processstep": {"title": ("Step", "")},
    "corevalue": {"title": ("Principle", "")},
}


def wording(model, field: str) -> tuple[str, str] | None:
    return MODELS.get(model._meta.model_name, {}).get(field) or COMMON.get(field)
