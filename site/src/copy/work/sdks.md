The [Nym SDKs](https://nym.com/docs/developers) let Rust, browser and Node.js applications use the Mixnet. The [SDK docs](https://nym.com/docs/developers) list each package.

### Rust

The Rust SDK lets an application use the Mixnet at several levels: messages with anonymous replies, byte streams that work like TCP sockets, a TCP proxy, and TCP and UDP sockets to hosts on the internet through a userspace network stack.

- Streams: the first stream abstraction ([nym#4743](https://github.com/nymtech/nym/pull/4743)), then `AsyncRead` and `AsyncWrite` streams on the client ([nym#6318](https://github.com/nymtech/nym/pull/6318), [nym#6320](https://github.com/nymtech/nym/pull/6320)), with framing ([nym#6573](https://github.com/nymtech/nym/pull/6573)) and keepalive ([nym#7120](https://github.com/nymtech/nym/pull/7120)).
- The TCP proxy ([nym#5354](https://github.com/nymtech/nym/pull/5354)) and the client pool ([nym#5188](https://github.com/nymtech/nym/pull/5188)).
- [`smolmix`](https://crates.io/crates/nym-smolmix) ([nym#6321](https://github.com/nymtech/nym/pull/6321)): TCP and UDP sockets to hosts on the internet, with [`smoltcp`](https://github.com/smoltcp-rs/smoltcp) as the userspace stack. Later work cleaned up the smol crates ([nym#6996](https://github.com/nymtech/nym/pull/6996)).
- Bindings for C++ ([nym#4348](https://github.com/nymtech/nym/pull/4348)) and Go ([nym#4394](https://github.com/nymtech/nym/pull/4394)).
- The crates.io releases ([nym#6270](https://github.com/nymtech/nym/pull/6270), [nym#6343](https://github.com/nymtech/nym/pull/6343)), feature flags ([nym#7123](https://github.com/nymtech/nym/pull/7123)) and a choice of TLS provider ([nym#7465](https://github.com/nymtech/nym/pull/7465)).

### Rust to WASM

A browser has no raw sockets for sending traffic outside its sandbox, so the stack runs in a Web Worker as one Rust WASM module: `smoltcp` for TCP and UDP, [`rustls`](https://github.com/rustls/rustls) for TLS, and DNS-over-HTTPS. This allows developers to interact with the Mixnet from a resource- and security-constrained WebView environment.

- The browser build of `smolmix`, which is the second version of mix-fetch ([nym#6784](https://github.com/nymtech/nym/pull/6784)). The first version ran Go WASM for HTTP and Rust WASM for SOCKS5. The new build is one Rust WASM crate that exits through the IP packet router, with headless Playwright tests.
- Removal of the old WASM packages that the new build replaces: the full WASM client, the browser extension, the Node tester and `dom-utils` ([nym#6796](https://github.com/nymtech/nym/pull/6796), [nym#6798](https://github.com/nymtech/nym/pull/6798), [nym#6800](https://github.com/nymtech/nym/pull/6800), [nym#6801](https://github.com/nymtech/nym/pull/6801)).
- A fix for TLS handshakes in the browser: smoltcp's retransmission timer fired before a mixnet round trip could finish, so the WASM build uses a patched smoltcp fork ([nym#6846](https://github.com/nymtech/nym/pull/6846)).
- A fix for `Instant` in the WASM build, and browser smoke tests in Chromium and Firefox that gate each release ([nym#7077](https://github.com/nymtech/nym/pull/7077)).

### TypeScript and Node.js

The TypeScript packages, `mix-fetch`, `mix-tunnel`, `mix-dns` and `mix-websocket`, wrap the WASM module. They run in a browser, a WebView or Node.js 22 or later ([nym#7498](https://github.com/nymtech/nym/pull/7498)).

- TypeScript packages on top of the module, with replacements for `fetch` and `WebSocket` ([nym#6839](https://github.com/nymtech/nym/pull/6839)).
- Connection retry and DNS-over-HTTPS in `mixFetch` ([nym#7151](https://github.com/nymtech/nym/pull/7151)).
- `fetch()` arguments in `mixFetch`, and `mixGetUrl` for ethers ([nym#7491](https://github.com/nymtech/nym/pull/7491)).
- A Node.js entry point for `mix-tunnel` ([nym#7481](https://github.com/nymtech/nym/pull/7481)).
