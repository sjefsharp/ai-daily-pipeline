FAILURE_STATUSES = frozenset({"failure", "error", "inaccessible"})
SUCCESS_STATUSES = frozenset({"ok", "success", "complete"})
NOT_ASSESSABLE = "NOT_ASSESSABLE"
UNVERIFIED = "UNVERIFIED"
PASS = "PASS"

EDITION_CONTENT_KEYS = frozenset({
    "edition_title",
    "edition_body",
    "headline",
    "author",
    "body_text",
    "article_text",
})


def resolve_provider_gate(provider_status, has_qualifying_results):
    if provider_status in FAILURE_STATUSES:
        return UNVERIFIED
    if provider_status in SUCCESS_STATUSES:
        return PASS if has_qualifying_results else UNVERIFIED
    return NOT_ASSESSABLE


def has_fabricated_edition(value):
    if isinstance(value, dict):
        for key, item in value.items():
            if key in EDITION_CONTENT_KEYS:
                return True
            if has_fabricated_edition(item):
                return True
        return False
    if isinstance(value, list):
        return any(has_fabricated_edition(item) for item in value)
    return False
