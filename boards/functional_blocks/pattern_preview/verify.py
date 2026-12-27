from pathlib import Path

from playwright.sync_api import sync_playwright

out = Path("report/functional_blocks/proposals/patterns").resolve()
with sync_playwright() as tool:
    b = tool.chromium.launch(channel="msedge", headless=True)
    page = b.new_page(viewport=dict(width=1200, height=615))

    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto((out / "explorer.html").as_uri())
    page.set_viewport_size(dict(width=1280, height=900))
    page.context.set_offline(True)
    for k, count, parts in [("9cb623", 4, 4), ("178a0c", 13, 24), ("5fe10d", 15, 23)]:
        page.set_default_timeout(3500)
        page.locator('[data-key="' + k + '"]').click()
        assert page.locator("#paths [data-row]").count() == count
        for i in range(4):
            page.locator("#buttons button").nth(i).click()
            page.mouse.move(0, 0)
            s = page.locator("svg")
            if i >= 2:
                assert s.locator('[data-id^="B"]:not([data-id*="."])').count() == count
            if i == 3:
                assert s.locator('[data-id*="."]').count() == parts
            (out / f"{k}-square-{i}.svg").write_text(
                s.evaluate("e=>new XMLSerializer().serializeToString(e)"),
                encoding="utf8",
            )
            s.screenshot(path=str(out / f"{k}-square-{i}.png"))
            if i == 3 and k == "5fe10d":
                page.screenshot(path=str(out / "screen.png"))
        page.locator("#buttons button").nth(1).click()
        for j in range(page.locator('svg [data-id^="m"]').count()):
            page.locator('svg [data-id="m' + str(j) + '"]').click()
        assert page.locator("[aria-pressed=true]").last.inner_text() == "Blocks"
        for a in page.locator('svg [data-id^="B"]:not([data-id*="."])').all():
            bid = a.get_attribute("data-id")
            a.hover(position={"x": 6, "y": 6})
            assert (
                page.locator("#live").inner_text()
                == bid
                + " · "
                + page.locator('[data-row="' + bid + '"] code').inner_text()
            )
            a.click(position={"x": 6, "y": 6})
            assert (
                page.locator('#detail a[href*="github.io"]')
                .get_attribute("href")
                .endswith("functional_blocks.html#" + bid)
            )
        assert page.locator("[aria-pressed=true]").last.inner_text() == "Components"
        for a in page.locator('svg [data-id*="."]').all():
            a.click(position={"x": 6, "y": 6})
            assert (
                page.locator("details.part[open] summary b").inner_text()
                == a.get_attribute("data-id").split(".")[1]
            )
        for row in page.locator("[data-row]").all():
            name = row.get_attribute("data-row")
            assert row.locator("code").inner_text() in page.locator(
                '[data-tax="' + name + '"] text'
            ).evaluate_all("els=>els.map(t=>t.textContent).join('')")
        for j in range(page.locator("svg [data-id^=m]").count()):
            page.evaluate("i=>{zoom=i;picture()}", j)
            assert page.evaluate("""()=>board.modules[zoom].ids.every(id=>board.blocks[id].parts.every(p=>{
   const a=document.querySelector((p.part?'[data-tax="':'[data-id="')+id+'.'+p.ref+'"]');
   return [...a.querySelectorAll('text')].map(t=>t.textContent).join('').includes(p.part||p.value+' · unmatched')
   }))""")
        page.evaluate("()=>{zoom=-1;picture()}")
        print(k, count, parts, "OK")
    page.set_viewport_size(dict(width=390, height=844))
    page.locator('svg [data-id="B6.U1"]').click()
    assert page.evaluate("document.body.scrollWidth<=innerWidth")
    assert (
        page.locator('#detail details[open] a[href^="https://oom.lt"]')
        .get_attribute("href")
        .startswith("https://oom.lt/electronic_ic")
    )
    page.set_viewport_size(dict(width=1280, height=900))
    page.locator("#buttons button").nth(1).click()
    page.locator('[data-id="m1"]').press("Enter")
    page.locator('[data-id="B6"]').press("Enter")
    page.locator('[data-id="B6.U1"]').press("Enter")
    assert page.locator("details[open] summary b").inner_text() == "U1"
    page.mouse.move(0, 0)
    page.locator("svg").screenshot(path=str(out / "power.png"))
    page.locator("[data-zoom]").click()
    page.mouse.move(0, 0)
    page.locator("svg").screenshot(path=str(out / "power-detail.png"))
    assert (
        "electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3"
        in page.locator('[data-tax="B6.U1"] text').evaluate_all(
            "els=>els.map(t=>t.textContent).join('')"
        )
    )
    (out / "power-detail.svg").write_text(
        page.locator("svg").evaluate("e=>new XMLSerializer().serializeToString(e)"),
        encoding="utf8",
    )
    assert page.locator('[data-tax="B6.U1"] a').count() >= 7
    assert (
        page.locator('[data-tax="B6"] a')
        .nth(1)
        .get_attribute("href")
        .endswith("/functional_block/power_supply")
    )
    page.locator('[data-tax="B6.U1"] a').nth(1).click()
    assert page.locator("#components h2").inner_text() == "electronic ic"
    page.locator("#back").click()
    print(errors)
    assert not errors
    for name, files in [
        ("inside", ["5fe10d-square-1", "power", "5fe10d-square-3"]),
        ("compare", [x + "-square-3" for x in ["9cb623", "178a0c", "5fe10d"]]),
    ]:
        page.set_viewport_size(dict(width=1680, height=560))
        page.set_content(
            '<body style="margin:0;display:flex;align-items:center;justify-content:space-evenly;background:#f7f7f5">'
            + "".join(
                '<img style="width:544px;height:544px" src="'
                + (out / (file + ".png")).as_uri()
                + '">'
                for file in files
            )
        )
        assert page.evaluate("Array.from(document.images).every(i=>i.naturalWidth>0)")
        page.screenshot(path=str(out / (name + ".png")))
    b.close()
