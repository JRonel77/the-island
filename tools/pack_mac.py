"""Packs the game as a Mac app: python3 tools/pack_mac.py <electron darwin zip> <empty work folder on the Mac's own disk> [arm64 or x64]
Result: send/The Island for Mac (Apple silicon).zip or (Intel).zip. The seal is made on this Mac without an Apple account, so macOS asks before the first start."""
import sys, plistlib, shutil, pathlib, subprocess, time
from art_appicon import at, png
ROOT = pathlib.Path(__file__).resolve().parent.parent; NAME, VER = 'The Island', '0.4.0'; t0 = time.time(); run = lambda *a: subprocess.run([str(x) for x in a], check=True)
README = """THE ISLAND

1. Unzip, then drag "The Island" into your Applications folder.
2. Double-click it. The first time, macOS says it could not check the app,
   because it does not come from the App Store or a registered developer.
   Click "Done", not "Move to Trash".
3. If you got it from someone you trust: open System Settings, Privacy & Security,
   scroll down to "The Island" and click "Open Anyway".
   (On macOS 13 or 14: right-click the app, choose Open, then Open again.)
   This is needed only once.

H opens the menu with all keys. The game saves itself. It needs no internet.
For macOS 13 or newer, on a Mac with %s.
"""
if __name__ == '__main__':
    SRC, WORK = map(pathlib.Path, sys.argv[1:3]); arch = sys.argv[3] if len(sys.argv) > 3 else 'arm64'; kind, chip = dict(arm64=('Apple silicon', 'an Apple chip (M1 or newer)'), x64=('Intel', 'an Intel chip'))[arch]
    WORK.mkdir(parents=True, exist_ok=True); assert not any(WORK.iterdir()), 'work folder is not empty'; raw = WORK/'electron'; box = WORK/(NAME+' for Mac'); box.mkdir(); run('ditto', '-xk', SRC, raw)
    app = box/(NAME+'.app'); (raw/'Electron.app').rename(app); C = app/'Contents'; res = C/'Resources'; (C/'MacOS'/'Electron').rename(C/'MacOS'/NAME); (res/'default_app.asar').unlink(); (res/'electron.icns').unlink()
    p = plistlib.loads((C/'Info.plist').read_bytes()); assert p.pop('ElectronAsarIntegrity')
    for k in [k for k in p if k.endswith('UsageDescription')] + ['NSAppTransportSecurity']: del p[k]     # it asks for no camera, no microphone and no network
    p.update(CFBundleDisplayName=NAME, CFBundleName=NAME, CFBundleExecutable=NAME, CFBundleIdentifier='local.the-island.game', CFBundleIconFile='icon.icns', CFBundleShortVersionString=VER, CFBundleVersion=VER, LSApplicationCategoryType='public.app-category.simulation-games'); (C/'Info.plist').write_bytes(plistlib.dumps(p))
    iset = WORK/'icon.iconset'; iset.mkdir()
    for n in (16, 32, 128, 256, 512):
        for k in (1, 2): (iset/('icon_%dx%d%s.png' % (n, n, '@2x' if k == 2 else ''))).write_bytes(png(at(n*k)))
    run('iconutil', '-c', 'icns', iset, '-o', res/'icon.icns'); g = res/'app'; g.mkdir()
    for n in ('main.js', 'package.json'): shutil.copyfile(ROOT/'desktop'/n, g/n)
    (g/'icon.png').write_bytes(png(at(256))); shutil.copyfile(ROOT/'island'/'index.html', g/'index.html'); shutil.copyfile(raw/'LICENSE', res/'LICENSE.electron.txt'); shutil.copyfile(raw/'LICENSES.chromium.html', res/'LICENSES.chromium.html')
    run('xattr', '-cr', app); run('codesign', '--force', '--deep', '--sign', '-', app); run('codesign', '--verify', '--deep', '--strict', app); (box/'READ ME FIRST.txt').write_text(README % chip)
    z = ROOT/'send'/('%s for Mac (%s).zip' % (NAME, kind)); z.unlink(missing_ok=True); run('ditto', '-c', '-k', '--norsrc', '--keepParent', box, z); print(z.name, round(z.stat().st_size/1048576, 1), 'MB', round(time.time()-t0, 1), 's')
