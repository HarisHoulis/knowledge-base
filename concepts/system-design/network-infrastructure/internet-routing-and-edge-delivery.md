---
domain: system-design
subdomain: network-infrastructure
concept: internet-routing-and-edge-delivery
title: The Hidden Infrastructure of the Internet
sources:
  - title: "The Hidden Infrastructure of the Internet"
    url: "https://blog.bytebytego.com/p/the-hidden-infrastructure-of-the"
    author: "ByteByteGo"
    date: "Thu, 31 Dec 2026 16:31:08 GMT"
---

# The Hidden Infrastructure of the Internet

ByteByteGo explains the network layer that architecture diagrams collapse into a single arrow between a user's terminal and an application server. Two users sitting side by side in New York can resolve the same website name to the same IP address yet be routed to servers in different cities, because the path depends on the networks in between rather than on the address alone.

The article walks through the resolution and routing stack. DNS is a hierarchy of delegation — root servers point to top-level domain servers, which point to authoritative name servers — and recursive resolvers cache answers for the duration of the TTL, which is why IP changes propagate slowly and why TTLs should be lowered ahead of a migration. The internet itself is a set of independently operated autonomous systems (AS) that interconnect through paid transit, direct peering, or shared Internet Exchange Points (IXPs). BGP announces IP prefixes between these networks and selects routes based on commercial agreements and operational policy rather than latency; routers build forwarding tables in advance, and route withdrawals propagate through a process called convergence.

Physical distance still matters. Undersea fiber carries intercontinental traffic at roughly 200 kilometers per millisecond, so a 6000-kilometer link implies about 60 milliseconds of round-trip time before any processing or queuing delay — enough that three sequential database queries across that link cost roughly 180 milliseconds, which is why combining them into one call is a major optimization. Anycast addresses this by announcing the same IP prefix from multiple locations, so BGP routing decides which site serves a given user; a failed site can withdraw its route and traffic shifts without a DNS change, though in-flight connections may need to reconnect.

CDNs build on these primitives. Edge locations (points of presence) are selected via DNS — often guessing user location from a resolver's address, with some resolvers forwarding part of the user's IP — via anycast, or a combination of both. A cache hit is served immediately; a miss may fall back to a regional cache and then to the origin, with the edge storing a copy if caching rules allow. The article closes by noting that even hundreds of edge locations serving static assets may still depend on a single database server.

- DNS is a delegated hierarchy with TTL-based caching, so IP changes take time to propagate and TTLs should be lowered before a migration.
- The internet is a mesh of autonomous systems joined by transit, peering, and IXPs; BGP picks routes by policy and cost, not latency, and route changes require convergence.
- Undersea fiber imposes hard latency floors (~200 km/ms), making round trips expensive and favoring batched or combined remote calls.
- Anycast announces one IP prefix from many sites so routing selects the serving location, enabling failover without DNS changes, at the cost of breaking in-flight connections.
- CDNs select edge locations via DNS, anycast, or both, serving cache hits directly and falling back to regional caches or the origin on misses.