---
domain: ai-workflows
subdomain: code-generating-multimodal-models
concept: code-driven-video-and-3d-generation
title: GPT-6.3 Astra is a beast at video creation and 3D modeling
sources:
  - title: "GPT-6.3 Astra is a beast at video creation and 3D modeling"
    url: "https://simonwillison.net/2026/Dec/13/astra-is-a-beast/"
    author: "Simon Willison"
    date: "2026-12-13"
---

# GPT-6.3 Astra is a beast at video creation and 3D modeling

Simon Willison reports that OpenAI's newly released GPT-6.3 Astra is unusually strong at 2D and 3D animation and modeling, and that the mechanism is code rather than a dedicated video model. Since OpenAI retired Sora earlier in the year, Astra produced an animated video by first calling its `image_gen` tool for reference images and then writing a custom animation engine in C++ — 1,635 lines of C++ plus 660 of Python and 158 of JavaScript — to animate six generated triptych images into a 30-second video (Willison, 2026).

The generated project includes a fluid simulation for tears (`tears.h`), procedurally generated rotating coins and bank notes (`money.h`), and a `cycling.h` module that extracts and deforms a pelican's legs to simulate pedaling. Audio was handled with CMU's Flite speech synthesis via Python `ctypes`, a Python-composed score rendered through FluidSynth with the TimGM6mb sound font, and captions drawn by a Node script using OpenSans and NotoColorEmoji fonts. Willison notes Astra is the first model he has used that seems keen to write C++.

Beyond video, Astra made substantial improvements to Willison's Battle Drones RTS project in Codex — adding an arcade mode and graphical upgrades such as tank tire tracks — and produced a Blender 3D scene of a kākāpō parrot, though the face animation didn't connect well with the body and the model only modeled the parts visible in frame. Willison observes that Astra has a recognizable preferred aesthetic for game projects, visible across several examples shared on Twitter, and that Twitter is currently flooded with impressive Astra 3D projects.

A side note: Willison's prompt for "the most AI-slop video you possibly can" produced a pelican-on-a-bicycle character, which he traced to ChatGPT's memory feature invisibly injecting personal context into the conversation — a feature he continues to dislike.

- Astra generates video by writing code (C++, Python, JavaScript) and animating static images from its image generation tool, not via a dedicated video model.
- The generated pipeline combined a custom C++ animation engine, fluid simulation, procedural coin/banknote generation, Flite speech synthesis, FluidSynth music, and Node-rendered captions.
- Astra is notably willing to write C++ and produced a 130MB Blender file for a kākāpō scene, though animation quality was imperfect.
- Astra shows a recognizable preferred aesthetic for game projects, and its output is flooding social media with 3D and video demos.
- ChatGPT's memory feature invisibly injected personal context (the pelican-on-a-bicycle benchmark) into the conversation.