import asyncio,glob,sys
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':920,'height':920})
    for f in sorted(glob.glob('*.svg')):
      await pg.goto('file://'+__import__('os').path.abspath(f));await pg.wait_for_timeout(150)
      await pg.screenshot(path=f[:-4]+'.png')
    await b.close()
asyncio.run(m())
