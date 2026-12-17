from django.templatetags.static import static


UNFOLD = {
    "SITE_TITLE": "NirmanEdge",
    "SITE_HEADER": "NirmanEdge Engineering Consultants",
    "SITE_LOGO": lambda request: static("office/wordmark.svg"),
    "SITE_FAVICONS": [
        {"rel": "icon", "href": lambda request: static("mark.svg"), "type": "image/svg+xml"},
    ],
    "SCRIPTS": [lambda request: static("office/related.js")],
    "STYLES": [lambda request: static("office/workspace.css")],
    "DASHBOARD_CALLBACK": "core.dashboard.overview",
    "SIDEBAR": {
        "navigation": "core.dashboard.navigation",
        "show_search": True,
        "show_all_applications": False,
    },
    "COLORS": {
        "primary": {
            "50": "#eef8fd", "100": "#d7eefa", "200": "#b0ddf4",
            "300": "#7dcdf0", "400": "#4cb9e8", "500": "#28aae1",
            "600": "#0a6a99", "700": "#085a83", "800": "#0a476a",
            "900": "#0b304d", "950": "#00061e",
        },
    },
    "BORDER_RADIUS": "6px",
}