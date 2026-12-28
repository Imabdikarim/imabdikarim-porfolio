"""Browser smoke test; run npm run dev -- --host 127.0.0.1 --port 4173 first."""
from playwright.sync_api import sync_playwright
import re, os
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'), args=['--no-sandbox','--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader','--no-zygote'])
    page=browser.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce')
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    # Exercise reliable fallback without depending on external network.
    page.route('https://laravel-setup.wasmer.app/**',lambda route:route.abort())
    page.goto('http://127.0.0.1:4173/')
    page.get_by_role('heading',name='I build interfaces that move.').wait_for()
    page.screenshot(path='../home-desktop.png')
    assert page.locator('.work-item').count()==3
    page.get_by_role('button',name='Mobile',exact=True).click()
    assert page.locator('.work-item').count()==1
    page.get_by_role('button',name='View Fresh Bowl').click()
    assert page.locator('dialog[open]').get_by_role('heading',name='Fresh Bowl').is_visible()
    page.get_by_role('button',name='Close project').click()
    page.get_by_role('button',name='All',exact=True).click()
    page.get_by_role('button',name='Search pages').click()
    page.get_by_role('textbox',name='Search sections').fill('Lab')
    page.locator('dialog').get_by_role('button',name='Lab').click()
    page.wait_for_url('**/lab')
    page.get_by_role('heading',name='Try something.').wait_for()
    assert page.locator('.experiment').count()==25
    page.screenshot(path='../lab-desktop.png')
    page.get_by_role('button',name='Code playground',exact=False).click()
    page.frame_locator('iframe').get_by_role('button',name='Clicked 0 times').click(timeout=15000)
    assert page.frame_locator('iframe').get_by_role('button',name='Clicked 1 times').is_visible()
    page.locator('.playground').get_by_role('button',name='CSS',exact=True).click()
    assert page.locator('.cm-editor').is_visible()
    page.get_by_role('button',name='Mobile',exact=True).click()
    assert page.locator('iframe').evaluate('(e)=>e.style.width')=='375px'
    page.get_by_role('button',name='Close experiment').click()
    names=['Particle field','3D geometry','Gravity box','Wave interference','Orbital motion','Generative grid','Shape shifter','Easing curve','Spring motion','Magnetic button','Text motion','Gradient builder','Shadow builder','Color palette','JSON formatter','Responsive simulator','CSS grid builder','Contrast checker','Draggable board','Dashboard controls','Animated tabs','Reaction test','Typing test','Stopwatch']
    for name in names:
        page.locator('.experiment').filter(has=page.get_by_role('heading',name=name,exact=True)).click()
        page.locator('.lab-detail').get_by_role('heading',name=name,exact=True).wait_for()
        if name=='JSON formatter':
            page.get_by_role('button',name='Format',exact=True).click()
            assert page.get_by_text('Valid JSON',exact=True).is_visible()
        elif name=='Reaction test':
            page.get_by_role('button',name='Start test').click()
            page.get_by_role('button',name='Tap now!').click(timeout=6000)
            assert re.search(r'\d+ ms',page.locator('.reaction').inner_text())
        elif name=='Stopwatch':
            page.get_by_role('button',name='Start',exact=True).click()
            page.get_by_role('button',name='Lap',exact=True).click()
            assert page.locator('.laps li').count()==1
        elif name=='3D geometry':
            page.locator('.three-host canvas').wait_for(timeout=15000)
        elif name=='Typing test':
            page.get_by_role('textbox',name='Type the phrase').fill('Good interfaces make complex tasks feel simple.')
            assert page.get_by_text('Finished!',exact=True).is_visible()
        elif name=='Draggable board':
            page.get_by_role('combobox',name='Move Sketch interface').select_option('2')
            assert page.locator('.board > div').nth(2).get_by_text('Sketch interface').is_visible()
        page.get_by_role('button',name='Close experiment').click()
        page.locator('.lab-detail').wait_for(state='hidden')
    page.get_by_role('navigation').get_by_role('link',name='Contact').click()
    page.get_by_role('heading',name='Let’s talk.').wait_for()
    page.get_by_label('Your name').fill('Test User')
    page.get_by_label('Email address').fill('test@example.com')
    page.get_by_label('Message').fill('Test message for local preview')
    page.get_by_role('button',name='Review message').click()
    assert page.locator('.message-review').get_by_text('Test message for local preview',exact=False).is_visible()
    page.get_by_role('button',name='Edit').click()
    assert page.get_by_label('Message').input_value()=='Test message for local preview'
    page.screenshot(path='../contact-desktop.png')
    # Mobile smoke tests across all routes and no page-level horizontal overflow.
    mobile=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce')
    mobile.on('pageerror',lambda e:errors.append(str(e)))
    mobile.route('https://laravel-setup.wasmer.app/**',lambda route:route.abort())
    for path in ['/','/lab','/contact']:
        mobile.goto('http://127.0.0.1:4173'+path)
        mobile.locator('h1').wait_for()
        assert mobile.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),path
    mobile.goto('http://127.0.0.1:4173/')
    mobile.locator('h1').wait_for()
    mobile.screenshot(path='../home-mobile.png')
    mobile.get_by_role('button',name='Toggle navigation').click()
    mobile.get_by_role('navigation').get_by_role('link',name='Lab').click()
    mobile.get_by_role('heading',name='Try something.').wait_for()
    assert mobile.locator('.experiment').count()==25
    assert not errors,errors
    print('PASS: three routes, 25 lab experiments, project filtering/dialog, search, code execution, responsive preview, 3D, JSON, reaction, typing, stopwatch and drag controls, contact review, mobile navigation and overflow; no uncaught page errors.')
    browser.close()
