const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('launcher', {
  check: () => ipcRenderer.invoke('check'),
  play: () => ipcRenderer.invoke('play'),
  info: () => ipcRenderer.invoke('info'),
  openRepo: () => ipcRenderer.invoke('open-repo'),
  onStatus: fn => ipcRenderer.on('status', (_e, data) => fn(data))
});
