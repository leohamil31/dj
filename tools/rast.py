import asyncio,glob,os
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':660,'height':1020})
    for f in sorted(glob.glob('t/*.svg')):
      await pg.goto('file://'+os.path.abspath(f));await pg.wait_for_timeout(120)
      await pg.screenshot(path=f[:-4]+'.png',omit_background=True)
    await b.close()
asyncio.run(m())
