---
domain: ai-workflows
subdomain: model-merging
concept: weight-merging-techniques
title: How To Make A Stronger Model By Stitching Together Multiple Models
sources:
  - title: "How To Make A Stronger Model By Stitching Together Multiple Models"
    url: "https://blog.bytebytego.com/p/how-to-make-a-stronger-model-by-stitching"
    author: "ByteByteGo"
    date: "Tue, 22 Dec 2026 16:30:46 GMT"
---

# How To Make A Stronger Model By Stitching Together Multiple Models

Model merging creates a new model by combining the weights or layers of existing checkpoints, reusing the results of prior training rather than running another training loop. Because the merged result keeps the same architecture and vocabulary, a merge of two compatible 7-billion-parameter models still has roughly 7 billion parameters and is served as a single model, unlike an ensemble that runs multiple models and combines predictions. Access to the actual checkpoint files is required; chat APIs alone are not enough.

The simplest starting point is merging models fine-tuned from the same base checkpoint with compatible architectures and tensor shapes, since shared ancestry gives their parameters correspondence. A shared base also lets you express each model as a task vector of fine-tuning deltas relative to the base, so the design question becomes how to combine those modifications. Shared ancestry makes combination plausible but does not guarantee the modifications are compatible, and a small update is not necessarily a sparse one.

Linear merging takes a weighted average of corresponding weights, optionally weighting one source more heavily, but the percentages indicate parameter contributions rather than promised shares of ability. Averaging can reduce quirks when fine-tuned models occupy a common region of good performance, yet opposing deltas can cancel and one-sided deltas can be halved. SLERP interpolates along a curved path using the angle between weight vectors, which avoids shrinking magnitude in the equal-length case, but it is a geometric choice rather than a measure of usefulness. TIES trims small deltas, elects a sign per position by total magnitude, and merges agreeing updates to avoid cancellation, at the cost of discarding updates that may have mattered. DARE randomly drops a fraction of deltas and rescales survivors to compensate, exploiting the observation that many fine-tuning updates are redundant, though aggressive dropping needs measurement and multiple random seeds. Frankenmerging instead assembles a model from intact blocks of different checkpoints, where the hard part is the connection between blocks and the need for compatible embeddings, tokenizer behavior, and output layers.

Across all of these methods, the article's recurring point is that the merge recipe does not by itself establish a better model: the relationship between sources, the merging method, and how success is measured all matter, and evaluation is what reveals whether a merge preserved useful abilities or averaged them away.

- Merging reuses existing checkpoints to produce a single model with roughly the parameter count and inference cost of one source, unlike an ensemble.
- Models fine-tuned from the same base checkpoint are the practical starting point, and their differences can be expressed as task vectors relative to that base.
- Linear averaging can cancel opposing deltas or halve one-sided ones; SLERP changes the interpolation path but is a geometric choice, not a guarantee of useful behavior.
- TIES trims small deltas and elects a sign by total magnitude to prevent cancellation, while DARE randomly drops and rescales deltas on the premise that many updates are redundant.
- Frankenmerging splices intact blocks from different checkpoints, but block compatibility and overall configuration must be validated experimentally.