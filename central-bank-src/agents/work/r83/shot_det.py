import asyncio, sys
from playwright.async_api import async_playwright
# usage: shot_det.py "<js to open a box>" out_prefix [fold index to open]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg = await b.new_page(viewport={"width":1500,"height":1300})
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("file:///root/cb/dist/central_bank_independence.html"); await pg.wait_for_timeout(9000)
        await pg.evaluate(sys.argv[1]); await pg.wait_for_timeout(2500)
        await pg.evaluate("(()=>{const d=document.querySelector('#det');d.style.maxHeight='1150px';d.style.top='60px';const f=document.querySelector('#detBody details.fold');if(f)f.scrollIntoView();})()")
        await pg.wait_for_timeout(500)
        await (await pg.query_selector("#det")).screenshot(path=sys.argv[2]+"a.png")
        if len(sys.argv)>3:
            await pg.evaluate("(()=>{const f=document.querySelectorAll('#detBody details.fold')[%s];f.open=true;f.scrollIntoView();})()"%sys.argv[3])
            await pg.wait_for_timeout(400)
            await (await pg.query_selector("#det")).screenshot(path=sys.argv[2]+"b.png")
        print("ERRORS:",errs); await b.close()
asyncio.run(main())
