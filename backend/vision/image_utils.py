"""Image processing and manipulation utilities."""

from PIL import Image, ImageEnhance, ImageFilter
import numpy as np

from backend.logger import logger


class ImageUtils:
    """Utility functions for image processing."""

    @staticmethod
    def resize(image: Image.Image, width: int = None, height: int = None, keep_aspect: bool = True) -> Image.Image:
        """Resize an image while optionally maintaining aspect ratio."""
        if keep_aspect:
            image.thumbnail((width or image.width, height or image.height), Image.LANCZOS)
            return image
        return image.resize((width or image.width, height or image.height), Image.LANCZOS)

    @staticmethod
    def enhance_contrast(image: Image.Image, factor: float = 1.5) -> Image.Image:
        """Enhance image contrast for better OCR."""
        enhancer = ImageEnhance.Contrast(image)
        return enhancer.enhance(factor)

    @staticmethod
    def enhance_sharpness(image: Image.Image, factor: float = 2.0) -> Image.Image:
        """Sharpen image for better detail."""
        enhancer = ImageEnhance.Sharpness(image)
        return enhancer.enhance(factor)

    @staticmethod
    def convert_to_grayscale(image: Image.Image) -> Image.Image:
        """Convert image to grayscale."""
        return image.convert("L")

    @staticmethod
    def image_to_bytes(image: Image.Image, format: str = "PNG") -> bytes:
        """Convert PIL Image to bytes."""
        import io
        buffer = io.BytesIO()
        image.save(buffer, format=format)
        return buffer.getvalue()

    @staticmethod
    def bytes_to_image(data: bytes) -> Image.Image:
        """Convert bytes to PIL Image."""
        import io
        return Image.open(io.BytesIO(data))
