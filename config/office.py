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
            "50": "#effcf9", "100": "#ccf8f0", "200": "#9af0e5",
            "300": "#61dfd5", "400": "#2dc5c0", "500": "#119d9e",
            "600": "#007273", "700": "#075c62", "800": "#104a53",
            "900": "#103441", "950": "#081b30",
        },
    },
    "BORDER_RADIUS": "6px",
}