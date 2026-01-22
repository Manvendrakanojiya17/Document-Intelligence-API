import numpy as np
from PIL import Image
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .apps import PaddleocrConfig

@csrf_exempt
def parse_image(request):
    if request.method != 'POST' or 'image' not in request.FILES:
        return JsonResponse({"error": "Invalid request. Please upload an image via POST."}, status=400)

    try:
        # Reference the pre-loaded pipeline
        ocr = PaddleocrConfig.pipeline
        if ocr is None:
            return JsonResponse({"error": "OCR engine not initialized"}, status=503)

        image_file = request.FILES["image"]
        image = Image.open(image_file).convert("RGB")
        image_np = np.array(image)

        # Inference
        output = ocr.predict(image_np)

        # Professional list comprehension for data formatting
        data = [
            {"text": block}
            for res in output
            for block in res
        ]

        return JsonResponse({"results": data}, status=200)

    except Exception as e:
        logger.error(f"PaddleOCR processing error: {e}")
        return JsonResponse({"error": "Internal processing error"}, status=500)