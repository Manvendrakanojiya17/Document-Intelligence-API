import torch
import logging
from django.apps import AppConfig
from transformers import DonutProcessor, VisionEncoderDecoderModel

# Get a logger instance for this app
logger = logging.getLogger(__name__)


class DonutAIConfig(AppConfig):
        default_auto_field = 'django.db.models.BigAutoField'
        name = 'donutAI'

        # Static attributes for global access
        model = None
        processor = None
        device = None

        def ready(self):
                # Prevent double-loading in development (when using --noreload)
                if self.model is not None:
                        return

                DonutAIConfig.device = "cuda" if torch.cuda.is_available() else "cpu"
                model_path = "naver-clova-ix/donut-base-finetuned-cord-v2"

                try:
                        print(f"Initializing Donut model on {DonutAIConfig.device}...")

                        DonutAIConfig.processor = DonutProcessor.from_pretrained(model_path)
                        DonutAIConfig.model = VisionEncoderDecoderModel.from_pretrained(model_path)
                        DonutAIConfig.model.to(DonutAIConfig.device)
                        DonutAIConfig.model.eval()  # Set to evaluation mode for inference efficiency

                        print("Donut service ready.")
                except Exception as e:
                        logger.error(f"Failed to load Donut model: {e}")