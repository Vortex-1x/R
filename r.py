from playwright.sync_api import sync_playwright

url = "https://amiunique.org/fingerprint"

with sync_playwright() as p:
    # نفتح متصفح Chromium الحقيقي
    browser = p.chromium.launch(headless=True)

    context = browser.new_context(
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36",
        locale="en-US",
        color_scheme="light",
    )

    page = context.new_page()

    # زيارة الصفحة
    page.goto(url)

    # انتظار تحميل الصفحة
    page.wait_for_load_state("networkidle")

    # جلب HTML
    html = page.content()

    # حفظه في ملف
    with open("fingerprint.html", "w", encoding="utf-8") as f:
        f.write(html)

    browser.close()

print("Fingerprint saved as fingerprint.html")
