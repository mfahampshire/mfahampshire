I build two things at [Nym](https://nym.com), a mixnet that hides who communicates with whom: constrained knowledge bases, and SDKs that are networking abstractions over the mixnet. I am the network and developer half of DevRel there. I maintain the [Nym docs](https://nym.com/docs) and the SDKs, and I do integrations.

**Knowledge bases.** I build constrained knowledge bases, so that agents can reason inside guardrails, and so that documentation for people can be made for each reader with no need to maintain several hand-written versions. A knowledge base here is a set of typed records, the relations between them, and checks against the code.

**SDKs.** The mixnet carries IP packets to an exit gateway, so [`smolmix`](https://nym.com/docs/developers/smolmix) runs a userspace TCP/IP stack ([smoltcp](https://docs.rs/smoltcp)) on top of it and gives a Rust application `TcpStream` and `UdpSocket` types that work with tokio. The same crate compiles to WebAssembly for the browser, where a page has no raw sockets. The [browser stack](https://nym.com/docs/developers/mix-architecture) therefore brings its own network stack: one WASM module in a Web Worker holds the mixnet client, smoltcp for TCP and UDP, and rustls for TLS, and its one connection to the outside is a WebSocket to an entry gateway. The npm packages on top give a web application replacements for `fetch` and `WebSocket` that go through the mixnet.

| Language | Packages |
|---|---|
| Rust (crates.io) | [`nym-sdk`](https://crates.io/crates/nym-sdk), [`nym-smolmix`](https://crates.io/crates/nym-smolmix), [`nym-smol-core`](https://crates.io/crates/nym-smol-core), [`nym-smoldvpn`](https://crates.io/crates/nym-smoldvpn), [`nym-swizzle`](https://crates.io/crates/nym-swizzle), [`nym-swizzle-zcash`](https://crates.io/crates/nym-swizzle-zcash), [`nym-bridges`](https://crates.io/crates/nym-bridges) |
| TypeScript (npm) | [`@nymproject/sdk`](https://www.npmjs.com/package/@nymproject/sdk), [`@nymproject/mix-fetch`](https://www.npmjs.com/package/@nymproject/mix-fetch), [`@nymproject/mix-tunnel`](https://www.npmjs.com/package/@nymproject/mix-tunnel), [`@nymproject/mix-dns`](https://www.npmjs.com/package/@nymproject/mix-dns), [`@nymproject/mix-websocket`](https://www.npmjs.com/package/@nymproject/mix-websocket) |

## Now

An agent writes this section each day, and a script checks the text before it writes the file: it rejects any pull request link that is not one of my merged public pull requests.

<!-- agent:start -->
_An agent (claude-opus-5-5) writes this section from my pull requests and OpenSpec changes in public `nymtech` repositories. It covers the last 180 days. Last updated: 2026-12-08. Full log, with no time limit: [HISTORY.md](HISTORY.md)._

### Latest: Package runtimes documented, TypeScript code indexed from develop (2026-12-08)

The docs name the runtime of each TypeScript package ([nym#7498](https://github.com/nymtech/nym/pull/7498)). mix-tunnel, mix-fetch, mix-dns and mix-websocket run in a browser, a WebView or Node.js 22 or later. `@nymproject/sdk` runs in a browser or a WebView. nym-sdk, nym-smolmix and nym-smoldvpn are native. The landing page, the developers overview, the mix-* pages and `public/llms.txt` state these runtimes. The mix-* architecture pages place the Web Worker in the browser build and the Node.js build on the calling thread. Browser-only statements on the caveat, security and integration pages say "in a browser". mix-dns is described as DNS-over-HTTPS. Node.js examples sit next to the browser examples.

`search_code` serves the TypeScript packages from the head of `develop` ([nym#7499](https://github.com/nymtech/nym/pull/7499)). The nym code shard follows `nym-binaries-v*` releases, so it held TypeScript code older than the npm packages. A new shard, `nym-ts/code`, indexes `sdk/typescript/packages`, `sdk/typescript/examples` and `wasm/smolmix`. These roots moved from `ROOTS` to `TS_ROOTS` in `documentation/indexed-sources.mjs`, and their chunk ids start with `nym-ts/`. The `cd-retrieval-store.yml` workflow has a `code-ts` job that runs on each push to `develop` and on dispatch, with its own concurrency group and cache prefix. The dispatch input `both` is now `all`. The probe file `mcp-probes/retrieval-ts.json` tracks `develop`, and its Node.js examples probe is a hard check.

### Current work by area

#### TypeScript SDK: mix-tunnel, mix-fetch, mix-dns, mix-websocket

- mix-fetch 3.1.0 and mix-tunnel, mix-dns and mix-websocket 0.3.5 were published ([nym#7497](https://github.com/nymtech/nym/pull/7497)).
- `mixFetch` takes the same arguments as `fetch()`, and the new `mixGetUrl` function serves ethers v6 ([nym#7491](https://github.com/nymtech/nym/pull/7491)).
- mix-fetch, mix-dns and mix-websocket run in Node.js 22 or later through a new `src/node.ts` entry point in mix-tunnel ([nym#7481](https://github.com/nymtech/nym/pull/7481)). `mixFetch` sends `Accept-Encoding: identity`, and the `close` event of `MixWebSocket` carries `code`, `reason` and `wasClean`.
- Earlier releases were published: mix-fetch 3.0.4 ([nym#7452](https://github.com/nymtech/nym/pull/7452)), 3.0.3 ([nym#7445](https://github.com/nymtech/nym/pull/7445)) and 3.0.2 ([nym#7424](https://github.com/nymtech/nym/pull/7424)), with the other packages at 0.3.4, 0.3.3 and 0.3.2. The 3.0.2 release also pins `publish-sdk-npm` to `ubuntu-24.04`.
- The docs show the newest package versions, and the publishing guide sets when a release goes to `next` or `latest` ([nym#7218](https://github.com/nymtech/nym/pull/7218)).
- The DNS-over-HTTPS release was published ([nym#7216](https://github.com/nymtech/nym/pull/7216)). The setup UI and the playground take a list of resolver endpoints, a timeout for each exit candidate and a maximum number of candidates.
- DNS resolution uses configurable DNS-over-HTTPS endpoints and rotates between them on failure ([nym#7151](https://github.com/nymtech/nym/pull/7151)). Tunnel setup can retry more than one exit gateway.
- Version 0.2.1 of the packages was published ([nym#7079](https://github.com/nymtech/nym/pull/7079)). The docs versions were synced, and trusted SDK packages skip the release-age delay ([nym#7081](https://github.com/nymtech/nym/pull/7081)).
- Release builds run browser smoke tests, and WebAssembly builds have a timing fix ([nym#7077](https://github.com/nymtech/nym/pull/7077)). The tunnel has named lifecycle states and structured failure reasons, and the docs have npm and crates.io publishing steps ([nym#7075](https://github.com/nymtech/nym/pull/7075)).
- Tunnel setup accepts an optional preferred gateway ([nym#6888](https://github.com/nymtech/nym/pull/6888)).

#### Docs MCP server and retrieval index

- A `nym-ts/code` shard indexes the TypeScript packages at the head of `develop` ([nym#7499](https://github.com/nymtech/nym/pull/7499)).
- A root `AGENTS.md` tells coding agents to check claims with the docs MCP tools and cite the deep link ([nym#7485](https://github.com/nymtech/nym/pull/7485)).
- The nym code shard follows the newest `nym-binaries-v*` release, and the docs shard stays on develop ([nym#7476](https://github.com/nymtech/nym/pull/7476)). retrieval-indexer v0.6.1 gives each modality its own tracked commit and keeps running when one probe file fails ([retrieval-indexer#12](https://github.com/nymtech/retrieval-indexer/pull/12)). v0.6.0 drops import-only file headers from the code chunks and adds store checks ([retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11)). The NymVPN client pins v0.6.1 and adds store checks for its shards ([nym-vpn-client#7272](https://github.com/nymtech/nym-vpn-client/pull/7272)).
- `push.mts` writes the snippet records and the OpenSpec specifications into a codex checkout, and writes no pages ([nym#7478](https://github.com/nymtech/nym/pull/7478)). It follows the earlier codex snippets work ([nym#7352](https://github.com/nymtech/nym/pull/7352)).
- `/api/mcp` reads the retrieval store, the docs build no longer bundles the index files, and the tool descriptions include NymVPN ([nym#7457](https://github.com/nymtech/nym/pull/7457)).
- The NymVPN client writes its code and docs shards to the store ([nym-vpn-client#7160](https://github.com/nymtech/nym-vpn-client/pull/7160)) and checks each write with a probe file ([nym-vpn-client#7222](https://github.com/nymtech/nym-vpn-client/pull/7222)). `mcp-checks` runs that probe file, and the README lists the steps to index a new repository ([retrieval-indexer#10](https://github.com/nymtech/retrieval-indexer/pull/10)).
- `retrieval-mcp-check` runs producer probe files against a deployed MCP endpoint, and the `ci` and `mcp-checks` workflows run it ([retrieval-indexer#5](https://github.com/nymtech/retrieval-indexer/pull/5)). The checks send a direct message on state changes and on passing runs, and mask the server host in public logs ([retrieval-indexer#9](https://github.com/nymtech/retrieval-indexer/pull/9), [retrieval-indexer#6](https://github.com/nymtech/retrieval-indexer/pull/6)). The nym MCP checks moved into probe files under `documentation/mcp-probes/` ([nym#7456](https://github.com/nymtech/nym/pull/7456)).
- The MCP route and `write-store.mts` connect with `storeConnection` from retrieval-indexer v0.4.0 ([nym#7455](https://github.com/nymtech/nym/pull/7455)). `storeConnection` checks the store certificate against a private CA ([retrieval-indexer#2](https://github.com/nymtech/retrieval-indexer/pull/2)). The README has the steps to set up a store ([retrieval-indexer#3](https://github.com/nymtech/retrieval-indexer/pull/3)), a store test uses a URL with no port ([retrieval-indexer#4](https://github.com/nymtech/retrieval-indexer/pull/4)), and the store schema moved to migrations ([retrieval-indexer#1](https://github.com/nymtech/retrieval-indexer/pull/1)).
- The docs retrieval code moved into the shared `@nymproject/retrieval-indexer` package ([nym#7405](https://github.com/nymtech/nym/pull/7405)).
- Root links in the Markdown copies and the search index are absolute ([nym#7444](https://github.com/nymtech/nym/pull/7444)).
- The docs MCP retrieval server was added ([nym#7027](https://github.com/nymtech/nym/pull/7027)).

#### Rust SDK and crate releases

- `nym-sdk` has `tls-ring` and `tls-aws-lc-rs` features that select the rustls crypto provider ([nym#7465](https://github.com/nymtech/nym/pull/7465)).
- nym uses nym-bridges 0.4.0 from crates.io ([nym#7448](https://github.com/nymtech/nym/pull/7448)).
- A new script writes the release version into the workspace dependency pins ([nym#7443](https://github.com/nymtech/nym/pull/7443)). Fixes to the release workflows unblocked the 3.0.0 crate release ([nym#7436](https://github.com/nymtech/nym/pull/7436)). The crate publish dry run runs a semver check against crates.io ([nym#7354](https://github.com/nymtech/nym/pull/7354)).
- `nym-sdk` has feature flags for its subsystems ([nym#7123](https://github.com/nymtech/nym/pull/7123)).
- SDK mixnet streams send Ping and Pong keepalives and report `PeerUnresponsive` ([nym#7120](https://github.com/nymtech/nym/pull/7120)). Streams have establishment acknowledgements and peer activity tracking ([nym#7098](https://github.com/nymtech/nym/pull/7098)). The stream liveness OpenSpec change was archived ([nym#7141](https://github.com/nymtech/nym/pull/7141)).
- `nym-swizzle-zcash` joined the workspace for publication ([nym#7093](https://github.com/nymtech/nym/pull/7093)), and the Swizzle docs cover the 1.21.5 release ([nym#7094](https://github.com/nymtech/nym/pull/7094)).
- The smol crates use the `nym-` prefix ([nym#6996](https://github.com/nymtech/nym/pull/6996)), and the OpenSpec change for the rename was archived ([nym#6997](https://github.com/nymtech/nym/pull/6997)).
- IPR tunnels support IP packet protocol version 10 and negotiate the tunnel MTU ([nym#6962](https://github.com/nymtech/nym/pull/6962)).
- nym-bridges was prepared for crates.io, with publishing limited to the library crate ([nym-bridges#38](https://github.com/nymtech/nym-bridges/pull/38), [nym-bridges#40](https://github.com/nymtech/nym-bridges/pull/40)).
- The Rust SOCKS5 module discovers network requesters and can restrict them by country ([nym#6920](https://github.com/nymtech/nym/pull/6920)).
- The docs show crate version 1.21.2, and a CI step bumps the docs versions ([nym#6922](https://github.com/nymtech/nym/pull/6922)).

#### Nym docs

- The docs name the runtime of each TypeScript package and add Node.js examples ([nym#7498](https://github.com/nymtech/nym/pull/7498)).
- New pages cover mix-fetch in Node.js, `fetch()` arguments, cancellation, viem and ethers ([nym#7492](https://github.com/nymtech/nym/pull/7492)).
- The nym-client, nym-socks5-client and nym-cli pages list commands in tables checked against the clap definitions ([nym#7447](https://github.com/nymtech/nym/pull/7447)).
- A page explains how the docs are checked, and the MCP page moved to Use with AI ([nym#7429](https://github.com/nymtech/nym/pull/7429)). The TypeDoc API reference was regenerated into the Nextra 4 content folder ([nym#7434](https://github.com/nymtech/nym/pull/7434)).
- Copy edits to the developer and network pages fix stream-rate and latency facts ([nym#7393](https://github.com/nymtech/nym/pull/7393)). `ci-docs-autodoc` runs on manual dispatch ([nym#7312](https://github.com/nymtech/nym/pull/7312)).
- The docs moved to Nextra 4 ([nym#7198](https://github.com/nymtech/nym/pull/7198)).
- New pages cover the anon-rpc worker ([nym#7222](https://github.com/nymtech/nym/pull/7222)) and the `nym-sdk` cargo features ([nym#7122](https://github.com/nymtech/nym/pull/7122)).
- The threat model separates direct connections from mixnet connections ([nym#7192](https://github.com/nymtech/nym/pull/7192)), after an earlier overhaul ([nym#7027](https://github.com/nymtech/nym/pull/7027)).
- A page explains what a Nym client is, and the exit security page is new ([nym#7131](https://github.com/nymtech/nym/pull/7131)). Integration pages cover per-endpoint planning and browser or WebView applications ([nym#7089](https://github.com/nymtech/nym/pull/7089)).
- New pages cover `nym-smoldvpn` ([nym#7000](https://github.com/nymtech/nym/pull/7000)) and the Rust SOCKS5 module ([nym#6928](https://github.com/nymtech/nym/pull/6928)).
- Demo pages run ENS and Railgun requests over the mixnet ([nym#6872](https://github.com/nymtech/nym/pull/6872)).

### Upcoming

_Upcoming lists only work that has a public record: an open pull request in a public nymtech repository, or an open OpenSpec change on the default branch of one._

- The daily `mcp-checks` run will check the `nym-ts/code` shard: its probes, its freshness against `develop` and the chunk count of each root ([retrieval-indexer#15](https://github.com/nymtech/retrieval-indexer/pull/15), in review). It is part of the [add-shared-retrieval-index](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-shared-retrieval-index) change, 22 of 36 tasks done. The [add-code-index-coverage-gate](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-code-index-coverage-gate) change will make each indexed root carry a probe, 5 of 8 tasks done.
- Specifications for the core mixnet mechanisms will give the Sphinx packet format, cover traffic and mix delays requirements to link to ([nym#7395](https://github.com/nymtech/nym/pull/7395), draft). This is a stage of [add-codex-snippets](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-codex-snippets), 73 of 147 tasks done.
- Rust crates: the importing page will document the `tls-ring` and `tls-aws-lc-rs` features ([nym#7466](https://github.com/nymtech/nym/pull/7466), draft). SOCKS5 listeners will bind their port before the client starts ([nym#6929](https://github.com/nymtech/nym/pull/6929), draft). nym-bridges will move to 0.4.1-rc.1 ([nym-bridges#128](https://github.com/nymtech/nym-bridges/pull/128), in review). The [add-semver-release-gate](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-semver-release-gate) change will fail a release whose version is too small for its API change, 10 of 15 tasks done.
- WASM tunnel connection setup: [add-ipr-connect-retry](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-ipr-connect-retry) rotates to a different exit when a handshake fails, 14 of 20 tasks done. [switch-mixdns-to-doh](https://github.com/nymtech/nym/tree/develop/openspec/changes/switch-mixdns-to-doh) moves the resolver to DNS-over-HTTPS, 20 of 28 tasks done. [add-doh-http2](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-doh-http2) adds HTTP/2 for resolvers that require it, [add-entry-gateway-rotation](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-entry-gateway-rotation) re-registers with a different entry gateway, and [add-connection-probe-harness](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-connection-probe-harness) measures establishment across many exits. These three have no tasks done.
- The mixnet playground will get a speed test with a traffic-shape simulator, a throughput ramp and an RTT histogram ([nym#7464](https://github.com/nymtech/nym/pull/7464), draft).
- The [nextra-4-docs-migration](https://github.com/nymtech/nym/tree/develop/openspec/changes/nextra-4-docs-migration) change records the docs move to Nextra 4, Turbopack and Pagefind search, 30 of 44 tasks done.

<details>
<summary>Merged pull requests in public nymtech repositories in the last 180 days, since 2026-06-11 (72)</summary>

| Merged | PR | Title |
|---|---|---|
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

</details>
<!-- agent:end -->

*Note on the Git commit heatmap: we use squash-and-merge for PRs, so most of the commits in the heatmap below are merged PRs into the Nym monorepo.*
