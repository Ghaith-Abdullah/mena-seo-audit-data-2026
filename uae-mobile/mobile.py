import asyncio,json,sys
from pathlib import Path
from playwright.async_api import async_playwright
import hashlib
async def main():
 async with async_playwright() as pw:
  browser=await pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-dev-shm-usage'])
  sem=asyncio.Semaphore(8)
  async def test(p):
   out=p.with_suffix('.test')
   if out.exists():return
   async with sem:
    meta=json.loads(p.with_suffix('.json').read_text())
    page=await browser.new_page(ignore_https_errors=True,viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,java_script_enabled=False,service_workers='block')
    rows={};done=False
    async def handle(route):
     nonlocal done
     req=route.request
     try:
      if req.resource_type=='document' and not done:
       done=True
       await route.fulfill(status=200,content_type='text/html; charset=utf-8',body=p.read_bytes())
      elif req.resource_type in ['stylesheet','image'] and req.method=='GET' and req.url.startswith('https://'):await route.continue_()
      else:await route.abort()
     except Exception:pass
    await page.route('**/*',handle)
    cd=await page.context.new_cdp_session(page)
    await cd.send('Network.enable')
    def response(e):
     if e['type']=='Image':
      r=e['response']
      rows[e['requestId']]=dict(url=r['url'],mime=r['mimeType'],status=r['status'],size=0)
    def finish(e):
     if e['requestId'] in rows:rows[e['requestId']]['size']=e['encodedDataLength']
    cd.on('Network.responseReceived',response);cd.on('Network.loadingFinished',finish)
    try:
     await page.goto(meta['final'],wait_until='commit',timeout=9000)
     await asyncio.sleep(7)
     links=await page.locator('a[href]').evaluate_all("""es=>es.filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility==='visible').map(e=>e.href)""")
     out.write_text(json.dumps(dict(images=list(rows.values()),links=links)))
    except Exception as e:print(p,str(e)[:70],flush=True)
    finally:await page.context.close()
  await asyncio.gather(*(test(p) for p in sorted(Path('pages').glob('*.html'))))
  await browser.close()
asyncio.run(main())
