---
domain: system-design
subdomain: cloud-storage
concept: ebs-adaptive-multi-az-volumes
title: AWS Introduces Usage-Based EBS Storage and Multi-AZ Volumes
sources:
  - title: "AWS Introduces Usage-Based EBS Storage and Multi-AZ Volumes"
    url: "https://www.infoq.com/news/2026/12/aws-ebs-adaptive-volumes/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Renato Losio"
    date: "Sat, 26 Dec 2026 05:09:00 GMT"
---

# AWS Introduces Usage-Based EBS Storage and Multi-AZ Volumes

AWS has introduced two new features for Amazon EBS: Adaptive Volumes (gp3a and io2a), which charge based on the actual data stored rather than provisioned capacity, reducing storage costs for underutilized volumes. Multi-AZ volumes synchronously replicate data across two Availability Zones, providing zero data loss in the event of a failover.

- Adaptive Volumes (gp3a and io2a) bill on actual data stored instead of provisioned capacity, lowering costs for underutilized volumes.
- Multi-AZ volumes synchronously replicate data across two Availability Zones.
- Multi-AZ replication provides zero data loss in the event of a failover.