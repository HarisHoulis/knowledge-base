---
domain: ai-workflows
subdomain: multimodal-voice-agents
concept: gemini-audio-live-api
title: Gemini Audio & Live API: Adding Voice to Agents
sources:
  - title: "AFK Engineering (Part 3): Gemini Audio & Live API — Thor Schaeff, Google DeepMind"
    url: "https://www.youtube.com/watch?v=G1vNAkHrKIQ"
    author: "AI Engineer"
    date: "2026-12-09"
---

# Gemini Audio & Live API: Adding Voice to Agents

Thor Schaeff (Google DeepMind) presents Gemini's audio capabilities as a way to extend agents beyond text. Gemini's core strength is multimodality: images, video, and audio can all be loaded into the model, and it handles audio well even with multiple simultaneous speakers. Beyond verbatim speech, it captures emotion, language, and local dialects, and can both understand and generate audio (speech and music) [source].

A key building block is Gemini-based transcription, which offers a verbatim mode and a 'smart' mode that infers what the speaker actually meant, filtering out corrections and false starts. In a live demo (ordering a coffee with repeated changes), the smart transcript resolves to the final intent. This transcription powers voice features in products like anti-gravity, where users can program purely by voice note [source].

For agents, voice input can be enabled by giving a managed agent Gemini API skills plus credentials (an API key), letting it transcribe voice notes sent from Telegram, WhatsApp, or other chat interfaces. On the output side, newly launched speech generation models (Gemini 3.8 Flash TCS and Flashlight TTS) produce consistent voice output on demand, support dialogue scenes with multiple voices, and offer over a thousand ready-made voices with adjustable characteristics like pitch [source].

Schaeff frames voice as a natural interface for modern applications, combining these audio capabilities with managed agents so users can control agents by voice [source].

- Gemini is multimodal, handling images, video, and audio—including multi-speaker audio—and can both understand and generate audio.
- Gemini-based transcription supports verbatim and 'smart' modes that infer intended meaning from corrections and false starts.
- Managed agents can gain voice input by being given Gemini API skills and credentials to transcribe voice notes from chat apps.
- New speech generation models (Gemini 3.8 Flash TCS / Flashlight TTS) offer consistent on-demand voices, multi-voice dialogue, and 1,000+ ready-made voices.