I work on the formal structure under technical documentation: typed records, the relations between them, and checks against the code. The purpose is documentation that (a) adjusts itself when the system changes, so that it stays correct as complexity grows, and (b) agents can use, not only people. Before this, most of my career was the explanation of complex systems to people.

I do this work at [Nym](https://nym.com), a mixnet that hides who communicates with whom: each packet goes through several nodes, with cover traffic and timing delays. I am the network and developer half of DevRel (the other half looks after node operators). I maintain the [Nym docs](https://nym.com/docs) and the SDKs, and I do integrations for the mixnet.

## Documentation as a checked system

The target is documentation generated from several kinds of typed record: prose snippets, code items, the threat model, and records of motivations and constraints. A knowledge graph of typed relations between the records asserts that they agree with each other and with the code. An integrator, an operator and a coding agent each get a different face of the documentation, made for their task from the same records. The links in each face come from the graph, so they are deterministic and checked. Automation compares the docs with the code and repairs them when they differ.

What works today:

- Most sections of the docs have one source, and CI fails when a fact that comes from the code differs from the code ([how the docs are checked](https://nym.com/docs/about/how-these-docs-are-checked)).
- One retrieval store holds the docs and the code of the Nym monorepo and the NymVPN client. The [docs MCP server](https://nym.com/docs/use-with-ai/mcp) reads from it for coding agents.
- A scenario suite tests whether an agent that reads only the docs finds the answer and stays inside what Nym does ([nym#7027](https://github.com/nymtech/nym/pull/7027)). Probe files state what the server must return, and a workflow runs them each day ([nym#7456](https://github.com/nymtech/nym/pull/7456)).
- Retrieval changes are measured: one release cut the import-only hits in the top six results for 10 NymVPN questions from 18 of 60 to 0 ([retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11)).

What comes next (WIP 🚧):

- **Codex** holds the records and the graph: it is an archive of the records from the public Nym repositories, with typed edges between the requirements, the threat model and the code. In a draft pull request, [Tracey](https://github.com/bearcove/tracey) traces each requirement of the mixnet core to its code and its test.
- **A coherence agent** is planned. It will check whether a proposed change agrees with the records or contradicts them.
- **Other agents** can use the same records without the MCP server. We are evaluating bots for internal and external use.

## SDKs

The [Nym SDKs](https://nym.com/docs/developers) give a Rust application TCP and UDP sockets over the mixnet, and give a browser application replacements for `fetch` and `WebSocket`. I built the Stream module of the Rust SDK ([nym#6318](https://github.com/nymtech/nym/pull/6318), [nym#6320](https://github.com/nymtech/nym/pull/6320)), the native `smolmix` crate ([nym#6321](https://github.com/nymtech/nym/pull/6321)) and the browser stack ([nym#6784](https://github.com/nymtech/nym/pull/6784), [nym#6839](https://github.com/nymtech/nym/pull/6839)). A browser has no raw sockets, so that stack runs in a Web Worker as one Rust WASM module: smoltcp for TCP and UDP, rustls for TLS, and DNS-over-HTTPS.

| Language | Packages |
|---|---|
| Rust (crates.io) | [`nym-sdk`](https://crates.io/crates/nym-sdk), [`nym-smolmix`](https://crates.io/crates/nym-smolmix), [`nym-smol-core`](https://crates.io/crates/nym-smol-core), [`nym-smoldvpn`](https://crates.io/crates/nym-smoldvpn), [`nym-swizzle`](https://crates.io/crates/nym-swizzle), [`nym-swizzle-zcash`](https://crates.io/crates/nym-swizzle-zcash), [`nym-bridges`](https://crates.io/crates/nym-bridges) |
| TypeScript (npm) | [`@nymproject/sdk`](https://www.npmjs.com/package/@nymproject/sdk), [`@nymproject/mix-fetch`](https://www.npmjs.com/package/@nymproject/mix-fetch), [`@nymproject/mix-tunnel`](https://www.npmjs.com/package/@nymproject/mix-tunnel), [`@nymproject/mix-dns`](https://www.npmjs.com/package/@nymproject/mix-dns), [`@nymproject/mix-websocket`](https://www.npmjs.com/package/@nymproject/mix-websocket) |

The Now section uses the method above on a small scale: an agent writes it each week, and a script rejects any pull request link that is not one of my merged public pull requests.

## Now

<!-- agent:start -->
_An agent (claude-opus-5-5) writes this section from my pull requests and OpenSpec changes in public `nymtech` repositories. It covers the last 180 days. Last updated: 2026-11-29. Full log, with no time limit: [HISTORY.md](HISTORY.md)._

### Latest: Shared retrieval index for the docs MCP server (2026-11-29)

The docs retrieval code moved into one shared package in the public [`retrieval-indexer`](https://github.com/nymtech/retrieval-indexer) repository: a tree-sitter code chunker, the embedding step, and the read and write paths for a Postgres and pgvector store ([nym#7405](https://github.com/nymtech/nym/pull/7405), [retrieval-indexer#1](https://github.com/nymtech/retrieval-indexer/pull/1), [#2](https://github.com/nymtech/retrieval-indexer/pull/2), [#3](https://github.com/nymtech/retrieval-indexer/pull/3), [#4](https://github.com/nymtech/retrieval-indexer/pull/4)). The [docs MCP server](https://nym.com/docs/use-with-ai/mcp) now reads only from that store ([nym#7455](https://github.com/nymtech/nym/pull/7455), [nym#7457](https://github.com/nymtech/nym/pull/7457)), and the NymVPN client writes its code and docs to it on each release ([nym-vpn-client#7160](https://github.com/nymtech/nym-vpn-client/pull/7160), [nym-vpn-client#7222](https://github.com/nymtech/nym-vpn-client/pull/7222)). Probe files state what the server must return. A daily workflow runs them against nym.com and reports failures to an issue and to Zulip ([nym#7456](https://github.com/nymtech/nym/pull/7456), [retrieval-indexer#5](https://github.com/nymtech/retrieval-indexer/pull/5), [#6](https://github.com/nymtech/retrieval-indexer/pull/6), [#9](https://github.com/nymtech/retrieval-indexer/pull/9), [#10](https://github.com/nymtech/retrieval-indexer/pull/10)). In a simulated run on the live store, v0.6.0 cut the import-only hits in the top six results for 10 NymVPN questions from 18 of 60 to 0 ([retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11)).

A new page explains [how the docs are checked](https://nym.com/docs/about/how-these-docs-are-checked) ([nym#7429](https://github.com/nymtech/nym/pull/7429)), and the CLI command pages now use tables that were checked against the clap definitions ([nym#7447](https://github.com/nymtech/nym/pull/7447)). Other docs work: a regenerated TypeDoc reference ([nym#7434](https://github.com/nymtech/nym/pull/7434)), absolute root links in the Markdown copies ([nym#7444](https://github.com/nymtech/nym/pull/7444)) and corrected stream-rate and latency figures ([nym#7393](https://github.com/nymtech/nym/pull/7393)). Releases: the unblocked 3.0.0 crate release ([nym#7436](https://github.com/nymtech/nym/pull/7436), [nym#7443](https://github.com/nymtech/nym/pull/7443)), TS SDK 0.3.2 to 0.3.4 with mix-fetch 3.0.2 to 3.0.4 ([nym#7424](https://github.com/nymtech/nym/pull/7424), [nym#7445](https://github.com/nymtech/nym/pull/7445), [nym#7452](https://github.com/nymtech/nym/pull/7452)), and `nym-bridges` 0.4.0 from crates.io ([nym#7448](https://github.com/nymtech/nym/pull/7448)).

### Current work by area

#### Docs as an agent surface
- Shared retrieval index for the docs MCP server, used by the Nym monorepo and the NymVPN client ([nym#7405](https://github.com/nymtech/nym/pull/7405), [nym#7457](https://github.com/nymtech/nym/pull/7457), [nym-vpn-client#7160](https://github.com/nymtech/nym-vpn-client/pull/7160)); v0.6.0 drops import-only file headers from the code index ([retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11))
- An agent scenario suite that tests whether an agent that reads only the docs through the MCP server finds the answer and stays inside what Nym does ([nym#7027](https://github.com/nymtech/nym/pull/7027))
- Probe files that state what the MCP server must return, run each day against nym.com ([nym#7456](https://github.com/nymtech/nym/pull/7456), [retrieval-indexer#5](https://github.com/nymtech/retrieval-indexer/pull/5))
- A page on [how the docs are checked](https://nym.com/docs/about/how-these-docs-are-checked) ([nym#7429](https://github.com/nymtech/nym/pull/7429)), and CLI command tables checked against the clap definitions ([nym#7447](https://github.com/nymtech/nym/pull/7447))
- The [threat model](https://nym.com/docs/network/threat-model), split by adversary vantage point, with a decision path from use case to configuration ([nym#7027](https://github.com/nymtech/nym/pull/7027), [nym#7192](https://github.com/nymtech/nym/pull/7192))
- The docs site on Nextra 4, with a regenerated TypeDoc reference ([nym#7198](https://github.com/nymtech/nym/pull/7198), [nym#7434](https://github.com/nymtech/nym/pull/7434))

#### Rust SDK and userspace networking
- Stream module: establishment acknowledgements, peer-activity tracking and a Ping/Pong keepalive that reports `PeerUnresponsive` ([nym#7098](https://github.com/nymtech/nym/pull/7098), [nym#7120](https://github.com/nymtech/nym/pull/7120))
- Cargo [feature flags](https://nym.com/docs/developers/rust/importing) for each `nym-sdk` subsystem ([nym#7123](https://github.com/nymtech/nym/pull/7123), [nym#7122](https://github.com/nymtech/nym/pull/7122))
- SOCKS5 network requester discovery with country selection ([nym#6920](https://github.com/nymtech/nym/pull/6920)), IP packet router protocol v10 with MTU negotiation ([nym#6962](https://github.com/nymtech/nym/pull/6962)), and a preferred exit gateway in tunnel setup ([nym#6888](https://github.com/nymtech/nym/pull/6888))
- The `nym-` prefix for the smol crates, and docs for [`nym-smoldvpn`](https://nym.com/docs/developers/smoldvpn) ([nym#6996](https://github.com/nymtech/nym/pull/6996), [nym#7000](https://github.com/nymtech/nym/pull/7000))

#### TypeScript SDK and WASM
- A patched smoltcp retransmission timer, so that TLS handshakes complete over the mixnet in the browser build of `smolmix` ([nym#6846](https://github.com/nymtech/nym/pull/6846))
- The [mix-fetch](https://nym.com/docs/developers/mix-fetch), [mix-tunnel](https://nym.com/docs/developers/mix-tunnel), [mix-dns](https://nym.com/docs/developers/mix-dns) and [mix-websocket](https://nym.com/docs/developers/mix-websocket) packages ([nym#6839](https://github.com/nymtech/nym/pull/6839)), released up to TS SDK 0.3.4 and mix-fetch 3.0.4 ([nym#7452](https://github.com/nymtech/nym/pull/7452))
- DNS-over-HTTPS with resolver rotation, and retries across exit gateways ([nym#7151](https://github.com/nymtech/nym/pull/7151), [nym#7216](https://github.com/nymtech/nym/pull/7216))
- Docs for the [anon-rpc worker](https://nym.com/docs/developers/anon-rpc), which routes wallet RPC over the mixnet ([nym#7222](https://github.com/nymtech/nym/pull/7222))

#### Releases and crates.io
- The 3.0.0 crate release unblocked, with one shared version-pin script for the bump and the dry run ([nym#7436](https://github.com/nymtech/nym/pull/7436), [nym#7443](https://github.com/nymtech/nym/pull/7443))
- A semver check in the crate publish dry run, for host and wasm32 builds ([nym#7354](https://github.com/nymtech/nym/pull/7354))
- [`nym-swizzle`](https://nym.com/docs/developers/swizzle) and [`nym-swizzle-zcash`](https://nym.com/docs/developers/swizzle/zcash) published to crates.io ([nym#7094](https://github.com/nymtech/nym/pull/7094)); `nym-bridges` prepared for crates.io and used from there ([nym-bridges#38](https://github.com/nymtech/nym-bridges/pull/38), [nym#7448](https://github.com/nymtech/nym/pull/7448))
- Browser smoke tests in Chromium and Firefox for TS SDK release builds ([nym#7077](https://github.com/nymtech/nym/pull/7077))

### Upcoming

_Upcoming lists only work that has a public record: an open pull request in a public nymtech repository, or an open OpenSpec change on the default branch of one._

- Codex snippets ([`add-codex-snippets`](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-codex-snippets), 73 of 142 tasks done): each section of a docs page becomes a snippet with an id, and each record has typed edges from a closed list of relations (`cites`, `realises`, `mitigates` and others). A coverage report shows each requirement that has no edge to the threat model or to the code. Codex becomes the archive that the docs site and the retrieval indexer read the records from.
- OpenSpec specs for the Sphinx packet format, client cover traffic and the mix-node delay, with a CI gate that traces each requirement to the code (draft, [nym#7395](https://github.com/nymtech/nym/pull/7395)). The same draft adds the `add-codex-assurance` change: a witness and a canary for each statement, an obligation record with an owner when a person accepts a `contradicts` verdict of the coherence agent, and an assurance page in the shape of the one in `emberian/dregg`.
- The rest of the shared retrieval index ([`add-shared-retrieval-index`](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-shared-retrieval-index), 22 of 36 tasks done), and a unit test that fails when an indexed source root has no retrieval probe ([`add-code-index-coverage-gate`](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-code-index-coverage-gate), 5 of 8).
- `tls-ring` (the default) and `tls-aws-lc-rs` features on `nym-sdk` to select the rustls crypto provider, with their docs (drafts, [nym#7465](https://github.com/nymtech/nym/pull/7465), [nym#7466](https://github.com/nymtech/nym/pull/7466)). The semver check on the crate release has 10 of 15 tasks done ([`add-semver-release-gate`](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-semver-release-gate)).
- A speed test in the mixnet playground that shows the client send rate limit and the Poisson pacing of packets (in review, [nym#7464](https://github.com/nymtech/nym/pull/7464)).
- For the smolmix WASM tunnel: HTTP/2 for DNS-over-HTTPS, so that resolvers which dropped HTTP/1.1 work ([`add-doh-http2`](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-doh-http2)), a new entry gateway after several exits time out ([`add-entry-gateway-rotation`](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-entry-gateway-rotation)), and a headless probe that measures tunnel setup over many runs ([`add-connection-probe-harness`](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-connection-probe-harness)).

<details>
<summary>Merged pull requests in public nymtech repositories in the last 180 days, since 2026-06-02 (64)</summary>

| Merged | PR | Title |
|---|---|---|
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

</details>
<!-- agent:end -->

*Note on the Git commit heatmap: we use squash-and-merge for PRs, so most of the commits in the heatmap below are merged PRs into the Nym monorepo.*
