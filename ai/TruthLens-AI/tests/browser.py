from playwright.sync_api import sync_playwright
from pathlib import Path
import os

with sync_playwright() as p:
    b = p.chromium.launch(
        executable_path=os.getenv("CHROME", "/usr/bin/chromium"), args=["--no-sandbox"]
    )
    t = b.new_page(viewport={"width": 1400, "height": 900})
    t.set_default_timeout(6000)
    errors = []
    t.on("pageerror", lambda e: errors.append(str(e)))

    def click(s):
        t.get_by_role("button", name=s, exact=True).first.click()

    def shot(s):
        t.wait_for_timeout(520)
        assert not errors, errors
        assert not t.locator("#err").inner_text(), t.locator("#err").inner_text()
        t.screenshot(path="assets/" + s + ".png")

    t.goto(Path("frontend/TruthLens_AI_Demo.html").resolve().as_uri())
    click("Örnek yükle")
    click("Analizi başlat →")
    t.wait_for_selector(".ring")
    shot("demo")
    t.goto("http://127.0.0.1:8000")
    shot("landing")
    click("Giriş yap" if os.getenv("LOGIN") else "Ücretsiz başla →")
    t.fill("#email", "editor@example.org")
    t.fill("#pwd", "example-testing")
    t.locator("main .primary").click()
    t.wait_for_selector("main .cards")
    click("Analiz")
    shot("analyze")
    for s in [
        "Yeni faiz kararı piyasada hareket yarattı",
        "Şok! İnanılmaz gelişme! Ay Dünya etrafında döner",
        "Dünya Güneş etrafında döner",
        "Lig maç sonuçları bugün açıklandı",
        "Dünya'nın iki doğal uydusu vardır",
    ]:
        click("Analiz")
        t.fill("#news", s)
        click("Analizi başlat →")
        t.wait_for_selector(".ring")
    shot("result")
    click("Detaylar")
    shot("details")
    click("Lens AI")
    t.fill("#question", "Hangi kaynak var?")
    click("Sor")
    t.wait_for_function("document.querySelector('#reply').textContent.includes('nasa')")
    shot("chat")
    click("İstatistikler")
    shot("dashboard")
    click("Modeller")
    shot("models")
    click("◐")
    click("Analiz")
    shot("dark")
    t.set_viewport_size({"width": 390, "height": 844})
    shot("mobile")
    assert t.evaluate("document.body.scrollWidth") <= 390
    print("PASS browser flow")
