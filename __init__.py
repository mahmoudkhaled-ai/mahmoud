"""
ai_engine — Standalone AI inference package for the WSAL project.

This package is completely independent of FastAPI / backend concerns.
All models, weights, pipelines, and inference logic live here.
"""

from ai_engine.base_model import BaseAIModel
from ai_engine.model_registry import ModelRegistry
from ai_engine.pipelines import NavigationPipeline, DocumentReaderPipeline

__all__ = [
    "BaseAIModel",
    "ModelRegistry",
    "NavigationPipeline",
    "DocumentReaderPipeline",
]
