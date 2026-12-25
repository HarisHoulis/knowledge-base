---
domain: java-tools
subdomain: parquet-jvm-library
concept: parallel-parquet-writing
title: Hardwood 1.1 Evolves the AI-Native Parquet Reader Into a Parallel Writer for Local and S3 Storage
sources:
  - title: "Hardwood 1.1 Evolves the AI-Native Parquet Reader Into a Parallel Writer for Local and S3 Storage"
    url: "https://www.infoq.com/news/2026/12/java-parquet-writer/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Olimpiu Pop"
    date: "Fri, 25 Dec 2026 06:06:00 GMT"
---

# Hardwood 1.1 Evolves the AI-Native Parquet Reader Into a Parallel Writer for Local and S3 Storage

Hardwood 1.1, a JVM library for Apache Parquet, extends its existing reader with multi-threaded writing to both local storage and S3. The release also brings faster reads and new format features such as ALP encoding, according to the InfoQ report by Olimpiu Pop.

The project relies on automated benchmarks, which in this release caught a performance regression. Upgrading to 1.1 requires handling breaking changes, and both ALP and ColumnWriter remain experimental.

Overall, the release positions Hardwood as a more complete Parquet tool for JVM applications that need to read and write columnar data across local and cloud storage.

- Hardwood 1.1 adds multi-threaded Parquet writing to local storage and S3 alongside its reader.
- The release includes faster reads and new format features such as ALP encoding.
- Automated benchmarks caught a performance regression.
- Upgrading involves breaking changes; ALP and ColumnWriter are still experimental.