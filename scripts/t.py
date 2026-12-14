import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); 
    for w,name in [(1280,'d'),(390,'m')]:
      pg=await b.new_page(viewport={'width':w,'height':900})
      errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
      await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(1500)
      await pg.screenshot(path=f'/home/claude/build/s_{name}1.png')
      await pg.click('[data-mode=free]'); await pg.wait_for_timeout(300)
      # answer up to 6 cards
      for i in range(6):
        if await pg.query_selector('#opts .opt'):
          await (await pg.query_selector('#opts .opt')).click()
        elif await pg.query_selector('#show'): await pg.click('#show'); await pg.click('[data-g="2"]'); continue
        elif await pg.query_selector('#all'): await pg.click('#all'); await pg.click('[data-g="1"]'); continue
        if i==2: await pg.screenshot(path=f'/home/claude/build/s_{name}2.png',full_page=True)
        if await pg.query_selector('#go'): await pg.click('#go')
      await pg.click('[data-m=analitica2]'); await pg.wait_for_timeout(200)
      await pg.click('#home'); await pg.wait_for_timeout(300)
      await pg.click('[data-m=analitica2]'); await pg.click('[data-mode=free]'); await pg.wait_for_timeout(200)
      if await pg.query_selector('#next1'):
        await pg.click('#next1'); await pg.click('#next1')
      await pg.screenshot(path=f'/home/claude/build/s_{name}3.png',full_page=False)
      for v in ['teoria','progreso','buscar','ajustes']:
        await pg.click(f'.tab[data-v={v}]'); await pg.wait_for_timeout(200)
        if v=='buscar': await pg.fill('#qs','clearance'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'/home/claude/build/s_{name}_{v}.png')
      await pg.click('[data-m=fisiopato]'); await pg.click('.tab[data-v=practicar]'); await pg.wait_for_timeout(200)
      await pg.screenshot(path=f'/home/claude/build/s_{name}_fp.png')
      print(name, errs)
    await b.close()
asyncio.run(main())
