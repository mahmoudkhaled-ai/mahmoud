from abc import ABC, abstractmethod
from typing import Any
import os

# Global cache mapping image MD5 hash -> list of detected object metadata (bbox, distance)
DETECTION_CACHE: dict = {}


class BaseAIModel(ABC):
    """Abstract base for every AI model in the WSAL engine."""

    def __init__(self):
        self._is_loaded = False
        self._device = os.getenv("MODEL_DEVICE", "cpu")

    @abstractmethod
    def load(self) -> None:
        """Load the model weights into memory."""
        pass

    @abstractmethod
    def predict(self, input_data: Any) -> Any:
        """Run inference on the given input."""
        pass

    @property
    def is_loaded(self) -> bool:
        return self._is_loaded

    @property
    def device(self) -> str:
        return self._device
