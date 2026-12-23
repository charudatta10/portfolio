"""Check public assets, navigation and responsive layout with Playwright."""
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome")
    page = browser.new_page()
    errors = []
    page.on("pageerror", errors.append)
    page.goto((root / "index.html").as_uri())
    ids = page.locator("[id]").evaluate_all("els => els.map(el => el.id)")
    assert len(ids) == len(set(ids))
    for ref in page.locator("[href], [src]").evaluate_all(
        "els => els.map(el => el.getAttribute('href') || el.getAttribute('src'))"
    ):
        if ref.startswith("#"):
            assert ref[1:] in ids, ref
        elif ":" not in ref:
            assert (root / ref).is_file(), ref
    for width in (360, 768, 1440):
        page.set_viewport_size({"width": width, "height": 900})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), width
    assert not errors, errors
    browser.close()
print("Site assets, anchors and three viewport widths passed")
