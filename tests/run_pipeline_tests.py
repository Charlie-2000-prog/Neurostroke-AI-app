"""Run each test image through the app's own analyzeUploadedImage() in headless Chrome.

Usage:
  python3 generate_test_images.py
  python3 run_pipeline_tests.py            (needs: pip install playwright && playwright install chromium)
Writes results.json and prints a summary table.
"""
import asyncio, base64, json
from pathlib import Path
from playwright.async_api import async_playwright

HERE = Path(__file__).parent
APP = (HERE.parent / "index.html").resolve().as_uri()
EXPECT = {  # what a correct pipeline should do with each input
    "01_dark_lesion": "lesion", "02_bright_lesion": "lesion", "03_no_lesion": "none",
    "04_small_lesion": "lesion", "05_low_contrast_noisy": "lesion", "06_large_2048": "lesion",
    "07_tiny_64": "lesion", "08_blank_black": "reject", "09_random_noise": "reject",
}

JS = """async (uri) => {
  const img = new Image(); img.src = uri; await img.decode();
  const t0 = performance.now();
  try {
    const r = analyzeUploadedImage(img);
    return { ok: true, ms: Math.round(performance.now() - t0), detected: !!(r.region && r.region.detected),
             kind: r.region ? r.region.kind : null, category: r.pr.category, urgency: r.pr.urgency,
             risk: Math.round(r.pr.risk * 100) / 100 };
  } catch (e) { return { ok: false, ms: Math.round(performance.now() - t0), error: String(e.message || e) }; }
}"""


async def main():
    images = sorted((HERE / "images").glob("*.png"))
    if not images:
        raise SystemExit("No images found: run generate_test_images.py first.")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        await page.goto(APP)
        await page.wait_for_timeout(500)
        results = []
        for f in images:
            uri = "data:image/png;base64," + base64.b64encode(f.read_bytes()).decode()
            r = await page.evaluate(JS, uri)
            r["image"], r["expected"] = f.stem, EXPECT.get(f.stem)
            results.append(r)
        await browser.close()

    print(f"{'image':24} {'expected':8} {'outcome':40} ms")
    for r in results:
        outcome = (f"{r['category']} / {r['urgency']} / {r['kind'] or 'no region'}" if r["ok"] else f"rejected: {r['error'][:30]}")
        print(f"{r['image']:24} {r['expected']:8} {outcome:40} {r['ms']}")
    print("page errors:", errors or "none")
    (HERE / "results.json").write_text(json.dumps({"results": results, "page_errors": errors}, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
