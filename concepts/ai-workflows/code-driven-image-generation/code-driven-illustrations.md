---
domain: ai-workflows
subdomain: code-driven-image-generation
concept: code-driven-illustrations
title: Code-driven AI illustrations are more useful than images from dedicated image models
sources:
  - title: "Code-driven AI illustrations are more useful than images from dedicated image models"
    url: "https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/"
    author: "Simon Willison"
    date: "2026-11-28"
---

# Code-driven AI illustrations are more useful than images from dedicated image models

Frontier LLMs released in the second half of 2026 are markedly better at visual reasoning and creative design, so asking a text-output model to produce a 2D image (or 3D model) often yields a useful, even aesthetically impressive result. The decisive advantage is that these images are defined using code, so the user or the model can make further edits without the awkwardness of iterating through a text-in/image-out model.

Simon Willison tested Gemini 4 Neon in AI Studio with a prompt for a 1970s-style SVG poster promoting the Kakapo recovery project. Iteration was needed partly because AI Studio doesn't render SVGs, so the model couldn't spot visual mistakes unaided; follow-up prompts asked for a more realistic face, fixed text that didn't fit a pill shape, and corrected other elements. The final poster was solid, with Google searches supplying numbers that Willison verified as correct, and the key property being that everything is editable—directly in the SVG or in Inkscape, Illustrator, or Boxy SVG.

SVG is only one option: a model hooked to a coding agent can execute code to generate image files, HTML/CSS, 2D canvas elements, Blender scripts, WebGPU shaders, or PDFs. This is part of why vibe game development has exploded, since models like Claude Opus 5.5, GPT-6 Astra, and Gemini 4 Neon can produce good-enough game assets entirely through code, making tweaking and remixing a matter of writing more code.

Dedicated bitmap image models (Stable Diffusion, DALL-E, Midjourney, and newer LLM-driven variants like Nano Banana and ChatGPT Images) remain better for photorealistic output and have improved at editing while preserving details. But they can produce glitches visible on zoom, render text shapes directly from the model rather than a real font system, and are inherently flat—you can't grab an individual element or layer and manipulate it. Code-driven images solve these problems, which Willison frames as another variant of the bitter lesson: specialist image models turned out not to be necessary for design work, as text-output LLMs kept getting more capable at visual design through code.

- Code-defined images (SVG, HTML/CSS, canvas, Blender scripts, shaders, PDF) are directly editable and remixable, unlike flat bitmap outputs from image models.
- Dedicated image models still win for photorealism, but suffer glitches on zoom, inconsistent model-rendered text, and no per-element control.
- Coding-agent environments let LLMs execute code to generate assets, fueling the recent explosion in vibe game development.
- The shift is framed as a bitter-lesson moment: general text-output LLMs absorbed visual design work that once seemed to require specialist image models.