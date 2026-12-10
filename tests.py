from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json,os,sys
from playwright.sync_api import sync_playwright,expect
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*_):pass
with ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=Path(__file__).resolve().parent)) as s:
 Thread(target=s.serve_forever,daemon=True).start()
 origin=f'http://127.0.0.1:{s.server_port}'
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_EXECUTABLE'),headless=True)
  for width in (390,1280):
   page=browser.new_page(viewport={'width':width,'height':900},accept_downloads=True)
   errors,req=[],[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:req.append(r.url))
   page.goto(origin);assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
   expect(page.get_by_text('Educational simulator only.')).to_be_visible()
   expect(page.locator('#directory li')).to_have_count(6)
   page.locator('#group').select_option('B+');page.locator('#area').select_option('Garden District')
   expect(page.locator('#count')).to_contain_text('No consented fictional records')
   page.get_by_role('checkbox',name='Demo 03 consent').check()
   expect(page.locator('#directory li')).to_have_text('Demo 03 · B+ · Garden District')
   page.get_by_role('checkbox',name='Demo 03 consent').uncheck()
   expect(page.locator('#directory li')).to_have_count(0)
   page.get_by_role('checkbox',name='Demo 03 consent').check()
   with page.expect_download() as info:page.locator('#download').click()
   raw=Path(info.value.path()).read_text();obj=json.loads(raw)
   assert obj['education_only'] and obj['simulated_consent_enabled']==7 and 'Demo' not in raw and 'B+' not in raw
   if len(sys.argv)>1:page.screenshot(path=sys.argv[1]+f'/interface-{width}.png',full_page=True)
   page.locator('#reset').click();expect(page.locator('#directory li')).to_have_count(6)
   page.get_by_role('checkbox',name='Demo 01 consent').uncheck()
   expect(page.locator('#directory li')).to_have_count(5)
   page.reload();expect(page.locator('#directory li')).to_have_count(6)
   assert page.evaluate('localStorage.length===0') and not errors and all(x.startswith(origin) for x in req)
   print(f'PASS {width}px: exact fictional filters, consent gates, aggregate counts, reset, no saved data or external requests')
   page.close()
  browser.close()
