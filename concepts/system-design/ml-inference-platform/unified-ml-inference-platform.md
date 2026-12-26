---
domain: system-design
subdomain: ml-inference-platform
concept: unified-ml-inference-platform
title: Netflix at QCon AI NY 2026: One Infrastructure, Every Model
sources:
  - title: "Netflix at QCon AI NY 2026: One Infrastructure, Every Model"
    url: "https://www.infoq.com/news/2026/12/netflix-ml-inference-platform/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture+%26+Design"
    author: "Andrew Hoblitzell"
    date: "2026-12-26"
---

# Netflix at QCon AI NY 2026: One Infrastructure, Every Model

At QCon AI New York 2026, Netflix's Rajat Shah and Fan Yang described five years of work consolidating ML inference onto a single platform that now serves roughly one million requests per second across more than 300 models. The talk traced the evolution from early, fragmented serving setups to one shared infrastructure for every model.

Key architectural changes included moving inference out of the JVM, replacing the Switchboard router with Lightbulb, and introducing a Kubernetes backend to handle models too large to fit on a single eight-GPU node. Together these changes let the platform scale to a large and diverse model fleet while keeping a common serving path.

- Netflix consolidated ML inference onto one platform serving about one million requests per second across more than 300 models over five years
- Inference was moved out of the JVM as part of the platform's evolution
- The Switchboard router was replaced by Lightbulb
- A Kubernetes backend was added for models too large for a single eight-GPU node