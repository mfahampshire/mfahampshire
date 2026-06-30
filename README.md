I am one half of DevRel (developer focussed aspects - node operation is maintained by the other half of the team) and do integrations for the mixnet project Nym. 

Current work centers around: 
- Maintaining the [Nym docs](https://nym.com/docs)
- Working on the [Nym SDKs](https://nym.com/docs/developers) 

Recent work: 
- Implementing the [Diataxis framework](https://diataxis.fr/) for the Nym docs
- Debugging WASM runtime errors and multiple (Go + Rust) runtime interaction for [`mixFetch`](https://nym.com/docs/developers/typescript/playground/mixfetch) + modifying its concurrency restrictions
- Rust SDK [`stream`](https://nym.com/docs/developers/rust/stream) module + underlying `IpMixStream` SDK module
- [`smolmix`](https://nym.com/docs/developers/smolmix) Rust crate
- [crates.io](https://crates.io/search?q=nym) preparation and publication flows for majority of the Nym monorepo crates
- [`mix-*`](https://nym.com/docs/developers/playground) family of Typescript SDK libraries (drop-in-ish `fetch` and `websocket` MIxnet abstractions for WebView-based apps + private DNS resolution)  

Main focuses: 
- System programming with Rust (especially focussed on tunneling/networking abstractions)
- Using WASM for privacy-preserving code within the confines of browsers (e.g. userspace TCP/IP, certs, and security restrictions)
- Documentation 

*Note on Git commit heatmap: since we use squash-and-merge for PRs, the majority of the commits in the heatmap below are merged PRs into the Nym monorepo.*
