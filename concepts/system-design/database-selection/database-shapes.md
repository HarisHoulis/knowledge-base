---
domain: system-design
subdomain: database-selection
concept: database-shapes
title: The Different Database Shapes and Why They Exist
sources:
  - title: "The Different Database Shapes and Why They Exist"
    url: "https://blog.bytebytego.com/p/the-different-database-shapes-and"
    author: "ByteByteGo"
    date: "Thu, 24 Dec 2026 16:30:54 GMT"
---

# The Different Database Shapes and Why They Exist

ByteByteGo's article frames database choice around access patterns rather than labels like SQL or NoSQL, which "tell us very little about these demands." An access pattern is defined by what you know when a request arrives, what you need back, how often the request happens, how long you can wait, and how frequent writes are. The running example is a music app with 10 million playlists: storing each playlist as an ordered list of song IDs makes playback easy, but finding every playlist containing a withdrawn song requires either scanning all 10 million lists or maintaining a reverse index — which costs extra write work and storage. The first design decision is therefore which facts should live together: a relational model with joins and foreign keys suits queries across entities, while a document database lets an invoice keep its own billing address, items and prices so last year's invoice doesn't show a customer's new city. The question is "whether two values that happen to be equal today should always change together."

The article then walks through shapes matched to specific needs. Key-value stores excel when you already know the key, as with a short link code, but a lookup by domain buried inside the value needs an index, and a single viral key defeats even distribution across servers; read consistency becomes the concern, since a global secondary index typically offers only eventual consistency. Wide-column databases address keys that lead to millions of records — a chat channel with five years of history — using partition keys to decide which rows and machines belong together and clustering columns to order rows within a partition, at the risk of hot partitions and duplicated tables for alternate access paths. Replication raises the quorum trade-off: waiting for a majority of replicas on reads and writes guarantees overlap with the write, but reduces availability when replicas are unreachable. Time-series databases handle steady measurement streams with interval queries, chunk skipping, precomputed summaries and retention policies, but aggregation can hide the spike you care about — 20°C for 59 seconds and 80°C for one second averages to 21°C — and late-arriving readings force a decision about how far back to recalculate.

For tracing relationships, object databases preserve references between objects, graph databases follow incoming "contains" relationships from a faulty bearing up to finished products and explain why each appears on a recall list, and relational databases can do the same with recursive queries — with graph becoming preferable when path exploration is routine. For searching, full-text engines build an inverted index over terms, while vector databases index embeddings so a question can match a passage with different wording, at the cost of updating vectors on every edit and accepting approximate search (measured as recall at 10 against an exact search).

The closing section argues that polyglot persistence is justified only when the added operational burden — monitoring, upgrades, failure recovery — is outweighed by a real bottleneck. In a job-site example, the relational database keeps the official vacancy status while a separate search engine serves queries; the transactional outbox pattern saves the change and a record of the update to send in the same transaction, with a background worker retrying delivery and version numbers preventing a delayed update from reopening a closed job. Monitoring lag and practising rebuilds remain necessary.

- Choose a database shape by access pattern — what you know at request time, what you need back, frequency, latency tolerance and write rate — not by SQL vs NoSQL labels.
- Indexes trade extra write work and storage for faster reads; decide whether the lookup is rare enough for a scan or frequent enough to justify the index.
- Decide whether two values that are equal today should always change together — e.g. an invoice's historical billing address versus a customer's current address.
- Keys that lead to millions of records need partitioning and ordering (partition and clustering columns), and replication introduces a quorum trade-off between consistency and availability.
- Add a second database only when a measured bottleneck justifies the operational cost, and keep one system authoritative with a transactional outbox to propagate changes reliably.