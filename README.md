Website, writing and the full log: [mfahampshire.pages.dev](https://mfahampshire.pages.dev)

I build two things at [Nym](https://nym.com), a mixnet that hides who communicates with whom: constrained knowledge bases, and SDKs that are networking abstractions over the mixnet. I am the network and developer half of DevRel there. I maintain the [Nym docs](https://nym.com/docs) and the SDKs, and I do integrations.

**Knowledge bases.** I build constrained knowledge bases, so that agents can reason inside guardrails, and so that documentation for people can be made for each reader with no need to maintain several hand-written versions. A knowledge base here is a set of typed records, the relations between them, and checks against the code.

**SDKs.** The mixnet carries IP packets to an exit gateway, so [`smolmix`](https://nym.com/docs/developers/smolmix) runs a userspace TCP/IP stack ([smoltcp](https://docs.rs/smoltcp)) on top of it and gives a Rust application `TcpStream` and `UdpSocket` types that work with tokio. The same crate compiles to WebAssembly for the browser, where a page has no raw sockets. The [browser stack](https://nym.com/docs/developers/mix-architecture) therefore brings its own network stack: one WASM module in a Web Worker holds the mixnet client, smoltcp for TCP and UDP, and rustls for TLS, and its one connection to the outside is a WebSocket to an entry gateway. The npm packages on top give a web application replacements for `fetch` and `WebSocket` that go through the mixnet.

| Language | Packages |
|---|---|
| Rust (crates.io) | [`nym-sdk`](https://crates.io/crates/nym-sdk), [`nym-smolmix`](https://crates.io/crates/nym-smolmix), [`nym-smol-core`](https://crates.io/crates/nym-smol-core), [`nym-smoldvpn`](https://crates.io/crates/nym-smoldvpn), [`nym-swizzle`](https://crates.io/crates/nym-swizzle), [`nym-swizzle-zcash`](https://crates.io/crates/nym-swizzle-zcash), [`nym-bridges`](https://crates.io/crates/nym-bridges) |
| TypeScript (npm) | [`@nymproject/sdk`](https://www.npmjs.com/package/@nymproject/sdk), [`@nymproject/mix-fetch`](https://www.npmjs.com/package/@nymproject/mix-fetch), [`@nymproject/mix-tunnel`](https://www.npmjs.com/package/@nymproject/mix-tunnel), [`@nymproject/mix-dns`](https://www.npmjs.com/package/@nymproject/mix-dns), [`@nymproject/mix-websocket`](https://www.npmjs.com/package/@nymproject/mix-websocket) |

## Now

An agent writes this section each week, and a script checks the text before it writes the file: it rejects any pull request link that is not one of my merged public pull requests.

<!-- agent:start -->
_An agent (claude-opus-5-5) writes this section from my pull requests and OpenSpec changes in public `nymtech` repositories. It covers the last 365 days. Last updated: 2026-12-09. Full log, with no time limit: [HISTORY.md](HISTORY.md)._

### Latest: mix-fetch 3.1.1 published, nym-ts shard checked (2026-12-09)

mix-fetch 3.1.1 and mix-tunnel, mix-dns and mix-websocket 0.3.6 were published ([nym#7513](https://github.com/nymtech/nym/pull/7513)). The version numbers on the docs pages match these releases.

The `mcp-checks` run in retrieval-indexer now runs the probe file of the `nym-ts/code` shard ([retrieval-indexer#15](https://github.com/nymtech/retrieval-indexer/pull/15)). The file is `documentation/mcp-probes/retrieval-ts.json` in nym. The daily checks cover the probes of the shard, its freshness against `develop` and the chunk count of each root. The producer table in the README lists the shard. The first write of the shard held 1012 chunks, and the probe file passed 7 of 7 checks against nym.com.

### Current work by area

#### TypeScript SDK

- mix-fetch 3.1.1 and mix-tunnel, mix-dns and mix-websocket 0.3.6 were published ([nym#7513](https://github.com/nymtech/nym/pull/7513)). mix-fetch 3.1.0 and the 0.3.5 packages were published before them ([nym#7497](https://github.com/nymtech/nym/pull/7497)).
- `mixFetch` takes the same arguments as `fetch()`, and the new `mixGetUrl` function is a `getUrlFunc` for ethers v6 ([nym#7491](https://github.com/nymtech/nym/pull/7491)).
- mix-fetch, mix-dns and mix-websocket run in Node.js 22 or later through a `src/node.ts` entry point in mix-tunnel ([nym#7481](https://github.com/nymtech/nym/pull/7481)).
- mix-fetch 3.0.4 ([nym#7452](https://github.com/nymtech/nym/pull/7452)), 3.0.3 ([nym#7445](https://github.com/nymtech/nym/pull/7445)) and 3.0.2 ([nym#7424](https://github.com/nymtech/nym/pull/7424)) were released with the matching mix-tunnel, mix-dns and mix-websocket versions. The `publish-sdk-npm` workflow runs on ubuntu-24.04, because Playwright 1.60 cannot install browsers on ubuntu-latest ([nym#7424](https://github.com/nymtech/nym/pull/7424)).
- The publishing guide gives the `latest` dist-tag to final releases at or above the current major, and `next` to prereleases and backports ([nym#7218](https://github.com/nymtech/nym/pull/7218)).
- The setup UI and the playground take a list of DNS-over-HTTPS endpoints. IPR auto-discovery takes a timeout for each candidate and a limit on candidates ([nym#7216](https://github.com/nymtech/nym/pull/7216)).
- Name resolution uses configurable DNS-over-HTTPS endpoints and rotates to another resolver on failure. Tunnel setup can retry several exit gateways ([nym#7151](https://github.com/nymtech/nym/pull/7151)).
- Patch releases of the four packages were published ([nym#7079](https://github.com/nymtech/nym/pull/7079)), and the docs show their versions ([nym#7081](https://github.com/nymtech/nym/pull/7081)).
- Release builds run smoke tests in Chromium and Firefox, with a skip option and traces on failure. A timing fix covers WebAssembly ([nym#7077](https://github.com/nymtech/nym/pull/7077)).
- The tunnel reports named lifecycle states and structured failure reasons. The docs cover publishing to crates.io and npm ([nym#7075](https://github.com/nymtech/nym/pull/7075)).
- Tunnel setup accepts an optional preferred gateway ([nym#6888](https://github.com/nymtech/nym/pull/6888)).
- The docs have demos for ENS and IPFS content and for a Sepolia Railgun wallet over the mixnet ([nym#6872](https://github.com/nymtech/nym/pull/6872)).

#### Docs MCP server and retrieval index

- `mcp-checks` runs the probe file of the `nym-ts/code` shard ([retrieval-indexer#15](https://github.com/nymtech/retrieval-indexer/pull/15)). That shard indexes the TypeScript packages, their examples and `wasm/smolmix` from the head of `develop` ([nym#7499](https://github.com/nymtech/nym/pull/7499)).
- `AGENTS.md` in nym tells coding agents to check claims with `search_docs` or `search_code` on the docs MCP server and to cite the link ([nym#7485](https://github.com/nymtech/nym/pull/7485)).
- The code shard follows the newest `nym-binaries-v*` release and the docs shard follows `develop`. `cd-retrieval-store.yml` has a separate job for each ([nym#7476](https://github.com/nymtech/nym/pull/7476)). nym-vpn-client pins retrieval-indexer v0.6.1 and checks the freshness of its shards ([nym-vpn-client#7272](https://github.com/nymtech/nym-vpn-client/pull/7272)).
- retrieval-indexer v0.6.1 lets the docs and code shards track different commits, and one bad probe file no longer stops the others ([retrieval-indexer#12](https://github.com/nymtech/retrieval-indexer/pull/12)). v0.6.0 drops file headers that hold only imports and adds store checks ([retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11)).
- `/api/mcp` reads from the retrieval store alone. The docs build no longer generates the index files, which removes about 120 MB from the function ([nym#7457](https://github.com/nymtech/nym/pull/7457)).
- nym-vpn-client writes its code and docs shards to the store on each `nym-vpn-v*` release ([nym-vpn-client#7160](https://github.com/nymtech/nym-vpn-client/pull/7160)) and runs a probe file after each write ([nym-vpn-client#7222](https://github.com/nymtech/nym-vpn-client/pull/7222)). `mcp-checks` runs that probe file ([retrieval-indexer#10](https://github.com/nymtech/retrieval-indexer/pull/10)).
- `retrieval-mcp-check` runs probe files against a deployed MCP endpoint, and `mcp-checks` runs them against nym.com each day ([retrieval-indexer#5](https://github.com/nymtech/retrieval-indexer/pull/5)). Results go to Zulip ([retrieval-indexer#9](https://github.com/nymtech/retrieval-indexer/pull/9), [retrieval-indexer#6](https://github.com/nymtech/retrieval-indexer/pull/6)). The nym checks are probe files in `documentation/mcp-probes/` ([nym#7456](https://github.com/nymtech/nym/pull/7456)).
- `storeConnection` passes a private CA to pg ([retrieval-indexer#2](https://github.com/nymtech/retrieval-indexer/pull/2)), and nym connects with it ([nym#7455](https://github.com/nymtech/nym/pull/7455)). The README covers store setup ([retrieval-indexer#3](https://github.com/nymtech/retrieval-indexer/pull/3)), a test URL lost its port ([retrieval-indexer#4](https://github.com/nymtech/retrieval-indexer/pull/4)), and the schema moved to node-pg-migrate ([retrieval-indexer#1](https://github.com/nymtech/retrieval-indexer/pull/1)).
- The retrieval code moved from nym into the `@nymproject/retrieval-indexer` package, with a tree-sitter chunker ([nym#7405](https://github.com/nymtech/nym/pull/7405)).
- Links that start with `/` are absolute in the Markdown copies and the search index ([nym#7444](https://github.com/nymtech/nym/pull/7444)).
- The docs gained the MCP retrieval server and a revised threat model ([nym#7027](https://github.com/nymtech/nym/pull/7027)).

#### Rust SDK and crates

- `nym-sdk` has `tls-ring` and `tls-aws-lc-rs` features that select the rustls crypto provider ([nym#7465](https://github.com/nymtech/nym/pull/7465)).
- nym uses nym-bridges 0.4.0 from crates.io ([nym#7448](https://github.com/nymtech/nym/pull/7448)).
- `tools/internal/bump-manifest-versions.sh` writes the release version into the workspace dependency pins ([nym#7443](https://github.com/nymtech/nym/pull/7443)). Fixes to the release workflows unblocked the 3.0.0 crate release ([nym#7436](https://github.com/nymtech/nym/pull/7436)).
- The crate publishing dry run checks semver compatibility against the latest crates.io releases ([nym#7354](https://github.com/nymtech/nym/pull/7354)).
- `nym-sdk` has feature flags for storage, SOCKS5, IPR, streams, TCP proxying and client pools ([nym#7123](https://github.com/nymtech/nym/pull/7123)).
- SDK streams send Ping and Pong keepalives and report `PeerUnresponsive` ([nym#7120](https://github.com/nymtech/nym/pull/7120)). Streams acknowledge establishment and track peer activity ([nym#7098](https://github.com/nymtech/nym/pull/7098)).
- Swizzle 1.21.5 was released to crates.io with docs for the Zcash crate ([nym#7094](https://github.com/nymtech/nym/pull/7094)), after a reorder of workspace dependencies for publication ([nym#7093](https://github.com/nymtech/nym/pull/7093)).
- The smol crates carry the `nym-` prefix, including the `nym-smoldvpn` family ([nym#6996](https://github.com/nymtech/nym/pull/6996)).
- IPR tunnels support IP packet protocol version 10 and negotiate the tunnel MTU ([nym#6962](https://github.com/nymtech/nym/pull/6962)).
- nym-bridges was prepared for crates.io ([nym-bridges#38](https://github.com/nymtech/nym-bridges/pull/38)), and only its library crate is published ([nym-bridges#40](https://github.com/nymtech/nym-bridges/pull/40)).
- The Rust SOCKS5 module discovers network requesters and can restrict them by country ([nym#6920](https://github.com/nymtech/nym/pull/6920)).
- The docs show crate version 1.21.2, and a CI step bumps the docs versions ([nym#6922](https://github.com/nymtech/nym/pull/6922)).

#### Codex and OpenSpec

- `push.mts` writes snippet records and OpenSpec specifications into a codex checkout and fails when a spec has no requirement ([nym#7478](https://github.com/nymtech/nym/pull/7478)).
- [nym#7352](https://github.com/nymtech/nym/pull/7352) added the codex snippets.
- The stream liveness change was archived as specifications for establishment acknowledgements and keepalive ([nym#7141](https://github.com/nymtech/nym/pull/7141)).
- The crate rename change was archived with the `nym-` names in the specifications ([nym#6997](https://github.com/nymtech/nym/pull/6997)).

#### Docs pages

- The docs name the runtime of each TypeScript package and add Node.js examples ([nym#7498](https://github.com/nymtech/nym/pull/7498)).
- New pages cover Node.js, viem, ethers, the request shape and cancellation for mix-fetch ([nym#7492](https://github.com/nymtech/nym/pull/7492)).
- The nym-client, nym-socks5-client and nym-cli pages have command tables checked against the clap definitions ([nym#7447](https://github.com/nymtech/nym/pull/7447)).
- A page explains how the docs are checked, and the MCP page moved to "Use these docs with AI" ([nym#7429](https://github.com/nymtech/nym/pull/7429)).
- The TypeDoc API reference was regenerated into the Nextra 4 content folder ([nym#7434](https://github.com/nymtech/nym/pull/7434)).
- Developer and network pages have corrected stream-rate and latency facts ([nym#7393](https://github.com/nymtech/nym/pull/7393)).
- `ci-docs-autodoc` runs on dispatch alone ([nym#7312](https://github.com/nymtech/nym/pull/7312)).
- The docs moved to Nextra 4 ([nym#7198](https://github.com/nymtech/nym/pull/7198)).
- A page covers the anon-rpc worker ([nym#7222](https://github.com/nymtech/nym/pull/7222)).
- The Rust SDK pages list the cargo feature flags ([nym#7122](https://github.com/nymtech/nym/pull/7122)).
- The threat model separates direct connections from mixnet connections ([nym#7192](https://github.com/nymtech/nym/pull/7192)).
- A page explains what a Nym client is, and a page covers exit security ([nym#7131](https://github.com/nymtech/nym/pull/7131)).
- New guides cover per-endpoint integrations and browser or WebView applications ([nym#7089](https://github.com/nymtech/nym/pull/7089)).
- `nym-smoldvpn` has its own docs section ([nym#7000](https://github.com/nymtech/nym/pull/7000)).
- A page covers the Rust SOCKS5 module and requester discovery ([nym#6928](https://github.com/nymtech/nym/pull/6928)).

### Upcoming

_Upcoming lists only work that has a public record: an open pull request in a public nymtech repository, or an open OpenSpec change on the default branch of one._

- Specifications for the mixnet core mechanisms ([nym#7395](https://github.com/nymtech/nym/pull/7395), draft). They belong to [add-codex-snippets](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-codex-snippets), which pushes generated records and specs to codex and defines the Sphinx format, cover traffic and mix delay. 73 of 147 tasks are done.
- The shared retrieval index will serve more repositories from one store ([add-shared-retrieval-index](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-shared-retrieval-index), 22 of 36 tasks). A coverage gate will fail when an indexed root has no probe ([add-code-index-coverage-gate](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-code-index-coverage-gate), 5 of 8 tasks).
- The WASM tunnel will rotate to another exit when a handshake fails ([add-ipr-connect-retry](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-ipr-connect-retry), 14 of 20 tasks) and resolve names with DNS-over-HTTPS ([switch-mixdns-to-doh](https://github.com/nymtech/nym/tree/develop/openspec/changes/switch-mixdns-to-doh), 20 of 28 tasks). Three proposals have no tasks done: HTTP/2 for DoH ([add-doh-http2](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-doh-http2), 0 of 15), entry gateway rotation ([add-entry-gateway-rotation](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-entry-gateway-rotation), 0 of 11) and a probe that measures connection setup across many exits ([add-connection-probe-harness](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-connection-probe-harness), 0 of 18).
- The mixnet playground will get a speed test with a traffic-shape simulator, a throughput ramp and an RTT histogram ([nym#7464](https://github.com/nymtech/nym/pull/7464), draft).
- Rust SDK work: docs for the `tls-ring` and `tls-aws-lc-rs` features ([nym#7466](https://github.com/nymtech/nym/pull/7466), draft), a SOCKS5 listener that binds its port before the client starts ([nym#6929](https://github.com/nymtech/nym/pull/6929), draft), and a nym-bridges bump to 0.4.1-rc.1 ([nym-bridges#128](https://github.com/nymtech/nym-bridges/pull/128), in review). The semver release gate will fail a release whose version number is too small for its API change ([add-semver-release-gate](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-semver-release-gate), 10 of 15 tasks).
- The record of the Nextra 4 docs migration covers the cleanup, the generator changes and the App Router move ([nextra-4-docs-migration](https://github.com/nymtech/nym/tree/develop/openspec/changes/nextra-4-docs-migration), 30 of 44 tasks).

<details>
<summary>Merged pull requests in public nymtech repositories in the last 365 days, since 2025-12-10 (119)</summary>

| Merged | PR | Title |
|---|---|---|
| 2026-12-09 | [nym#7513](https://github.com/nymtech/nym/pull/7513) | chore: TS SDK 0.3.6 / mix-fetch 3.1.1 |
| 2026-12-09 | [retrieval-indexer#15](https://github.com/nymtech/retrieval-indexer/pull/15) | mcp-checks: nym's nym-ts code shard probe file |
| 2026-12-08 | [nym#7498](https://github.com/nymtech/nym/pull/7498) | Docs: name the runtime of each TypeScript package, and add Node.js examples |
| 2026-12-08 | [nym#7499](https://github.com/nymtech/nym/pull/7499) | Index the TypeScript packages from develop in a separate code shard |
| 2026-12-07 | [nym#7497](https://github.com/nymtech/nym/pull/7497) | chore: TS SDK 0.3.5 / mix-fetch 3.1.0 |
| 2026-12-07 | [nym#7492](https://github.com/nymtech/nym/pull/7492) | Document fetch() arguments, cancellation, viem and ethers for mix-fetch |
| 2026-12-07 | [nym#7491](https://github.com/nymtech/nym/pull/7491) | Accept fetch() arguments in mixFetch and add mixGetUrl for ethers |
| 2026-12-07 | [nym#7481](https://github.com/nymtech/nym/pull/7481) | Run mix-fetch, mix-dns and mix-websocket in Node.js |
| 2026-12-04 | [nym#7485](https://github.com/nymtech/nym/pull/7485) | Add agent instruction files for the Nym docs MCP |
| 2026-12-03 | [nym#7476](https://github.com/nymtech/nym/pull/7476) | Docs MCP: nym code indexed at releases, retrieval-indexer v0.6.1, how the MCP server finds an answer |
| 2026-12-03 | [nym#7465](https://github.com/nymtech/nym/pull/7465) | nym-sdk: tls-ring and tls-aws-lc-rs features to select the rustls crypto provider |
| 2026-12-03 | [nym#7478](https://github.com/nymtech/nym/pull/7478) | Codex push: records and OpenSpec specifications, no pages |
| 2026-12-02 | [nym-vpn-client#7272](https://github.com/nymtech/nym-vpn-client/pull/7272) | Retrieval indexer: pin v0.6.1, store checks for the vpn shards |
| 2026-11-30 | [retrieval-indexer#12](https://github.com/nymtech/retrieval-indexer/pull/12) | v0.6.1: tracks for each modality; one bad probe file no longer stops the others |
| 2026-11-26 | [retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11) | v0.6.0: import-only headers dropped, store checks, package docs |
| 2026-11-26 | [nym#7457](https://github.com/nymtech/nym/pull/7457) | Docs MCP: NymVPN in the index; the route reads only the store; one MCP-SERVER.md |
| 2026-11-25 | [retrieval-indexer#10](https://github.com/nymtech/retrieval-indexer/pull/10) | mcp-checks: nym-vpn-client's probe file; README: index a new repository |
| 2026-11-25 | [nym-vpn-client#7222](https://github.com/nymtech/nym-vpn-client/pull/7222) | Retrieval store: probe file and post-write check |
| 2026-11-25 | [nym-vpn-client#7160](https://github.com/nymtech/nym-vpn-client/pull/7160) | Write the code and docs shards to the retrieval store |
| 2026-11-25 | [retrieval-indexer#9](https://github.com/nymtech/retrieval-indexer/pull/9) | mcp-checks: a Zulip DM on each passing run, and Zulip's error when a DM fails |
| 2026-11-25 | [retrieval-indexer#6](https://github.com/nymtech/retrieval-indexer/pull/6) | mcp-checks: Zulip on a self-hosted server |
| 2026-11-25 | [nym#7456](https://github.com/nymtech/nym/pull/7456) | MCP checks: probe files run by retrieval-indexer's retrieval-mcp-check |
| 2026-11-25 | [retrieval-indexer#5](https://github.com/nymtech/retrieval-indexer/pull/5) | MCP endpoint checks: probe-file runner, ci and mcp-checks workflows |
| 2026-11-25 | [nym#7455](https://github.com/nymtech/nym/pull/7455) | Docs MCP store: storeConnection from retrieval-indexer v0.4.0, codex as an archive, and evergreen docs |
| 2026-11-25 | [retrieval-indexer#4](https://github.com/nymtech/retrieval-indexer/pull/4) | store test: no port in the example URL |
| 2026-11-25 | [retrieval-indexer#3](https://github.com/nymtech/retrieval-indexer/pull/3) | README: the steps to set up a store |
| 2026-11-25 | [retrieval-indexer#2](https://github.com/nymtech/retrieval-indexer/pull/2) | Add storeConnection for TLS with a private CA |
| 2026-11-25 | [nym#7405](https://github.com/nymtech/nym/pull/7405) | Shared retrieval indexer: package, tree-sitter chunker, store read and write paths, OpenSpec change |
| 2026-11-25 | [nym#7447](https://github.com/nymtech/nym/pull/7447) | docs: replace captured --help output with checked command lists |
| 2026-11-24 | [nym#7452](https://github.com/nymtech/nym/pull/7452) | chore: TS SDK 0.3.4 / mix-fetch 3.0.4 |
| 2026-11-24 | [retrieval-indexer#1](https://github.com/nymtech/retrieval-indexer/pull/1) | Move the store schema to node-pg-migrate migrations |
| 2026-11-24 | [nym#7448](https://github.com/nymtech/nym/pull/7448) | Use nym-bridges 0.4.0 from crates.io |
| 2026-11-23 | [nym#7445](https://github.com/nymtech/nym/pull/7445) | chore: TS SDK 0.3.3 / mix-fetch 3.0.3 |
| 2026-11-23 | [nym#7443](https://github.com/nymtech/nym/pull/7443) | ci(crates): shared pin bump, wasm-utils default features, unused workspace deps |
| 2026-11-23 | [nym#7444](https://github.com/nymtech/nym/pull/7444) | Make root links absolute in the Markdown copies and the search index |
| 2026-11-22 | [nym#7429](https://github.com/nymtech/nym/pull/7429) | Add a page on how the docs are checked, move the MCP page to Use with AI, and explain the docs system |
| 2026-11-20 | [nym#7434](https://github.com/nymtech/nym/pull/7434) | typedoc fresh content |
| 2026-11-20 | [nym#7436](https://github.com/nymtech/nym/pull/7436) | fix(release): unblock the 3.0.0 crate release and TS SDK reruns |
| 2026-11-18 | [nym#7393](https://github.com/nymtech/nym/pull/7393) | docs: copy edits to developer and network pages, fix stream-rate and … |
| 2026-11-17 | [nym#7424](https://github.com/nymtech/nym/pull/7424) | TS SDK 0.3.2 / 3.0.2 release |
| 2026-11-09 | [nym#7352](https://github.com/nymtech/nym/pull/7352) | codex snippets |
| 2026-10-22 | [nym#7354](https://github.com/nymtech/nym/pull/7354) | semver checks canary |
| 2026-10-20 | [nym#7312](https://github.com/nymtech/nym/pull/7312) | Run ci-docs-autodoc only on workflow_dispatch |
| 2026-10-14 | [nym#7198](https://github.com/nymtech/nym/pull/7198) | Docs/nextra4 phase1 |
| 2026-10-13 | [nym#7222](https://github.com/nymtech/nym/pull/7222) | docs(developers): add anon-rpc worker one-pager |
| 2026-10-08 | [nym#7218](https://github.com/nymtech/nym/pull/7218) | ts sdk always latest |
| 2026-10-07 | [nym#7216](https://github.com/nymtech/nym/pull/7216) | ts sdk doh release |
| 2026-10-07 | [nym#7151](https://github.com/nymtech/nym/pull/7151) | mixfetch connect retry doh |
| 2026-10-05 | [nym#7122](https://github.com/nymtech/nym/pull/7122) | docs(rust-sdk): document cargo feature flags |
| 2026-09-29 | [nym#7192](https://github.com/nymtech/nym/pull/7192) | threat model transport corrections |
| 2026-09-08 | [nym#7123](https://github.com/nymtech/nym/pull/7123) | nym sdk feature gating |
| 2026-09-08 | [nym#7141](https://github.com/nymtech/nym/pull/7141) | openspec archive stream liveness |
| 2026-09-08 | [nym#7120](https://github.com/nymtech/nym/pull/7120) | stream keepalive |
| 2026-09-08 | [nym#7098](https://github.com/nymtech/nym/pull/7098) | lwd stream patch |
| 2026-09-03 | [nym#7131](https://github.com/nymtech/nym/pull/7131) | docs: add 'what a Nym client is' page and fold in concepts/ |
| 2026-08-25 | [nym#7089](https://github.com/nymtech/nym/pull/7089) | docs integration pages |
| 2026-08-25 | [nym#7094](https://github.com/nymtech/nym/pull/7094) | swizzle crates io release |
| 2026-08-25 | [nym#7093](https://github.com/nymtech/nym/pull/7093) | chore: reorder workspace dependencies for publication & add nym-swizz… |
| 2026-08-20 | [nym#7081](https://github.com/nymtech/nym/pull/7081) | docs sdk version sync |
| 2026-08-20 | [nym#7079](https://github.com/nymtech/nym/pull/7079) | ts sdk 0.2.1 |
| 2026-08-19 | [nym#7077](https://github.com/nymtech/nym/pull/7077) | fix wasm instant and smoke gate |
| 2026-08-19 | [nym#7075](https://github.com/nymtech/nym/pull/7075) | ts sdk release and publishing docs |
| 2026-08-19 | [nym#7027](https://github.com/nymtech/nym/pull/7027) | docs ai assistant mcp + threat model overhaul |
| 2026-07-29 | [nym#7000](https://github.com/nymtech/nym/pull/7000) | nym smoldvpn docs |
| 2026-07-28 | [nym#6997](https://github.com/nymtech/nym/pull/6997) | chore(openspec): archive nym-prefix-smol-crates change |
| 2026-07-28 | [nym#6996](https://github.com/nymtech/nym/pull/6996) | smol family crate cleanup |
| 2026-07-27 | [nym#6928](https://github.com/nymtech/nym/pull/6928) | Docs: socks5 autodiscovery, exit security, rust socks5 page |
| 2026-07-24 | [nym#6962](https://github.com/nymtech/nym/pull/6962) | Fix/ipr selection and mtu |
| 2026-07-22 | [nym-bridges#40](https://github.com/nymtech/nym-bridges/pull/40) | Restrict publishing to the nym-bridges library |
| 2026-07-22 | [nym-bridges#38](https://github.com/nymtech/nym-bridges/pull/38) | Prep for crates.io publication |
| 2026-07-02 | [nym#6920](https://github.com/nymtech/nym/pull/6920) | socks5 autodiscovery |
| 2026-06-30 | [nym#6922](https://github.com/nymtech/nym/pull/6922) | bump docs sdk version |
| 2026-06-29 | [nym#6888](https://github.com/nymtech/nym/pull/6888) | plumbing for configurable EG |
| 2026-06-15 | [nym#6872](https://github.com/nymtech/nym/pull/6872) | wasm demos docs components |
| 2026-06-09 | [nym#6840](https://github.com/nymtech/nym/pull/6840) | TS SDK docs |
| 2026-06-05 | [nym#6858](https://github.com/nymtech/nym/pull/6858) | Update scripts + CI for dryrun + version checking |
| 2026-06-05 | [nym#6839](https://github.com/nymtech/nym/pull/6839) | New TS SDK packages |
| 2026-06-03 | [nym#6846](https://github.com/nymtech/nym/pull/6846) | Smolmix RTT storm fix |
| 2026-05-28 | [nym#6784](https://github.com/nymtech/nym/pull/6784) | smolmix wasm |
| 2026-05-28 | [nym#6835](https://github.com/nymtech/nym/pull/6835) | test CI |
| 2026-05-22 | [nym#6801](https://github.com/nymtech/nym/pull/6801) | Remove dom-utils |
| 2026-05-22 | [nym#6800](https://github.com/nymtech/nym/pull/6800) | Remove Node tester |
| 2026-05-22 | [nym#6798](https://github.com/nymtech/nym/pull/6798) | Remove nym-browser-extension |
| 2026-05-22 | [nym#6796](https://github.com/nymtech/nym/pull/6796) | wasm cleanse full nym wasm |
| 2026-05-19 | [nym#6776](https://github.com/nymtech/nym/pull/6776) | mobile integrations docs tweak |
| 2026-05-13 | [nym#6716](https://github.com/nymtech/nym/pull/6716) | smolmix docs |
| 2026-05-13 | [nym#6769](https://github.com/nymtech/nym/pull/6769) | docs voicing consistency |
| 2026-05-01 | [nym#6722](https://github.com/nymtech/nym/pull/6722) | Move pricing into table format |
| 2026-04-30 | [nym#6721](https://github.com/nymtech/nym/pull/6721) | tweak subheading |
| 2026-04-30 | [nym#6719](https://github.com/nymtech/nym/pull/6719) | BYON section in NymVPNCLI docs |
| 2026-04-22 | [nym#6699](https://github.com/nymtech/nym/pull/6699) | Remove unused header in changelog |
| 2026-04-14 | [nym#6321](https://github.com/nymtech/nym/pull/6321) | mixtcp |
| 2026-04-10 | [nym#6660](https://github.com/nymtech/nym/pull/6660) | docs redirect tweaks |
| 2026-04-10 | [nym#6566](https://github.com/nymtech/nym/pull/6566) | sdk docrs |
| 2026-04-10 | [nym#6659](https://github.com/nymtech/nym/pull/6659) | Update revs for all tutorials to current release & tweak tutorial |
| 2026-04-09 | [nym#6658](https://github.com/nymtech/nym/pull/6658) | Minor grammar tweaks |
| 2026-04-09 | [nym#6494](https://github.com/nymtech/nym/pull/6494) | docs-diataxis-ify |
| 2026-03-27 | [nym#6320](https://github.com/nymtech/nym/pull/6320) | sdk stream wrapper |
| 2026-03-24 | [nym#6605](https://github.com/nymtech/nym/pull/6605) | Make mobile friendly |
| 2026-03-24 | [nym#6603](https://github.com/nymtech/nym/pull/6603) | hotfix |
| 2026-03-24 | [nym#6593](https://github.com/nymtech/nym/pull/6593) | docs theme rework |
| 2026-03-19 | [nym#6573](https://github.com/nymtech/nym/pull/6573) | lp stream framing |
| 2026-03-18 | [nym#6523](https://github.com/nymtech/nym/pull/6523) | mixfetch docs tweak |
| 2026-03-18 | [nym#6560](https://github.com/nymtech/nym/pull/6560) | Only publish mixfetch in script |
| 2026-03-13 | [nym#6318](https://github.com/nymtech/nym/pull/6318) | asyncread asyncwrite nym client |
| 2026-03-12 | [nym#6559](https://github.com/nymtech/nym/pull/6559) | update nymvpn cli docs |
| 2026-03-12 | [nym#6553](https://github.com/nymtech/nym/pull/6553) | Version bump |
| 2026-03-11 | [nym#6539](https://github.com/nymtech/nym/pull/6539) | mixfetch concurrentcy tweak |
| 2026-03-04 | [nym#6515](https://github.com/nymtech/nym/pull/6515) | sitemap generation fix |
| 2026-02-25 | [nym#6488](https://github.com/nymtech/nym/pull/6488) | ci seo tweaks |
| 2026-02-25 | [nym#6480](https://github.com/nymtech/nym/pull/6480) | docs theme tweaks |
| 2026-02-24 | [nym#6479](https://github.com/nymtech/nym/pull/6479) | Update MixFetch docs playground + components |
| 2026-02-23 | [nym#6417](https://github.com/nymtech/nym/pull/6417) | mixfetch concurrent test |
| 2026-02-11 | [nym#6447](https://github.com/nymtech/nym/pull/6447) | quick patch docs |
| 2026-02-10 | [nym#6443](https://github.com/nymtech/nym/pull/6443) | remove doubled and bring up to date |
| 2026-02-10 | [nym#6438](https://github.com/nymtech/nym/pull/6438) | Add Lychee linkchecker for inter-doc links |
| 2026-02-03 | [nym#6343](https://github.com/nymtech/nym/pull/6343) | crates publishing tweaks |
| 2026-01-19 | [nym#6270](https://github.com/nymtech/nym/pull/6270) | crates io prep v2 |
| 2026-01-09 | [ci-playground#11](https://github.com/nymtech/ci-playground/pull/11) | crates io prep build.yml |

</details>
<!-- agent:end -->

*Note on the Git commit heatmap: we use squash-and-merge for PRs, so most of the commits in the heatmap below are merged PRs into the Nym monorepo.*
