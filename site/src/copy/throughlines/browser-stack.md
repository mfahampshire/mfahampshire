---
title: Browser stack
tags: [Rust to WASM, TypeScript]
href: https://www.npmjs.com/org/nymproject
order: 4
---

A browser has no raw sockets for sending traffic outside its sandbox, so the stack runs in a Web Worker as one Rust WASM module: [`smoltcp`](https://github.com/smoltcp-rs/smoltcp) for TCP and UDP, [`rustls`](https://github.com/rustls/rustls) for TLS, and DNS-over-HTTPS. This allows developers to interact with the Mixnet from a resource- and security-constrained WebView environment.
