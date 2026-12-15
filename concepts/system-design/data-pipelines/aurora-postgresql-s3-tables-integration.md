---
domain: system-design
subdomain: data-pipelines
concept: aurora-postgresql-s3-tables-integration
title: AWS Previews Aurora PostgreSQL Integration with S3 Tables
sources:
  - title: "AWS Previews Aurora PostgreSQL Integration with S3 Tables"
    url: "https://www.infoq.com/news/2026/12/postgresql-s3-tables-integration/"
    author: "Sergio De Simone"
    date: "2026-12-15"
---

# AWS Previews Aurora PostgreSQL Integration with S3 Tables

AWS has introduced a fully managed integration between Amazon Aurora PostgreSQL and Amazon S3 Tables, currently in preview. The integration continuously replicates data from Aurora PostgreSQL into S3 Tables using the open Apache Iceberg format, removing the need for developers to build and maintain their own data pipelines.

By handling replication as a managed service, AWS aims to simplify analytics and data lake workflows that previously required custom ETL tooling between transactional PostgreSQL databases and S3-based storage.

- Fully managed integration between Aurora PostgreSQL and S3 Tables, in preview
- Continuous replication of data from Aurora PostgreSQL to S3 Tables
- Data stored in the open Apache Iceberg format
- Eliminates the need to build and maintain custom data pipelines