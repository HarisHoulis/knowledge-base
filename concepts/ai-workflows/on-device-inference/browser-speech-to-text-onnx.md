---
domain: ai-workflows
subdomain: on-device-inference
concept: browser-speech-to-text-onnx
title: Earshot: On-Device Speech-to-Text in the Browser
sources:
  - title: "Earshot: speech to text that stays on your device"
    url: "https://simonwillison.net/2026/Dec/8/earshot/"
    author: "Simon Willison"
    date: "2026-12-08"
---

# Earshot: On-Device Speech-to-Text in the Browser

Robert Wittams used Opus 5.5 (a coding agent) to port the Cohere transcribe model to ONNX and quantize it to 4 bits, shrinking it to roughly 290 MB (Simon Willison, 2026). The quantized model runs in a browser via WebAssembly, with a Hugging Face Spaces demo available.

Willison tested the demo and reports it loaded and ran real-time transcription through the model in Mobile Safari on his iPhone, demonstrating that a speech-to-text model can operate entirely on-device without server round-trips.

- A coding agent (Opus 5.5) was used to port the Cohere transcribe model to ONNX and quantize it to 4 bits
- Quantization reduced model size to ~290 MB
- The model runs in-browser via WebAssembly with a Hugging Face Spaces demo
- Real-time transcription worked in Mobile Safari on an iPhone, keeping speech data on-device