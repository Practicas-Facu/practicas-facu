import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for w in (1280,390):
      pg=await b.new_page(viewport={'width':w,'height':900})
      errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(1500)
      await pg.screenshot(path=f's2_home_{w}.png')
      await pg.click('[data-m=fisiopato]'); await pg.wait_for_timeout(1500)
      await pg.screenshot(path=f's2_fp_{w}.png',full_page=True)
      await pg.click('.chip[data-v=ms]'); await pg.click('[data-mode=free]'); await pg.wait_for_timeout(200)
      await pg.click('#opts .opt >> nth=0'); await pg.click('#opts .opt >> nth=2'); await pg.click('#chk'); await pg.wait_for_timeout(200)
      await pg.screenshot(path=f's2_ms_{w}.png',full_page=True)
      await pg.click('#quit'); await pg.click('#again')
      await pg.click('.chip[data-v=ms]'); await pg.click('.chip[data-v=open]'); await pg.click('.chip[data-v=F]'); await pg.click('[data-mode=free]'); await pg.wait_for_timeout(200)
      for i in range(8):
        txt=await pg.inner_text('#card')
        await pg.click('#show'); await pg.wait_for_timeout(100)
        if await pg.query_selector('.kp'): break
        await pg.click('[data-g="1"]')
      await pg.screenshot(path=f's2_kp_{w}.png',full_page=True)
      await pg.click('.tab[data-v=teoria]'); await pg.wait_for_timeout(200)
      await pg.click('.toc button >> nth=0'); await pg.click('details.ficha >> nth=0'); await pg.wait_for_timeout(100)
      await pg.screenshot(path=f's2_th_{w}.png')
      btns=await pg.query_selector_all('.toc button'); await btns[-1].click(); await pg.wait_for_timeout(100)
      await pg.screenshot(path=f's2_cmp_{w}.png')
      await pg.click('.tab[data-v=buscar]'); await pg.fill('#qs','barrett'); await pg.wait_for_timeout(3000)
      await pg.screenshot(path=f's2_bus_{w}.png')
      await pg.click('.tab[data-v=practicar]'); await pg.wait_for_timeout(200)
      await pg.click('#exl button >> nth=0'); await pg.wait_for_timeout(200)
      await pg.screenshot(path=f's2_ex_{w}.png')
      print(w,errs)
    await b.close()
asyncio.run(main())
