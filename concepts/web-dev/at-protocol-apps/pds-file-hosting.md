---
domain: web-dev
subdomain: at-protocol-apps
concept: pds-file-hosting
title: dbshare.town: Sharing SQLite Databases via AT Protocol and Bluesky
sources:
  - title: "dbshare.town publishes SQLite databases via AT Protocol and Bluesky"
    url: "https://simonwillison.net/2026/Dec/9/dbshare-town/"
    author: "Simon Willison"
    date: "2026-12-09"
---

# dbshare.town: Sharing SQLite Databases via AT Protocol and Bluesky

dbshare.town, built by Alex Garcia, is a platform for sharing SQLite databases on top of Bluesky's AT Protocol. While AT Protocol is mostly used for social posts, images, and videos, its Personal Data Server (PDS) mechanism can host other file types, and the protocol supports experimentation with new formats. dbshare.town stores public SQLite files directly on a user's PDS and supports private databases via the Spaces mechanism, which entered public beta on December 1st.

Simon Willison shared a copy of the NYC squirrel census as a SQLite database; the dbshare.town page links to the actual data stored in his PDS. The retrieval URL uses a stable `?did=` (identity) and `&cid=` (content hash) against the `com.atproto.sync.getBlob` endpoint, and Bluesky's PDS serves open CORS headers, so client-side apps like Datasette Lite can fetch the files directly.

A key architectural benefit is that hosting files in a PDS outsources content moderation and DMCA liability to the user's own provider, letting aggregator apps like dbshare.town avoid being responsible for hosting content themselves. Sign-in uses the AT Protocol handle with an OAuth dialog requesting scoped permissions: `repo:town.dbshare.*` collections, `blob:application/x-sqlite3` and `blob:image/*` upload types, and a `space:town.dbshare.vault` namespace that is private by default but grantable to specific users or groups.

Uploads go directly from the browser to the user's PDS via `com.atproto.repo.uploadBlob` with DPoP authorization, so the app need not proxy file uploads. Willison notes that signing into any web app with Bluesky/AT Protocol and pushing uploads directly to your PDS via a CORS-enabled API feels like a genuinely useful capability.

- AT Protocol PDS can host arbitrary file types like SQLite databases, not just social media content
- dbshare.town stores public databases in the user's own PDS and uses Spaces for private databases
- Open CORS headers on Bluesky's PDS let client-side apps like Datasette Lite fetch files directly
- Outsourcing hosting to user PDS reduces moderation and DMCA liability for aggregator apps
- OAuth scopes restrict the app to specific repo collections, blob types, and a private space namespace