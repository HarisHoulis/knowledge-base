---
domain: engineering-culture
subdomain: build-systems
concept: abfs-large-git-repos
title: Google Open-Sources ABFS to Accelerate Development in Large Git Repositories
sources:
  - title: "Google Open-Sources ABFS to Accelerate Development in Large Git Repositories"
    url: "https://www.infoq.com/news/2026/12/google-abfs-large-git-repos/"
    author: "Sergio De Simone"
    date: "2026-12-05"
---

# Google Open-Sources ABFS to Accelerate Development in Large Git Repositories

Google has released ABFS (Another Build File Service) on GitHub, a tool designed to speed up development on large Git repositories by cutting checkout and build times. It was originally built to accelerate Android builds and is now being extended to work with Bazel and Chromium.

The core idea is to avoid the cost of materializing an entire large repository on disk for every build. By serving build files through a dedicated service, ABFS reduces the overhead that dominates developer workflows in massive monorepos.

Because it emerged from Android's build infrastructure, ABFS is positioned as a reusable component for other large-scale projects. Google's ongoing work to integrate it with Bazel and Chromium signals an intent to generalize the approach beyond its original use case.

- ABFS (Another Build File Service) is open-sourced on GitHub to reduce checkout and build times in large Git repositories.
- It originated as a way to speed up Android builds.
- Google is extending ABFS to work with Bazel and Chromium.