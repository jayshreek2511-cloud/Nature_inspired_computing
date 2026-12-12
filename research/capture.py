import subprocess,sys,os,time
from pathlib import Path
from playwright.sync_api import sync_playwright
os.chdir(Path(__file__).parent)
server=subprocess.Popen([sys.executable,'-m','streamlit','run','project/dashboard.py','--server.headless=true','--server.address=127.0.0.1','--server.port=8569','--browser.gatherUsageStats=false'])
try:
 time.sleep(4)
 with sync_playwright() as p:
  b=p.chromium.launch(channel='chrome',headless=True)
  t=b.new_page(viewport={'width':1240,'height':900},device_scale_factor=2)
  t.goto('http://127.0.0.1:8569')
  for name in ['WOA animation','GWO animation','Benchmark comparison']:
   t.get_by_role('tab',name=name).click()
   t.wait_for_timeout(1100)
   t.screenshot(path=name.split()[0]+'.png')
  t.get_by_role('button',name='Run simulation').click()
  t.get_by_text('Summary statistics',exact=True).wait_for(timeout=130000)
  t.wait_for_timeout(1800)
  print(t.locator('body').inner_text()[-600:])
  t.screenshot(path='dashboard.png')
  t.get_by_text('Convergence',exact=True).evaluate('(e)=>e.scrollIntoView()')
  t.wait_for_timeout(700)
  t.screenshot(path='curve.png')
  b.close()
finally:server.terminate()
