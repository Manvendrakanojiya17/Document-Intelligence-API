import os
import logging
from django.apps import AppConfig

# REMOVE: from .apps import PaddleocrConfig  <-- This line causes the error

logger = logging.getLogger(__name__)


class PaddleocrConfig(AppConfig):
        default_auto_field = 'django.db.models.BigAutoField'
        name = 'paddleOCR'

        # Placeholders for the pipeline
        pipeline = None

        def ready(self):
                # Prevent the reloader from loading the model twice
                if os.environ.get('RUN_MAIN') == 'true':
                        # We import inside ready() to avoid any other potential circular issues
                        from paddleocr import PaddleOCRVL

                        try:
                                print("Initializing PaddleOCR...")
                                # Assign to the CLASS attribute, not an instance attribute
                                PaddleocrConfig.pipeline = PaddleOCRVL(device="cpu")
                                print("PaddleOCR Loaded.")
                        except Exception as e:
                                logger.error(f"PaddleOCR Failed: {e}")