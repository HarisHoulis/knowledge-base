---
domain: python-backend
subdomain: datasette-plugins
concept: collaborative-markdown-documents
title: Datasette Paper: Collaborative Markdown Documents Inside Datasette
sources:
  - title: "Datasette Paper, collaborative markdown documents inside of Datasette (Datasette Advent Day 17)"
    url: "https://simonwillison.net/2026/Dec/17/datasette-paper/"
    author: "Simon Willison"
    date: "2026-12-17"
---

# Datasette Paper: Collaborative Markdown Documents Inside Datasette

Datasette Paper is a plugin that adds collaborative markdown documents to Datasette, allowing multiple authors to edit the same document simultaneously. Beyond plain text, documents can embed live Datasette widgets: pasting the URL of a filtered table embeds that table directly in the document, and slash commands can insert custom SQL queries.

The demo video concludes by showing a custom embed plugin that renders a Leaflet-powered map view of a row from the earthquakes table, illustrating how the embed mechanism can be extended with new widget types.

- Datasette Paper enables multi-author, real-time editing of markdown documents within Datasette
- Filtered table URLs can be pasted into documents to embed live tables
- Slash commands insert custom SQL queries into documents
- The embed system is extensible, as shown by a custom Leaflet map embed plugin for the earthquakes table