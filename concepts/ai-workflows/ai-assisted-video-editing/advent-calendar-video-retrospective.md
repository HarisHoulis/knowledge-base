---
domain: ai-workflows
subdomain: ai-assisted-video-editing
concept: advent-calendar-video-retrospective
title: Datasette video advent calendar retrospective
sources:
  - title: "Datasette video advent calendar retrospective"
    url: "https://simonwillison.net/2026/Dec/29/advent-calendar-retrospective/"
    date: "2026-12-29"
---

# Datasette video advent calendar retrospective

Simon Willison reflects on publishing a short daily Datasette feature video from December 1st to 25th, recording 22 himself and Alex Garcia making the other 3. His two goals were filling a documentation gap for features shipped during 2026 and getting more comfortable producing video content. The project succeeded at the latter: he now has a flow for producing an edited video in as little as half an hour for five minutes of content.

A key lesson was that the calendar format diluted major launches. Ten substantial new features were shipped as advent videos, using the daily deadlines as artificial motivation, but sprinkling that many platform features across 25 videos over a few weeks was not the most effective release strategy. He compares this to OpenAI's 12 days of OpenAI promotion, where major launches were partly drowned out by minor updates.

The production workflow centered on Descript for screen and webcam recording, transcript-driven editing, and Studio Sound audio cleanup, followed by MacWhisper for SRT subtitles and YouTube for private previews. Later in the month, GPT-6.3 Astra and Claude Opus 5.6 edited videos directly from MP4 and SRT files, using ffmpeg, contact sheets, and waveform analysis; Willison found their results comparable to or slightly better than his own hand-editing. He also had Claude assemble HTML transcript pages with embedded screenshots, later extracted into a video-transcript-page skill, and recovered a lost Descript screen recording from the app's cache.

The 25 videos totaled 2 hours and 16 minutes and 20,164 views, with seven exceeding 1,000 views. Willison does not plan to reuse the exact advent calendar format, but expects to produce similar-length videos throughout the year and to use streaks again for building new skills.

- Daily video deadlines worked well for building video-production skills and reducing friction, but the advent format diluted ten major feature launches.
- A single-take recording approach with deliberate silent gaps made editing by deletion faster than assembling clips.
- AI models edited videos from MP4 and SRT inputs using ffmpeg, contact sheets, and waveform analysis, with results comparable to manual editing.
- Lightly edited spoken transcripts paired with screenshots avoid sloppy AI-generated prose while turning videos into documentation.
- The 25 videos totaled 2 hours and 16 minutes and 20,164 views, with seven exceeding 1,000 views.