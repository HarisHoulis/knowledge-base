---
domain: python-backend
subdomain: observability
concept: opentelemetry-tracing-for-sql-debugging
title: Using OpenTelemetry Traces in Datasette to fix slow SQL
sources:
  - title: "Using OpenTelemetry Traces in Datasette to fix slow SQL (Datasette Advent Day 22)"
    url: "https://simonwillison.net/2026/Dec/22/opentelemetry-traces/"
    date: "2026-12-22"
---

# Using OpenTelemetry Traces in Datasette to fix slow SQL

This Datasette Advent Day 22 video demonstrates using OpenTelemetry traces in Datasette to diagnose slow SQL queries. The approach relies on three plugins, all created by Alex: datasette-otel-viewer for debugging traces locally, datasette-otel-otlp-exporter for sending traces to OTLP endpoints, and datasette-otel-file-exporter for exporting traces to JSON or Parquet, locally or in S3.

Together, these plugins cover the full workflow of capturing, inspecting, and shipping trace data, making it possible to investigate query performance either on a local machine or through standard observability infrastructure.

- OpenTelemetry traces can be used to debug slow SQL in Datasette
- datasette-otel-viewer enables local trace debugging
- datasette-otel-otlp-exporter sends traces to OTLP endpoints
- datasette-otel-file-exporter exports traces to JSON or Parquet, locally or in S3
- All three plugins were created by Alex