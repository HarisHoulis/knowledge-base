---
domain: ai-workflows
subdomain: model-training
concept: machine-unlearning
title: What Is Machine Unlearning and How It Works
sources:
  - title: "What Is Machine Unlearning And How It Works"
    url: "https://blog.bytebytego.com/p/what-is-machine-unlearning-and-how"
    author: "ByteByteGo"
    date: "2026-12-07"
---

# What Is Machine Unlearning and How It Works

Machine unlearning addresses the problem that deleting training data does not remove its influence on a trained model: parameter changes made during training persist even after the source files are gone. The article explains why this matters — privacy withdrawals, mislabeled data, data poisoning, and copyright concerns — and frames unlearning as removing a 'forget set' while preserving performance on a 'retain set', ideally matching a model retrained without the forgotten data.

The simplest approach is to retrain from scratch without the unwanted data, but this is expensive per deletion request. SISA (Sharded, Isolated, Sliced, Aggregated) mitigates cost by partitioning data into shards and slices with checkpoints, so only affected components are retrained — but it must be designed in from the start. For already-trained models, parameter-editing methods include gradient ascent (which can degrade unrelated abilities, motivating Negative Preference Optimization), SCRUB's teacher-student approach that preserves retained behavior, and influence-estimation corrections.

LLMs make forgetting harder because information appears in many forms (a novel, its reviews, summaries, quotations), so removing specific examples differs from removing knowledge of a topic, and penalizing all predictions in a passage can harm general language ability. Microsoft's 'Who's Harry Potter?' work constructed alternative training targets to reduce familiarity while keeping benchmark performance. Evaluation must test targeted information in varied forms (paraphrases, completions, probability comparisons, as in the TOFU benchmark) and also measure retained capabilities, since a model that outputs nonsense may appear to have forgotten but has simply lost value.

- Deleting training data does not undo the parameter changes it caused; unlearning targets that residual influence.
- Retraining without the forget set is the reference approach, but SISA-style sharding/checkpointing reduces cost and must be built into training design.
- Parameter-editing methods like gradient ascent can damage unrelated abilities; NPO and SCRUB aim to forget selectively while preserving retained behavior.
- LLMs complicate unlearning because knowledge is spread across many sources and entangled with general language ability.
- Evaluation must test both forgetting (across paraphrases and prompts) and retained performance, ideally against a retrained reference.