"""Optical Character Recognition (OCR) module."""

from PIL import Image
import pytesseract

from backend.logger import logger


class OCR:
    """Extracts text from images using OCR."""

    def __init__(self, lang: str = "eng"):
        self.lang = lang

    def extract_text(self, image: Image.Image) -> str:
        """Extract text from an image."""
        try:
            text = pytesseract.image_to_string(image, lang=self.lang)
            logger.info(f"OCR extracted {len(text)} characters")
            return text.strip()
        except Exception as e:
            logger.error(f"OCR failed: {e}")
            return ""

    def extract_text_with_positions(self, image: Image.Image) -> list[dict]:
        """Extract text with bounding box positions."""
        try:
            data = pytesseract.image_to_data(image, lang=self.lang, output_type=pytesseract.Output.DICT)
            results = []
            for i in range(len(data["text"])):
                if data["text"][i].strip():
                    results.append({
                        "text": data["text"][i],
                        "confidence": data["conf"][i],
                        "x": data["left"][i],
                        "y": data["top"][i],
                        "width": data["width"][i],
                        "height": data["height"][i],
                    })
            return results
        except Exception as e:
            logger.error(f"OCR with positions failed: {e}")
            return []
                    