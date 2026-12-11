import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg = await b.new_page(viewport={"width":1500,"height":900}); errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("file:///root/cb/dist/central_bank_independence.html"); await pg.wait_for_timeout(9000)
        # drag the key's bottom-right corner, and the right box's bottom-left corner
        r = await pg.evaluate("(()=>{const r=document.querySelector('#key .rz-se').getBoundingClientRect();return [r.x+5,r.y+5]})()")
        await pg.mouse.move(*r); await pg.mouse.down(); await pg.mouse.move(r[0]+120, r[1]-200, steps=8); await pg.mouse.up()
        r = await pg.evaluate("(()=>{const r=document.querySelector('#side .rz-sw').getBoundingClientRect();return [r.x+5,r.y+5]})()")
        await pg.mouse.move(*r); await pg.mouse.down(); await pg.mouse.move(r[0]-150, r[1]-100, steps=8); await pg.mouse.up()
        await pg.wait_for_timeout(1500)
        print(await pg.evaluate("[document.querySelector('#key').getBoundingClientRect().width,document.querySelector('#key').getBoundingClientRect().height,document.querySelector('#side').getBoundingClientRect().width,document.querySelector('#side').getBoundingClientRect().height]"))
        await pg.screenshot(path="/root/cb/shots/u0.png")
        # switch to the bioluminescent basemap and open a pattern; screenshot just before and after the box opens
        await pg.evaluate("(()=>{const x=[...document.querySelectorAll('#trBody label')].find(l=>/Biolum/.test(l.textContent));x&&x.click()})()")
        await pg.wait_for_timeout(3000)
        await pg.evaluate("document.querySelector('[data-pat=\"pat_finance-revolving-door\"]').click()")
        await pg.wait_for_timeout(700); await pg.screenshot(path="/root/cb/shots/u1.png")
        await pg.wait_for_timeout(2500); await pg.screenshot(path="/root/cb/shots/u2.png")
        # back to a country, then Back returns to the pattern
        await pg.evaluate("T.select('JPN')"); await pg.wait_for_timeout(2500)
        await pg.evaluate("document.querySelector('#detBack').click()"); await pg.wait_for_timeout(3000)
        print(await pg.evaluate("[document.querySelector('#det').classList.contains('open'), document.querySelector('#detBody h3').textContent]"))
        print("ERRORS:",errs); await b.close()
asyncio.run(main())
