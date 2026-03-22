import numpy as np

class Quantizer:
    """Quantize vectors to reduce memory usage."""
    def quantize_int8(self, vectors: np.ndarray) -> np.ndarray:
        """Quantize to 8-bit integers."""
        vmin, vmax = vectors.min(), vectors.max()
        scale = (vmax - vmin) / 255
        return ((vectors - vmin) / scale).astype(np.uint8)

    def dequantize_int8(self, quantized: np.ndarray, vmin: float, vmax: float) -> np.ndarray:
        scale = (vmax - vmin) / 255
        return quantized.astype(np.float32) * scale + vmin
