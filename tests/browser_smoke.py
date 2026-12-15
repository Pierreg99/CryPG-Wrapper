import functools
import pathlib
import threading
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright,expect
root=pathlib.Path(__file__).resolve().parents[1]
handler=functools.partial(SimpleHTTPRequestHandler,directory=str(root))
with ThreadingHTTPServer(("127.0.0.1",0),handler) as server:
    thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch(headless=True)
            page=browser.new_page()
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            page.route("**/*",lambda route:route.continue_() if route.request.url.startswith(f"http://127.0.0.1:{server.server_port}/") else route.abort())
            page.goto(f"http://127.0.0.1:{server.server_port}/studio/")
            assert page.locator("html").get_attribute("lang")=="en"
            page.get_by_label("Node type").focus()
            expect(page.get_by_label("Node type")).to_be_focused()
            page.get_by_label("Node type").select_option("source")
            page.get_by_role("button",name="Add node").focus()
            page.keyboard.press("Enter")
            page.get_by_label("Node type").select_option("output")
            page.get_by_role("button",name="Add node").click()
            page.get_by_label("From").select_option("n1")
            page.get_by_label("To").select_option("n2")
            page.get_by_role("button",name="Connect").click()
            expect(page.locator("#graph-result")).to_have_text("n1 → n2")
            expect(page.get_by_role("img",name="Pipeline graph")).to_be_visible()
            assert page.locator("#graph-result").get_attribute("aria-live")=="polite"
            page.get_by_label("From").select_option("n2")
            page.get_by_label("To").select_option("n1")
            page.get_by_role("button",name="Connect").click()
            expect(page.locator("#graph-result")).to_have_text("Cycle")
            page.get_by_role("button",name="Export project").click()
            expect(page.locator("#project-status")).to_have_text("Exported")
            page.get_by_role("button",name="Reset").click()
            page.get_by_role("button",name="Import project").click()
            expect(page.locator("#graph-result")).to_have_text("n1 → n2")
            expect(page.locator("#project-status")).to_have_text("Imported")
            page.locator("#wasm-file").set_input_files(str(root/"target/wasm32-unknown-unknown/debug/wrapper_core.wasm"))
            page.get_by_role("button",name="Run local add").click()
            expect(page.locator("#wasm-result")).to_have_text("42",timeout=8000)
            page.get_by_role("button",name="Probe graphics").click()
            result=page.locator("#graphics-result").inner_text()
            assert result in ("WEBGL2 · PASS · hardware UNKNOWN","CPU_REFERENCE · FALLBACK · hardware UNKNOWN"),result
            print("Graphics probe backend:",result)
            page.get_by_label("Project JSON").focus()
            expect(page.get_by_label("Project JSON")).to_be_focused()
            page.set_viewport_size({"width":360,"height":800})
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"),"mobile horizontal overflow"
            assert not errors,errors
            browser.close()
    finally:server.shutdown();thread.join(4)
print("Chromium graph and trusted WASM smoke passed")
