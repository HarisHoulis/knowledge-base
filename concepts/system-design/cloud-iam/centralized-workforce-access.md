---
domain: system-design
subdomain: cloud-iam
concept: centralized-workforce-access
title: AWS Account Access Manager: Centralized Workforce Access to IAM Roles Across Accounts
sources:
  - title: "AWS Introduces Centralized Workforce Access to IAM Roles Across Accounts"
    url: "https://www.infoq.com/news/2026/11/aws-centralized-workforce-access/"
    author: "Renato Losio"
    date: "2026-11-28"
---

# AWS Account Access Manager: Centralized Workforce Access to IAM Roles Across Accounts

AWS introduced Account Access Manager, a service that lets organizations centrally assign workforce users and groups to existing IAM roles across multiple accounts within an AWS Organization. Rather than requiring per-account role and trust-policy management, administrators can manage access assignments from a single point.

The feature is designed to work with existing IAM roles, preserving custom trust policies and attribute-based access control (ABAC) configurations rather than forcing a migration to a new model. This means teams can adopt centralized assignment without reworking the access controls they already rely on.

According to the report, the change also improves individual identity attribution and auditability, since access is tied to specific workforce identities rather than shared or assumed roles. The announcement was covered by Renato Losio on InfoQ.

- Account Access Manager centrally assigns workforce users and groups to existing IAM roles across an AWS Organization.
- Existing custom trust policies and ABAC configurations are preserved, avoiding forced migration.
- The approach improves individual identity attribution and auditability of access.