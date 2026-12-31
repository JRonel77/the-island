// The Island in a window of its own. The game is index.html beside this file; it needs no network and gets none
const { app, BrowserWindow, Menu, session, shell } = require('electron'), path = require('path');
if (!app.requestSingleInstanceLock()) app.quit(); else {
  let win = null; const page = path.join(__dirname, 'index.html');
  app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } });
  app.whenReady().then(() => {
    Menu.setApplicationMenu(process.platform === 'darwin' ? Menu.buildFromTemplate([{ role: 'appMenu' }, { role: 'windowMenu' }]) : null);
    session.defaultSession.setPermissionRequestHandler((_, __, done) => done(false));
    session.defaultSession.webRequest.onBeforeRequest((q, done) => done({ cancel: /^(https?|wss?|ftp):/i.test(q.url) }));
    win = new BrowserWindow({ width: 1280, height: 860, minWidth: 520, minHeight: 480, backgroundColor: '#3b282c', title: 'The Island', show: false, autoHideMenuBar: true, icon: path.join(__dirname, 'icon.png'), webPreferences: { nodeIntegration: false, contextIsolation: true, sandbox: true, devTools: false } });
    win.once('ready-to-show', () => win.show());
    win.webContents.setWindowOpenHandler(() => ({ action: 'deny' })); win.webContents.on('will-navigate', e => e.preventDefault());
    win.webContents.on('before-input-event', (e, k) => { if (k.type === 'keyDown' && (k.key === 'F11' || k.key === 'Enter' && k.alt)) { win.setFullScreen(!win.isFullScreen()); e.preventDefault(); } });
    win.on('closed', () => { win = null; }); win.loadFile(page);
  });
  app.on('window-all-closed', () => app.quit());
}
