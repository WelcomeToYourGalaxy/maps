# Screenshots the built page on each basemap: python3 shotbases.py [prefix]
import asyncio, sys
from playwright.async_api import async_playwright
pre = sys.argv[1] if len(sys.argv) > 1 else "b"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg = await b.new_page(viewport={"width":1500,"height":900})
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("file:///root/cb/dist/central_bank_independence.html"); await pg.wait_for_timeout(15000)
        for k in ["satellite","atlas","night","hell","outlines"]:
            await pg.evaluate("k => { const i=document.querySelector('input[name=basemap][value='+k+']'); i.click(); i.dispatchEvent(new Event('change',{bubbles:true})); }", k)
            await pg.wait_for_timeout(9000)
            await pg.screenshot(path=f"/root/cb/shots/{pre}_{k}.png")
        print("ERRORS:",errs); await b.close()
asyncio.run(main())
