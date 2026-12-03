---
domain: ai-workflows
subdomain: multimodal-models
concept: vision-language-architecture
title: How LLMs See a Picture
sources:
  - title: "How LLMs See a Picture"
    url: "https://blog.bytebytego.com/p/how-llms-see-a-picture"
    author: "ByteByteGo"
    date: "2026-12-02"
---

# How LLMs See a Picture

Multimodal LLMs extend text-only transformers to process images by converting visual data into numerical representations the network can handle. Since a transformer is just a neural architecture whose math isn't restricted to words, any information representable numerically can be processed—but connecting visual data to language requires deliberate architecture and training (ByteByteGo).

An image is first split into small grid squares called patches, and each patch's pixels pass through a learned transformation into a patch embedding, forming a sequence of vectors (the Vision Transformer input). A vision encoder, commonly a ViT, processes these patch embeddings through transformer layers where attention lets regions influence each other and positional embeddings preserve spatial arrangement. The output is learned visual features—not readable labels or captions—with information distributed across many vectors.

A connector (often a projection layer or small neural network) bridges the encoder's representations to the LLM's expected input dimensions and embedding space. Projected visual embeddings and text embeddings then enter a shared transformer sequence, so visual evidence participates directly in the calculations that generate the answer rather than being compressed into a caption first. Training—via image-text association, caption targets, and instruction data—teaches the system to extract useful visual features and use them for requests; components may be frozen or jointly updated depending on the recipe.

Preserving visual detail costs computation: doubling image width and height with fixed patch size yields four times as many patches, and visual embeddings placed in the shared sequence consume context capacity. There is no universal image-token count, and file size differs from visual processing cost. Higher resolution preserves evidence but doesn't guarantee correct interpretation.

- Transformers process any numerically representable modality, which is the foundation of multimodal models.
- Images are split into patches converted to embeddings, then processed by a vision encoder (e.g., ViT) with attention and positional information.
- A connector maps visual features into the LLM's embedding space; it affects both capability and efficiency.
- Visual embeddings can share a transformer sequence with text embeddings, letting visual evidence directly inform token prediction.
- Higher resolution preserves detail but increases patch count and computation; there is no universal image-token count.