from typing import Dict, Any, Type
from loguru import logger
from ai_engine.base_model import BaseAIModel


class ModelRegistry:
    """Singleton registry that loads and serves all AI models."""

    _instance = None
    _models: Dict[str, BaseAIModel] = {}
    _model_classes: Dict[str, Type[BaseAIModel]] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ModelRegistry, cls).__new__(cls)
            cls._instance._register_default_models()
        return cls._instance

    def _register_default_models(self):
        # Local imports to avoid circular dependencies
        from ai_engine.captioning.blip_model import BLIPModel
        from ai_engine.captioning.llava_model import LLaVAModel
        from ai_engine.detection.yolo_model import YOLOModel
        from ai_engine.detection.detr_model import DETRModel
        from ai_engine.ocr.easyocr_model import EasyOCRModel
        from ai_engine.ocr.paddleocr_model import PaddleOCRModel
        from ai_engine.ocr.trocr_model import TrOCRModel
        from ai_engine.currency.egp_currency_model import EGPCurrencyModel
        from ai_engine.nlp.whisper_model import WhisperModel
        from ai_engine.nlp.llm_model import LLMModel
        from ai_engine.depth.midas_model import MiDaSModel
        from ai_engine.depth.depth_anything_v2_model import DepthAnythingV2Model
        from ai_engine.face.facenet_model import FaceNetModel

        self.register_class("blip", BLIPModel)
        self.register_class("llava", LLaVAModel)
        self.register_class("yolo", YOLOModel)
        self.register_class("detr", DETRModel)
        self.register_class("easyocr", EasyOCRModel)
        self.register_class("paddleocr", PaddleOCRModel)
        self.register_class("trocr", TrOCRModel)
        self.register_class("egp_currency", EGPCurrencyModel)
        self.register_class("whisper", WhisperModel)
        self.register_class("llm", LLMModel)
        self.register_class("midas", MiDaSModel)
        self.register_class("depth_anything_v2", DepthAnythingV2Model)
        self.register_class("facenet", FaceNetModel)

    def register_class(self, name: str, model_cls: Type[BaseAIModel]):
        self._model_classes[name] = model_cls

    def load_all_models(self):
        logger.info("Loading all registered models")
        skip_startup = {"llava", "detr"}
        for name, cls in self._model_classes.items():
            if name in skip_startup:
                logger.info(f"Skipping eager load for {name} (available via lazy load if needed)")
                continue
            try:
                if name not in self._models:
                    model = cls()
                    model.load()
                    self._models[name] = model
                    logger.info(f"Successfully loaded {name}")
            except Exception as e:
                logger.error(f"Failed to load model {name}: {e}")

    def get_model(self, name: str) -> BaseAIModel:
        if name not in self._models:
            if name in self._model_classes:
                logger.info(f"Lazy loading model {name}")
                model = self._model_classes[name]()
                model.load()
                self._models[name] = model
            else:
                raise ValueError(f"Model '{name}' not found in registry")
        return self._models[name]

    def unload_model(self, name: str):
        if name in self._models:
            del self._models[name]
            logger.info(f"Unloaded model {name}")

    def models_status(self) -> Dict[str, Any]:
        return {
            name: {
                "loaded": name in self._models and self._models[name].is_loaded,
                "device": self._models[name].device if name in self._models else None,
            }
            for name in self._model_classes.keys()
        }
