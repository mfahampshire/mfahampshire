---
title: Rust SDK
tags: [Rust, userspace networking]
href: https://crates.io/crates/nym-smolmix
order: 3
---

The Rust SDK lets an application use the Mixnet at several levels: messages with anonymous replies, byte streams that work like TCP sockets, a TCP proxy, and TCP and UDP sockets to hosts on the internet through a userspace network stack. I built the stream layer, the TCP proxy, the client pool and the [`smolmix`](https://crates.io/crates/nym-smolmix) crates. I also wrote the C++ and Go bindings and set up the crates.io releases.
