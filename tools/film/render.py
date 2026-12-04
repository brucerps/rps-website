"""Render the service films: python3 tools/film/render.py <slug> [<slug>...]  (or 'test' for preview frames)
Frames go to /tmp/frames/<slug>/, the film to assets/services/<slug>.mp4 with the old film's music."""
import asyncio, json, os, subprocess, sys
from playwright.async_api import async_playwright
FPS, DUR = 30, 30
DATA = json.load(open('/tmp/filmdata.json', encoding='utf-8'))
HTML = 'file://' + os.path.abspath('tools/film/film.html')

async def render(slug, times=None):
    out = f'/tmp/frames/{slug}'; os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1920, 'height': 1080})
        await pg.add_init_script('window.FILM = ' + json.dumps(dict(DATA, slug=slug), ensure_ascii=False) + ';')
        await pg.goto(HTML); await pg.evaluate('window.ready'); await pg.wait_for_timeout(500)
        frames = times if times is not None else [i / FPS for i in range(FPS * DUR)]
        for n, t in enumerate(frames):
            await pg.evaluate(f'render({t})')
            await pg.screenshot(path=f'{out}/{n:04d}.jpg', type='jpeg', quality=92)
        await b.close()

def encode(slug):
    old = f'assets/services/{slug}.mp4'; tmp = f'/tmp/frames/{slug}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'/tmp/frames/{slug}/%04d.jpg', '-i', old,
                    '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p',
                    '-c:a', 'copy', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, old)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'/tmp/frames/{slug}/0090.jpg', '-q:v', '3', f'assets/services/{slug}.jpg'], check=True)

if __name__ == '__main__':
    args = sys.argv[1:]
    if args[0] == 'test':
        asyncio.run(render('brand-consultancy', times=[1.0, 3.5, 6.0, 9.5, 24.0, 27.5]))
    else:
        for s in args:
            asyncio.run(render(s)); encode(s); print('done', s, flush=True)
