"""Screen content analysis combining vision and LLM understanding."""

from PIL import Image

from backend.vision.screenshot import Screenshot
from backend.vision.ocr import OCR
from backend.logger import logger


class ScreenAnalysis:
    """Analyzes screen contents for understanding context."""

    def __init__(self):
        self.screenshot = Screenshot()
        self.ocr = OCR()

    async def analyze_screen(self) -> dict:
        """Capture and analyze the current screen."""
        image = self.screenshot.capture_fullscreen()
        text = self.ocr.extract_text(image)
        return {"text": text, "image": image}

    async def analyze_active_window(self) -> dict:
        """Capture and analyze the active window."""
        image = self.screenshot.capture_active_window()
        text = self.ocr.extract_text(image)
        return {"text": text, "image": image}

    async def find_element_on_screen(self, target_text: str) -> dict | None:
        """Find an element containing specific text on screen."""
        image = self.screenshot.capture_fullscreen()
        elements = self.ocr.extract_text_with_positions(image)
        for element in elements:
            if target_text.lower() in element["text"].lower():
                return element
        return None
