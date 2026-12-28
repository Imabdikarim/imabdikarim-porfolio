"""Motion, theme, API and snippets integration smoke test (preview server running)."""
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox','--no-zygote'])
    page=b.new_page(viewport={'width':1280,'height':800})
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.route('https://laravel-setup.wasmer.app/**',lambda route:route.fulfill(json={'data':[{'id':7,'title':'API test project','category':'Web dashboard','description':'Mock API response for integration test','stack':['Vue'],'live_url':'https://example.com'}]}))
    page.goto('http://127.0.0.1:4173')
    page.get_by_role('heading',name='API test project').wait_for()
    page.wait_for_timeout(1300)
    assert page.locator('.hero-copy h1').evaluate('(e)=>+getComputedStyle(e).opacity')>.99
    page.locator('#services .service').first.scroll_into_view_if_needed()
    page.wait_for_timeout(1500)
    assert page.locator('#services .service').first.evaluate('(e)=>+getComputedStyle(e).opacity')>.99
    old=page.locator('html').get_attribute('data-theme')
    page.get_by_role('button',name='Switch to dark mode' if old=='light' else 'Switch to light mode').click()
    new=page.locator('html').get_attribute('data-theme')
    assert old!=new
    page.reload()
    assert page.locator('html').get_attribute('data-theme')==new
    page.get_by_role('navigation').get_by_role('link',name='Lab').click()
    page.get_by_role('heading',name='Try something.').wait_for()
    page.get_by_role('textbox',name='Search snippets').fill('Responsive')
    assert page.locator('.snippet').count()==1
    page.get_by_role('button',name='Search pages').click()
    page.get_by_role('textbox',name='Search sections').fill('How I work')
    page.locator('dialog').get_by_role('button',name='How I work').click()
    page.wait_for_url('**/#process')
    page.wait_for_timeout(1600)
    assert abs(page.locator('#process').bounding_box()['y']-88)<100
    assert not errors,errors
    print('PASS: mocked API data, GSAP hero and scroll reveal, theme persistence, snippet search and cross-route anchor navigation.')
    b.close()
