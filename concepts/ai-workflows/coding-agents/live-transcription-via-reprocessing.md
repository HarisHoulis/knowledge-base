---
domain: ai-workflows
subdomain: coding-agents
concept: live-transcription-via-reprocessing
title: Building a Live Transcription Web App with Cohere Transcribe 2 and Claude Code
sources:
  - title: "A web app for running live transcription through Cohere Transcribe 2"
    url: "https://simonwillison.net/2026/Dec/7/transcribe-2/"
    author: "Simon Willison"
    date: "2026-12-07"
---

# Building a Live Transcription Web App with Cohere Transcribe 2 and Claude Code

Simon Willison built a web app for exercising Cohere's newly released Transcribe 2 speech-to-text models, using Claude Opus 5.5 to help write the code. The models come in a full 4.32GB variant and a 933MB "nano" variant, both under Apache 2.0, and score well on the Hugging Face OpenASR leaderboard. The app supports uploading audio, recording from a microphone, and running either or both models at once.

The most notable feature is live transcription, which the models don't natively support. Claude Opus 5.5 devised an approach that detects small pauses in the audio, transcribes everything from the start of the clip to that pause, and continually re-processes the growing clip up to a 20-second cap. Because later, longer audio can change earlier guesses, the UI occasionally has to replace words—for example "ocean" becoming "oceonography" once more context arrives.

Much of the development happened remotely: Willison read about the models on his phone, kicked off a Claude Code Remote Control session on his MacBook Pro to install and run the model, and previewed the app via Tailscale—almost entirely from his phone. The code is published at simonw/cohere-transcribe-ui.

- Cohere Transcribe 2 ships full (4.32GB) and nano (933MB) models under Apache 2.0, scoring well on the OpenASR leaderboard
- Live transcription is implemented by detecting pauses and re-transcribing the growing clip up to a 20-second cap
- Re-processing longer audio can correct earlier output, so the UI sometimes replaces previously shown words
- The app was largely built and previewed remotely from a phone using Claude Code Remote Control and Tailscale