"""Renders the still hero image, favicons and sharing image from the live site artwork.
Needs a running local server and Playwright: python tools/render_images.py"""
import base64, io, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

root = pathlib.Path(__file__).resolve().parent.parent / "static/img"
with sync_playwright() as pw:
    browser = pw.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 1600, "height": 1100}, device_scale_factor=1.5, reduced_motion="reduce")
    page.on("console", lambda m: print("console:", m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: print("pageerror:", e))
    page.add_init_script("document.addEventListener('DOMContentLoaded',()=>document.querySelector('[data-stack]')?.setAttribute('data-capture',''))")
    page.goto("http://127.0.0.1:8000/")
    page.wait_for_selector(".stack.is-live", timeout=60000)
    page.evaluate("()=>{const a=document.querySelector('[data-stack]').stackApi;a.state.t=0;a.draw()}")
    data = page.evaluate("document.querySelector('.stack canvas').toDataURL('image/png')").split(",")[1]
    still = Image.open(io.BytesIO(base64.b64decode(data)))
    for size in (500, 900):
        still.resize((size, size), Image.LANCZOS).save(root / f"hero-stack-{size}.webp", quality=86, method=6)
    for name, size in (("favicon-32", 32), ("apple-touch-icon", 180)):
        p = browser.new_page(viewport={"width": size, "height": size})
        p.set_content(f'<body style="margin:0">{(root / "favicon.svg").read_text()}')
        p.screenshot(path=root / f"{name}.png", omit_background=True)
    p = browser.new_page(viewport={"width": 1200, "height": 630})
    p.goto("http://127.0.0.1:8000/")
    p.set_content('''<link rel="stylesheet" href="/static/css/site.css"><body style="width:1200px;height:630px;overflow:hidden;position:relative">
      <div style="position:absolute;left:72px;top:150px;width:600px"><h1 style="font-size:104px;line-height:.98;letter-spacing:-.03em">Purva Agrawal</h1>
      <p style="font-size:34px;margin-top:28px;color:#6A4A91;font-weight:600">UI/UX Designer</p></div>
      <img src="/static/img/hero-stack-900.webp" style="position:absolute;right:-10px;top:-10px;width:650px">''')
    p.wait_for_timeout(800)
    p.screenshot(path=root / "og.png")
    browser.close()
