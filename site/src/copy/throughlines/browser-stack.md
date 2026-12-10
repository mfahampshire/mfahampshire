---
title: Browser stack
tags: [Rust to WASM, TypeScript]
href: https://www.npmjs.com/package/@nymproject/mix-fetch
order: 4
---

A browser has no raw sockets, so the stack runs in a Web Worker as one Rust WASM module: smoltcp for TCP and UDP, rustls for TLS, and DNS-over-HTTPS.
