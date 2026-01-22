import torch
import time
from PIL import Image
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .apps import DonutAIConfig


@csrf_exempt
def parse_image(request):
        # 1. Simple Guard Clauses
        if request.method != 'POST' or 'image' not in request.FILES:
                return JsonResponse({"error": "Please upload an image via POST"}, status=400)

        try:
                start_time = time.time()

                # 2. Reference global model from apps.py
                processor = DonutAIConfig.processor
                model = DonutAIConfig.model
                device = DonutAIConfig.device

                # 3. Process Image
                image = Image.open(request.FILES["image"]).convert("RGB")
                inputs = processor(image, "<s_cord-v2>", return_tensors="pt").to(device)

                # 4. Inference
                with torch.no_grad():
                        outputs = model.generate(
                                **inputs,
                                max_length=512,
                                pad_token_id=processor.tokenizer.pad_token_id,
                                eos_token_id=processor.tokenizer.eos_token_id,
                        )

                # 5. Decode
                sequence = processor.batch_decode(outputs, skip_special_tokens=True)[0]
                prediction = processor.token2json(sequence)

                # 6. Response with simple metadata
                return JsonResponse({
                        "status": "success",
                        "latency": f"{time.time() - start_time:.2f}s",
                        "prediction": prediction
                })

        except Exception as e:
                return JsonResponse({"error": str(e)}, status=500)