import { ipcMain } from 'electron'

/**
 * IPC channel handlers for Neron desktop features.
 * These run in the Electron main process.
 */

export function registerIpcHandlers(): void {
  // System info
  ipcMain.handle('system:get-info', async () => {
    return {
      platform: process.platform,
      arch: process.arch,
      versions: process.versions,
    }
  })

  // App lifecycle
  ipcMain.handle('app:quit', async () => {
    const { app } = await import('electron')
    app.quit()
  })

  // Notification display
  ipcMain.handle('system:notify', async (_event, title: string, body: string) => {
    const { Notification } = await import('electron')
    if (Notification.isSupported()) {
      new Notification({ title, body }).show()
    }
    return true
  })
}

