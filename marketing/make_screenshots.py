# Makes every store screenshot from web/index.html with a headless browser.
#   pip install playwright && python -m playwright install chromium
#   python marketing/make_screenshots.py
import asyncio, os, random
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
PAGE = 'file://' + os.path.join(ROOT, '..', 'web', 'index.html')

# Trophies shown as unlocked on the trophies shot, to show what earning them looks like
DEMO_TROPHIES = ['first', 'all', 'snake20', 'ttt', 'four', 'ms', 'mole30', 'share', 'daily', 'blocks500', 'sort10', 'dance10']

SETS = {
    # folder, viewport, scale, shots
    'play':   ('screenshots', (540, 960), 2, ['store', 'sort', 'blocks', 'dance', 'mole', 'four', 'store-ar-dark', 'mem-ar']),
    'iphone': ('app-store',   (440, 956), 3, ['store', 'sort', 'blocks', 'dance', 'trophies', 'four']),
    'ipad':   ('app-store',   (1032, 1376), 2, ['store', 'sort', 'blocks', 'trophies']),
}


async def new_page(browser, vp, scale, lang='en', dark=False, trophies=None):
    pg = await browser.new_page(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=scale)
    theme = 'dark' if dark else 'light'
    init = f"localStorage.setItem('bg.lang','{lang}');localStorage.setItem('bg.set',JSON.stringify({{sound:false,vibe:false,theme:'{theme}'}}));"
    if trophies:
        init += "localStorage.setItem('bg.tro',JSON.stringify(" + str({k: 1 for k in trophies}).replace("'", '"') + "));"
    await pg.add_init_script(init)
    await pg.goto(PAGE)
    await pg.wait_for_timeout(400)
    return pg


async def shot(browser, vp, scale, name, path):
    random.seed(4)
    lang = 'ar' if name.endswith('-ar') or '-ar-' in name else 'en'
    dark = 'dark' in name
    pg = await new_page(browser, vp, scale, lang, dark, DEMO_TROPHIES if name == 'trophies' else None)
    game = name.split('-')[0]
    if game == 'trophies':
        await pg.click('#tro')
    elif game != 'store':
        if game == 'sort':
            await pg.evaluate("localStorage.setItem('bg.sort','7')")  # a level with 6 colours looks richer
        await pg.evaluate(f"open('{game}')")
        await pg.wait_for_timeout(500)
    if game == 'mole':
        for _ in range(14):
            await pg.wait_for_timeout(260)
            for bt in await pg.query_selector_all('.mole button'):
                if (await bt.inner_text()).strip() in ('🐹', '🌟'):
                    await bt.dispatch_event('pointerdown')
    elif game == 'four':
        for c in [3, 2, 4, 3]:
            await (await pg.query_selector_all('.c4 button'))[35 + c].click()
            await pg.wait_for_timeout(800)
    elif game == 'g2048':
        for _ in range(70):
            await pg.keyboard.press(random.choice(['ArrowDown', 'ArrowLeft', 'ArrowDown', 'ArrowRight', 'ArrowLeft']))
    elif game == 'blocks':
        # place pieces by tapping a piece, then the first square where it fits
        for _ in range(9):
            for k in range(3):
                slot = pg.locator('.bslot').nth(k)
                if await slot.locator('.bpiece').count() == 0:
                    continue
                await slot.click()
                for i in range(64):
                    await pg.locator('.bb div').nth(i).click()
                    if await pg.locator('.bslot.sel').count() == 0:
                        break
                break
            if await pg.locator('.ov').count():
                break
    elif game == 'dance':
        # wait for the first flower to light up during "Watch…"
        await pg.evaluate("document.getElementById('toast').style.display='none'")
        await pg.wait_for_selector('.dance button.lit', timeout=5000)
        await pg.wait_for_timeout(60)
        await pg.screenshot(path=path)
        await pg.close()
        return
    elif game == 'sort':
        await pg.locator('.tube').nth(0).click()  # show a jar picked up
    elif game == 'ms':
        await (await pg.query_selector_all('.ms button'))[40].click()
    elif game == 'fl':
        for _ in range(5):
            await pg.keyboard.press('Space')
            await pg.wait_for_timeout(560)
        await pg.keyboard.press('Space')
    elif game == 'mem':
        bs = await pg.query_selector_all('.mem button')
        for i in [0, 1, 5, 9]:
            await bs[i].click()
            await pg.wait_for_timeout(120)
    await pg.wait_for_timeout(300)
    # Hide toasts and game-over cards so the shot shows the game itself
    await pg.evaluate("document.querySelectorAll('.ov').forEach(o=>o.remove());document.getElementById('toast').classList.remove('on')")
    await pg.wait_for_timeout(400)
    await pg.screenshot(path=path)
    await pg.close()


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for key, (folder, vp, scale, names) in SETS.items():
            os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
            for i, name in enumerate(names, 1):
                prefix = '' if key == 'play' else key + '-'
                path = os.path.join(ROOT, folder, f'{prefix}{i:02d}-{name}.png')
                await shot(b, vp, scale, name, path)
                print(path)
        await b.close()

asyncio.run(main())
