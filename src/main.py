import ctypes
import sys

from PySide6.QtCore import QTimer
from PySide6.QtGui import QAction, QIcon
from PySide6.QtWidgets import QApplication, QMainWindow, QMenu, QSystemTrayIcon


class TrayIcon:
    def __init__(self, icons: list[str]) -> None:
        self.icons = [QIcon(path) for path in icons]
        self.index = 0
        self.tray = QSystemTrayIcon(self.icons[0])
        self.tray.setToolTip('TrayAnim')

        menu = QMenu()
        self.action_show_msg = QAction('Show Message')
        self.action_quit = QAction('Exit')

        menu.addAction(self.action_show_msg)
        menu.addSeparator()
        menu.addAction(self.action_quit)

        self.tray.setContextMenu(menu)
        self.tray.show()

        self.timer = QTimer()
        self.timer.timeout.connect(self._animate)
        self.timer.start(500)

    def _animate(self) -> None:
        """Cycle between tray icons."""
        self.index = (self.index + 1) % len(self.icons)
        self.tray.setIcon(self.icons[self.index])

    def show_message(self, title: str, message: str) -> None:
        """Show a system notification message."""
        self.tray.showMessage(title, message, QSystemTrayIcon.MessageIcon.Information, 3000)

    def set_icon(self, icon_path: str) -> None:
        """Change tray icon dynamically."""
        self.tray.setIcon(QIcon(icon_path))

    def stop_animation(self) -> None:
        self.timer.stop()


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()


class AppController:
    def __init__(self) -> None:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID('TrayAnim')
        self.app = QApplication(sys.argv)
        self.app.setQuitOnLastWindowClosed(False)
        self.app.setApplicationName('TrayAnim')

        self.window = MainWindow()
        self.tray_service = TrayIcon(['icon0.png', 'icon1.png'])

        self.tray_service.action_show_msg.triggered.connect(self.on_show_message)
        self.tray_service.action_quit.triggered.connect(self.exit_app)

    def on_show_message(self) -> None:
        self.tray_service.show_message('Hello', 'This is a tray notification.')

    def exit_app(self) -> None:
        self.tray_service.stop_animation()
        self.tray_service.tray.hide()
        sys.exit()

    def run(self) -> None:
        sys.exit(self.app.exec())


if __name__ == '__main__':
    AppController().run()
