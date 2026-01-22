# Django OCR & Document Parsing API

A Django-based backend for processing document images using Transformer-based models and traditional OCR engines. This project provides two endpoints for comparing the performance of the Donut model and PaddleOCR on various document types.

## Core Features
- End-to-end document parsing using the Donut (Document Understanding Transformer) model.
- High-accuracy text extraction via PaddleOCR.
- Singleton model management to prevent memory leakage and slow reloads during development.
- Unified JSON response format with latency tracking for performance monitoring.

## Tech Stack
- Framework: Django 6.0
- AI Libraries: Transformers (PyTorch), PaddleOCR, Pillow
- Language: Python 3.12

## Local Setup

1. Clone the repository:
   git clone https://github.com/Manvendrakanojiya17/Django-OCR-AI.git
   cd Django-OCR-AI

2. Set up virtual environment:
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install requirements:
   pip install -r requirements.txt

4. Database initialization:
   python manage.py migrate

5. Run server:
   python manage.py runserver

## API Endpoints

### 1. Donut AI (Visual Question Answering/Parsing)
- Endpoint: /api/donutAi/
- Method: POST
- Input: Multi-part form data with 'image' key.
- Usage: Ideal for extracting structured data like receipts or menus directly into JSON.

### 2. PaddleOCR (Text Extraction)
- Endpoint: /api/paddleOCR/
- Method: POST
- Input: Multi-part form data with 'image' key.
- Usage: Ideal for raw text detection and bounding box extraction.

## Project Structure
The project uses a modular Django architecture:
- donutAI/: Contains logic for the Donut transformer model.
- paddleOCR/: Contains the Paddle detection and recognition pipeline.
- apps.py: Implements the model warm-up logic to ensure the GPU/CPU memory is initialized only once on startup.
- .gitignore: Tailored to ignore local development data, venv, and SQLite databases while keeping deployment boilerplate (wsgi/asgi) intact.