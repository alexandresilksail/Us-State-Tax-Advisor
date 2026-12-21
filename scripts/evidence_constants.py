from __future__ import annotations

# These terms are routing relevance signals. They are intentionally broad enough
# for discovery pages, but are applied only to the page title, h1-h6, and links
# extracted from the content area.
CATEGORY_KEYWORDS = {
    "business filing": (
        "secretary of state", "corporation", "business filing", "entity", "company", "llc",
        "registered business", "公司注册", "企业登记",
    ),
    "tax": (
        "tax", "taxation", "revenue", "income tax", "sales tax", "property tax",
        "税", "税务", "税收",
    ),
    "labor/UI/workers comp": (
        "labor", "labour", "workforce", "unemployment", "workers compensation", "wage",
        "employment", "劳工", "失业保险", "工伤",
    ),
    "industry regulator": (
        "license", "licensing", "regulation", "regulator", "professional", "occupational", "permit",
        "regulated", "许可", "执照", "监管",
    ),
    "charity": (
        "charity", "charitable", "nonprofit", "non-profit", "donation", "attorney general",
        "慈善", "非营利", "捐赠",
    ),
    "business portal": (
        "business", "commerce", "one stop", "one-stop", "business portal", "business services",
        "企业", "商业", "企业服务",
    ),
    "local": (
        "county", "city", "municipal", "local", "property assessment", "local government",
        "地方", "县", "市政府",
    ),
}


def normalize(value):
    return " ".join(str(value or "").casefold().split())


def capture_texts(capture):
    values = [capture.get("page_title", ""), capture.get("h1", "")]
    values.extend(item.get("text", "") for item in capture.get("headings", []) if isinstance(item, dict))
    values.extend(item.get("text", "") for item in capture.get("links", []) if isinstance(item, dict))
    return [normalize(value) for value in values if normalize(value)]


def relevant_to_category(capture, category):
    keywords = CATEGORY_KEYWORDS.get(category, ())
    texts = capture_texts(capture)
    return any(keyword.casefold() in text for keyword in keywords for text in texts)


def relevant_categories(records, statuses=("captured",)):
    """Return category -> unique requested/final URLs with relevance signals.

    A URL is assigned to the first category in the declared order, so one URL
    cannot inflate multiple category counts.
    """
    assigned = {}
    result = {category: set() for category in CATEGORY_KEYWORDS}
    for capture in records:
        if capture.get("capture_status") not in statuses:
            continue
        url = capture.get("final_url") or capture.get("requested_url")
        if not url:
            continue
        category = capture.get("category")
        if category not in CATEGORY_KEYWORDS or not relevant_to_category(capture, category):
            continue
        if url in assigned:
            continue
        assigned[url] = category
        result[category].add(url)
    return result
