// Launcher gry "Drogi Towarzyszu".
// Przy starcie sprawdza na GitHubie najnowszą wersję gry (plik drogi-towarzyszu/index.html
// w repo pepula-GSB/gierki), pobiera ją, jeśli jest nowsza, i uruchamia grę w osobnym oknie.
// Bez internetu uruchamia ostatnią pobraną wersję albo kopię dołączoną do instalatora.
const { app, BrowserWindow, ipcMain, shell } = require('electron');
const path = require('path');
const fs = require('fs');

const REPO = 'pepula-GSB/gierki';
const GAME_PATH = 'drogi-towarzyszu/index.html';
const API_COMMITS = `https://api.github.com/repos/${REPO}/commits?path=${encodeURIComponent(GAME_PATH)}&per_page=10`;
const RAW = sha => `https://raw.githubusercontent.com/${REPO}/${sha}/${GAME_PATH}`;

const dataDir = () => path.join(app.getPath('userData'), 'game');
const localGame = () => path.join(dataDir(), 'index.html');
const stateFile = () => path.join(dataDir(), 'state.json');
const bundledGame = () => path.join(__dirname, 'game', 'index.html');

function readState() {
  try { return JSON.parse(fs.readFileSync(stateFile(), 'utf8')); } catch { return null; }
}
function writeState(s) {
  fs.mkdirSync(dataDir(), { recursive: true });
  fs.writeFileSync(stateFile(), JSON.stringify(s, null, 2));
}
function gameFile() {
  if (fs.existsSync(localGame())) return localGame();
  return bundledGame();
}

async function fetchJson(url) {
  const r = await fetch(url, { headers: { 'User-Agent': 'DrogiTowarzyszu-Launcher', Accept: 'application/vnd.github+json' } });
  if (!r.ok) throw new Error(`GitHub odpowiedział ${r.status}`);
  return r.json();
}

let launcherWin = null, gameWin = null;
const send = (ch, data) => { if (launcherWin && !launcherWin.isDestroyed()) launcherWin.webContents.send(ch, data); };

async function checkForUpdate() {
  const state = readState();
  send('status', { text: 'Sprawdzam, czy jest nowa wersja…', busy: true });
  try {
    const commits = await fetchJson(API_COMMITS);
    if (!Array.isArray(commits) || !commits.length) throw new Error('brak wersji w repozytorium');
    const latest = commits[0];
    const changes = commits.map(c => ({
      sha: c.sha.slice(0, 7),
      date: c.commit.author.date,
      msg: c.commit.message.split('\n')[0]
    }));
    if (state && state.sha === latest.sha && fs.existsSync(localGame())) {
      send('status', { text: 'Masz najnowszą wersję.', busy: false, ok: true, state, changes });
      return;
    }
    send('status', { text: 'Pobieram nową wersję gry…', busy: true, changes });
    const r = await fetch(RAW(latest.sha), { headers: { 'User-Agent': 'DrogiTowarzyszu-Launcher' } });
    if (!r.ok) throw new Error(`pobieranie nie powiodło się (${r.status})`);
    const html = await r.text();
    if (!html.includes('<html') || html.length < 10000) throw new Error('pobrany plik wygląda na uszkodzony');
    fs.mkdirSync(dataDir(), { recursive: true });
    const tmp = localGame() + '.tmp';
    fs.writeFileSync(tmp, html, 'utf8');
    fs.renameSync(tmp, localGame());
    const ns = { sha: latest.sha, date: latest.commit.author.date, msg: latest.commit.message.split('\n')[0], updatedAt: new Date().toISOString() };
    writeState(ns);
    send('status', { text: state ? 'Zaktualizowano do najnowszej wersji!' : 'Pobrano grę.', busy: false, ok: true, state: ns, changes, updated: true });
  } catch (e) {
    const have = fs.existsSync(localGame());
    send('status', {
      text: have ? `Brak połączenia z GitHubem (${e.message}). Zagrasz w ostatnią pobraną wersję.`
                 : `Brak połączenia z GitHubem (${e.message}). Zagrasz w wersję dołączoną do instalatora.`,
      busy: false, ok: false, state
    });
  }
}

function createLauncher() {
  launcherWin = new BrowserWindow({
    width: 760, height: 560, resizable: false, title: 'Drogi Towarzyszu',
    backgroundColor: '#111614', autoHideMenuBar: true,
    webPreferences: { preload: path.join(__dirname, 'preload.js'), contextIsolation: true }
  });
  launcherWin.loadFile(path.join(__dirname, 'launcher.html'));
  launcherWin.webContents.on('did-finish-load', checkForUpdate);
}

function startGame() {
  if (gameWin && !gameWin.isDestroyed()) { gameWin.focus(); return; }
  gameWin = new BrowserWindow({
    width: 1400, height: 900, title: 'Drogi Towarzyszu', backgroundColor: '#1b2420',
    autoHideMenuBar: true, show: false
  });
  gameWin.maximize();
  gameWin.loadFile(gameFile());
  gameWin.once('ready-to-show', () => gameWin.show());
  // linki zewnętrzne otwieraj w przeglądarce
  gameWin.webContents.setWindowOpenHandler(({ url }) => { shell.openExternal(url); return { action: 'deny' }; });
  if (launcherWin) launcherWin.hide();
  gameWin.on('closed', () => { gameWin = null; if (launcherWin && !launcherWin.isDestroyed()) launcherWin.show(); });
}

ipcMain.handle('check', () => checkForUpdate());
ipcMain.handle('play', () => startGame());
ipcMain.handle('info', () => ({ version: app.getVersion(), state: readState() }));
ipcMain.handle('open-repo', () => shell.openExternal(`https://github.com/${REPO}`));

app.whenReady().then(createLauncher);
app.on('window-all-closed', () => app.quit());
