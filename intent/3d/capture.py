import os, sys, time, subprocess, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
PAGE = ROOT.parents[1] / "web" / "intent-3d.html"
THREE = ROOT / "node_modules/three"   # npm i three@0.160.0 in this folder
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
W, H = 1920, 1080

def open_page(p):
    b = p.chromium.launch(executable_path=CHROME,
                          args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
    def route(r):
        url = r.request.url
        rel = url.split("three@0.160.0/", 1)[1]
        r.fulfill(path=str(THREE / rel), content_type="application/javascript")
    pg.route("**/cdn.jsdelivr.net/npm/three@0.160.0/**", route)
    pg.goto(PAGE.as_uri() + "?capture=1")
    pg.wait_for_function("window.READY === true", timeout=60000)
    return b, pg

def stills(times, out):
    with sync_playwright() as p:
        b, pg = open_page(p)
        for t in times:
            pg.evaluate(f"renderAt({t})")
            pg.screenshot(path=f"{out}/still_{t:05.1f}.jpg", type="jpeg", quality=92)
        b.close()

def scene(t0, t1, path, fps=30):
    n = round((t1 - t0) * fps)
    tmp = path.replace(".mp4", ".part.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", tmp],
                          stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b, pg = open_page(p)
        st = time.time()
        for i in range(n):
            pg.evaluate(f"renderAt({t0 + i / fps})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
            if i % 150 == 0:
                print(path, i, n, round(time.time() - st, 1), flush=True)
        b.close()
    ff.stdin.close()
    if ff.wait() == 0:
        pathlib.Path(tmp).rename(path)

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        stills([float(x) for x in sys.argv[3:]], sys.argv[2])
    else:
        scene(float(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
