"""Screen capture utility for taking screenshots."""

from PIL import Image
import mss
import mss.tools

from backend.logger import logger


class Screenshot:
    """Captures screenshots of the desktop or specific regions."""

    def __init__(self):
        self.sct = mss.mss()

    def capture_fullscreen(self) -> Image.Image:
        """Capture the entire screen."""
        monitor = self.sct.monitors[1]
        screenshot = self.sct.grab(monitor)
        return Image.frombytes("RGB", screenshot.size, screenshot.rgb)

    def capture_region(self, left: int, top: int, width: int, height: int) -> Image.Image:
        """Capture a specific region of the screen."""
        monitor = {"left": left, "top": top, "width": width, "height": height}
        screenshot = self.sct.grab(monitor)
        return Image.frombytes("RGB", screenshot.size, screenshot.rgb)

    def capture_active_window(self) -> Image.Image:
        """Capture the currently active window."""
        try:
            import pygetwindow as gw
            window = gw.getActiveWindow()
            if window:
                left, top, right, bottom = window.left, window.top, window.right, window.bottom
                return self.capture_region(left, top, right - left, bottom - top)
        except Exception as e:
            logger.error(f"Active window capture failed: {e}")
        return self.capture_fullscreen()

    def save(self, image: Image.Image, path: str):
        """Save screenshot to file."""
        image.save(path)
        logger.info(f"Screenshot saved to {path}")
