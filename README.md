I build constrained knowledge bases, so that agents can reason inside guardrails, and so that documentation for people can be made for each reader with no need to maintain several hand-written versions. A knowledge base here is a set of typed records, the relations between them, and checks against the code. The purpose is a base that (a) adjusts itself when the system changes, so that it stays correct as complexity grows, and (b) agents can work from, not only people. Public documentation is one output of the records. Before this, most of my career was the explanation of complex systems to people, through documentation, talks and workshops, and the construction of software abstractions that help them use those systems. I maintained each of those by hand.

I do this work at [Nym](https://nym.com), a mixnet that hides who communicates with whom: each packet goes through several nodes, with cover traffic and timing delays. I am the network and developer half of DevRel (the other half looks after node operators). I maintain the [Nym docs](https://nym.com/docs) and the SDKs, and I do integrations for the mixnet.

## A knowledge base with checks

The target is one set of typed records: prose snippets, code items, the threat model, and records of motivations and constraints (for example, a typed threat model that justifies the decentralisation of a system design). People write the prose and model records. A tool extracts the code records by symbol, and a check fails when a symbol changes or no longer exists. A knowledge graph of typed relations between the records asserts that they agree with each other and with the code. Each consumer gets a face that is generated from the same records: an integrator and an operator get documentation, and a coding agent gets retrieval and constraints. The links in each face come from the graph, so they are deterministic and checked. Automation compares the records with the code and repairs them when they differ.

What works today:

- Most sections of the docs have one source, and CI fails when a fact that comes from the code differs from the code ([how the docs are checked](https://nym.com/docs/about/how-these-docs-are-checked)).
- One retrieval store holds the docs and the code of the Nym monorepo and the NymVPN client. The [docs MCP server](https://nym.com/docs/use-with-ai/mcp) reads from it for coding agents.
- A scenario suite tests whether an agent that reads only the docs finds the answer and stays inside what Nym does ([nym#7027](https://github.com/nymtech/nym/pull/7027)). Probe files state what the server must return, and a workflow runs them each day ([nym#7456](https://github.com/nymtech/nym/pull/7456)).
- Retrieval changes are measured: one release cut the import-only hits in the top six results for 10 NymVPN questions from 18 of 60 to 0 ([retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11)).

What comes next (WIP 🚧):

- **The knowledge base** holds the records and the graph: it is an archive of the records from the public Nym repositories, with typed edges between the requirements, the threat model and the code. In a draft pull request, [Tracey](https://github.com/bearcove/tracey) traces each requirement of the mixnet core to its code and its test. <!-- still-true: change-open add-codex-snippets --> <!-- still-true: pr-open nym#7395 -->
- **A coherence agent** is planned. It will check whether a proposed change agrees with the records or contradicts them. <!-- still-true: change-absent add-coherence-agent -->
- **Other agents** can use the same records without the MCP server. We are evaluating bots for internal and external use.

## Working positions

- An agent system is limited by the domain model under it. The model comes first: the expertise, the ontology and the constraints. The behaviour of the agents follows from its structure.
- Knowledge must be recorded by kind. Intent, implementation and motivation are different records with different checks. A system prompt mixes them, and no quantity of mixed text gives an agent a coherent model.
- Coherence can be measured, not only reviewed. Each snippet has a position in an embedding space, and a set of snippets that should agree but do not sit together shows a logical problem. This is an open question: how far a similarity measure goes before the problem needs a formal specification.
- A check must be able to fail. A check that cannot fail gives no information about the records.
- A coherence check adds no knowledge. It returns the contradictions in what is already recorded.
- The speed of change in a codebase is now higher than a person can document by hand, so the knowledge base must record constraints and the design space at a finer grain.
- An agent that takes part in a discussion must say that it is an agent.

## SDKs

The [Nym SDKs](https://nym.com/docs/developers) give a Rust application TCP and UDP sockets over the mixnet, and give a browser application replacements for `fetch` and `WebSocket`. I built the Stream module of the Rust SDK ([nym#6318](https://github.com/nymtech/nym/pull/6318), [nym#6320](https://github.com/nymtech/nym/pull/6320)), the native `smolmix` crate ([nym#6321](https://github.com/nymtech/nym/pull/6321)) and the browser stack ([nym#6784](https://github.com/nymtech/nym/pull/6784), [nym#6839](https://github.com/nymtech/nym/pull/6839)). A browser has no raw sockets, so that stack runs in a Web Worker as one Rust WASM module: smoltcp for TCP and UDP, rustls for TLS, and DNS-over-HTTPS.

| Language | Packages |
|---|---|
| Rust (crates.io) | [`nym-sdk`](https://crates.io/crates/nym-sdk), [`nym-smolmix`](https://crates.io/crates/nym-smolmix), [`nym-smol-core`](https://crates.io/crates/nym-smol-core), [`nym-smoldvpn`](https://crates.io/crates/nym-smoldvpn), [`nym-swizzle`](https://crates.io/crates/nym-swizzle), [`nym-swizzle-zcash`](https://crates.io/crates/nym-swizzle-zcash), [`nym-bridges`](https://crates.io/crates/nym-bridges) |
| TypeScript (npm) | [`@nymproject/sdk`](https://www.npmjs.com/package/@nymproject/sdk), [`@nymproject/mix-fetch`](https://www.npmjs.com/package/@nymproject/mix-fetch), [`@nymproject/mix-tunnel`](https://www.npmjs.com/package/@nymproject/mix-tunnel), [`@nymproject/mix-dns`](https://www.npmjs.com/package/@nymproject/mix-dns), [`@nymproject/mix-websocket`](https://www.npmjs.com/package/@nymproject/mix-websocket) |

## Now

An agent writes this section each week, and a script checks the text before it writes the file: it rejects any pull request link that is not one of my merged public pull requests. This is the approach of "A knowledge base with checks", on a small scale.

<!-- agent:start -->
_An agent (claude-opus-5-5) writes this section from my pull requests and OpenSpec changes in public `nymtech` repositories. It covers the last 180 days. Last updated: 2026-12-07. Full log, with no time limit: [HISTORY.md](HISTORY.md)._

### Latest: mix-fetch in Node.js, with fetch() arguments (2026-12-07)

`@nymproject/mix-fetch`, `mix-dns` and `mix-websocket` run in Node.js 22 or later with the same API ([nym#7481](https://github.com/nymtech/nym/pull/7481)). A new `src/node.ts` entry point in mix-tunnel loads smolmix-wasm on the calling thread in place of a Web Worker. `fake-indexeddb` supplies IndexedDB. An `exports` map in `package.json` selects the browser or the Node build. The Node tests found two bugs that also affect the browser. `mixFetch` forwarded the caller's `Accept-Encoding`, but the wasm build has no decompressor, so ethers v6 received raw gzip. `mixFetch` now always sends `Accept-Encoding: identity`. The `close` event of `MixWebSocket` carries `code`, `reason` and `wasClean`.

`mixFetch` takes the same arguments as `fetch()` ([nym#7491](https://github.com/nymtech/nym/pull/7491)). The input can be a string, a `URL` or a `Request`. Headers can be a plain object, a `Headers` instance or pairs. Before this change, smolmix-wasm dropped a `Headers` instance with no error. An abort rejects the promise, and the request inside the tunnel runs to completion. The new `mixGetUrl` function is an ethers v6 `getUrlFunc`, and viem takes `mixFetch` as its `fetchFn`. The `ci-lint-typescript.yml` workflow runs 15 offline `node:test` checks, and the TypeDoc pages for mix-fetch were regenerated. New docs pages cover Node.js, viem, ethers, the request shape, timeouts and cancellation ([nym#7492](https://github.com/nymtech/nym/pull/7492)). mix-fetch 3.1.0 and mix-tunnel, mix-dns and mix-websocket 0.3.5 were published ([nym#7497](https://github.com/nymtech/nym/pull/7497)).

### Current work by area

#### TypeScript SDK

- mix-fetch, mix-dns and mix-websocket run in Node.js 22 or later ([nym#7481](https://github.com/nymtech/nym/pull/7481)). `mixFetch` takes `fetch()` arguments, and `mixGetUrl` serves ethers v6 ([nym#7491](https://github.com/nymtech/nym/pull/7491)). The docs cover both ([nym#7492](https://github.com/nymtech/nym/pull/7492)). mix-fetch 3.1.0 and the other packages at 0.3.5 were published ([nym#7497](https://github.com/nymtech/nym/pull/7497)).
- Published mix-fetch 3.0.4, 3.0.3 and 3.0.2 with the matching mix-tunnel, mix-dns and mix-websocket releases ([nym#7452](https://github.com/nymtech/nym/pull/7452), [nym#7445](https://github.com/nymtech/nym/pull/7445), [nym#7424](https://github.com/nymtech/nym/pull/7424)). The publish workflow runs on ubuntu-24.04, where Playwright can install its browsers.
- Regenerated the TypeDoc API reference into the Nextra 4 content folder ([nym#7434](https://github.com/nymtech/nym/pull/7434)).
- The publishing guide sets the npm tags: prereleases and lower-major backports go to `next`, and final releases at or above the current major go to `latest` ([nym#7218](https://github.com/nymtech/nym/pull/7218)).
- DNS resolution uses a list of DNS-over-HTTPS endpoints and rotates on failure, and tunnel setup retries other exit gateways ([nym#7151](https://github.com/nymtech/nym/pull/7151)). The setup UI and playground take the endpoint list and the discovery limits ([nym#7216](https://github.com/nymtech/nym/pull/7216)).
- Published the 0.2.1 patch releases and synced the versions in the docs ([nym#7079](https://github.com/nymtech/nym/pull/7079), [nym#7081](https://github.com/nymtech/nym/pull/7081)). Release builds run browser smoke tests in Chromium and Firefox, and wasm timing is fixed ([nym#7077](https://github.com/nymtech/nym/pull/7077)). The tunnel has named lifecycle states, and the docs describe npm and crates.io publishing ([nym#7075](https://github.com/nymtech/nym/pull/7075)).
- Tunnel setup accepts a preferred gateway ([nym#6888](https://github.com/nymtech/nym/pull/6888)). The docs have ENS and Railgun demos over the mixnet ([nym#6872](https://github.com/nymtech/nym/pull/6872)).

#### Docs MCP server and retrieval store

- A root `AGENTS.md` tells coding agents to check claims with the docs MCP tools ([nym#7485](https://github.com/nymtech/nym/pull/7485)).
- The nym code shard follows the newest `nym-binaries-v*` release, and the docs shard stays on develop ([nym#7476](https://github.com/nymtech/nym/pull/7476)). The NymVPN client pins retrieval-indexer v0.6.1 and checks its shards ([nym-vpn-client#7272](https://github.com/nymtech/nym-vpn-client/pull/7272)).
- Released retrieval-indexer v0.6.1 with tracks for each modality ([retrieval-indexer#12](https://github.com/nymtech/retrieval-indexer/pull/12)). Released v0.6.0, which drops import-only file headers from the code chunks ([retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11)).
- The `/api/mcp` route reads the retrieval store alone, and its function loses about 120 MB ([nym#7457](https://github.com/nymtech/nym/pull/7457)).
- The NymVPN client writes its code and docs shards at its newest release ([nym-vpn-client#7160](https://github.com/nymtech/nym-vpn-client/pull/7160)) and checks each write with a probe file ([nym-vpn-client#7222](https://github.com/nymtech/nym-vpn-client/pull/7222)). `mcp-checks` runs that probe file ([retrieval-indexer#10](https://github.com/nymtech/retrieval-indexer/pull/10)).
- `retrieval-mcp-check` runs producer probe files against a deployed endpoint each day ([retrieval-indexer#5](https://github.com/nymtech/retrieval-indexer/pull/5)). The nym MCP checks are probe files ([nym#7456](https://github.com/nymtech/nym/pull/7456)). Failures and passes send a direct message from a self-hosted server ([retrieval-indexer#9](https://github.com/nymtech/retrieval-indexer/pull/9), [retrieval-indexer#6](https://github.com/nymtech/retrieval-indexer/pull/6)).
- `storeConnection` checks TLS against a private CA ([retrieval-indexer#2](https://github.com/nymtech/retrieval-indexer/pull/2)), and the nym route uses it ([nym#7455](https://github.com/nymtech/nym/pull/7455)). The README has the store setup steps ([retrieval-indexer#3](https://github.com/nymtech/retrieval-indexer/pull/3), [retrieval-indexer#4](https://github.com/nymtech/retrieval-indexer/pull/4)). The store schema is a set of migrations ([retrieval-indexer#1](https://github.com/nymtech/retrieval-indexer/pull/1)).
- The retrieval code moved out of the docs into `@nymproject/retrieval-indexer` ([nym#7405](https://github.com/nymtech/nym/pull/7405)).
- Added the docs MCP server and rewrote the threat model ([nym#7027](https://github.com/nymtech/nym/pull/7027)).

#### Docs and records

- `push.mts` writes the snippet records and the OpenSpec specifications into an archive checkout ([nym#7478](https://github.com/nymtech/nym/pull/7478)). The first snippet records ([nym#7352](https://github.com/nymtech/nym/pull/7352)).
- The nym-client, nym-socks5-client and nym-cli pages have command tables checked against the clap definitions ([nym#7447](https://github.com/nymtech/nym/pull/7447)).
- Root links are absolute in the Markdown copies and the search index ([nym#7444](https://github.com/nymtech/nym/pull/7444)).
- A new page explains how the docs are checked, and the MCP page moved to Use with AI ([nym#7429](https://github.com/nymtech/nym/pull/7429)).
- Copy edits to the developer and network pages correct the stream-rate and latency facts ([nym#7393](https://github.com/nymtech/nym/pull/7393)).
- `ci-docs-autodoc` runs on dispatch alone ([nym#7312](https://github.com/nymtech/nym/pull/7312)). The docs site moved to Nextra 4 ([nym#7198](https://github.com/nymtech/nym/pull/7198)).
- New pages on the anon-rpc worker ([nym#7222](https://github.com/nymtech/nym/pull/7222)), the Rust SDK feature flags ([nym#7122](https://github.com/nymtech/nym/pull/7122)), what a Nym client is ([nym#7131](https://github.com/nymtech/nym/pull/7131)), integrations ([nym#7089](https://github.com/nymtech/nym/pull/7089)), `nym-smoldvpn` ([nym#7000](https://github.com/nymtech/nym/pull/7000)) and the Rust SOCKS5 module ([nym#6928](https://github.com/nymtech/nym/pull/6928)).
- The threat model separates direct connections from mixnet connections ([nym#7192](https://github.com/nymtech/nym/pull/7192)).

#### Rust SDK and crates

- `nym-sdk` has `tls-ring` and `tls-aws-lc-rs` features to select the rustls crypto provider ([nym#7465](https://github.com/nymtech/nym/pull/7465)).
- The workspace uses nym-bridges 0.4.0 from crates.io ([nym#7448](https://github.com/nymtech/nym/pull/7448)). A script writes the release version into the workspace pins ([nym#7443](https://github.com/nymtech/nym/pull/7443)). Fixes unblocked the 3.0.0 crate release ([nym#7436](https://github.com/nymtech/nym/pull/7436)). The publish dry run checks semver ([nym#7354](https://github.com/nymtech/nym/pull/7354)).
- `nym-sdk` subsystems have feature flags ([nym#7123](https://github.com/nymtech/nym/pull/7123)).
- Streams have keepalive with Ping and Pong ([nym#7120](https://github.com/nymtech/nym/pull/7120)) and establishment acknowledgements ([nym#7098](https://github.com/nymtech/nym/pull/7098)). The stream liveness OpenSpec change is archived ([nym#7141](https://github.com/nymtech/nym/pull/7141)).
- Released Swizzle 1.21.5 on crates.io with its docs ([nym#7094](https://github.com/nymtech/nym/pull/7094)) and added `nym-swizzle-zcash` to the workspace ([nym#7093](https://github.com/nymtech/nym/pull/7093)).
- The smol crates carry the `nym-` prefix ([nym#6996](https://github.com/nymtech/nym/pull/6996), [nym#6997](https://github.com/nymtech/nym/pull/6997)).
- IPR tunnels speak protocol v10 and negotiate the MTU ([nym#6962](https://github.com/nymtech/nym/pull/6962)).
- nym-bridges publishes its library crate alone ([nym-bridges#38](https://github.com/nymtech/nym-bridges/pull/38), [nym-bridges#40](https://github.com/nymtech/nym-bridges/pull/40)).
- The Rust SOCKS5 module discovers network requesters and filters them by country ([nym#6920](https://github.com/nymtech/nym/pull/6920)). CI bumps the crate versions in the docs ([nym#6922](https://github.com/nymtech/nym/pull/6922)).

### Upcoming

_Upcoming lists only work that has a public record: an open pull request in a public nymtech repository, or an open OpenSpec change on the default branch of one._

- Specifications for the core mixnet mechanisms, traced to their code and tests ([nym#7395](https://github.com/nymtech/nym/pull/7395), draft). They are stage 5 of [add-codex-snippets](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-codex-snippets), which also covers the snippet records in the archive: 73 of 147 tasks done.
- [add-shared-retrieval-index](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-shared-retrieval-index) records the shared store and the one indexer package for every producer: 22 of 36 tasks done. [add-code-index-coverage-gate](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-code-index-coverage-gate) moves the coverage probes into data keyed by path, so each indexed root gets a probe: 5 of 8 tasks done.
- [add-ipr-connect-retry](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-ipr-connect-retry) makes the mix-fetch tunnel try a ranked list of exits, with a short timeout for each: 14 of 20 tasks done. [switch-mixdns-to-doh](https://github.com/nymtech/nym/tree/develop/openspec/changes/switch-mixdns-to-doh) moves the WASM resolver from UDP port 53 to DNS-over-HTTPS: 20 of 28 tasks done. [add-doh-http2](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-doh-http2) adds HTTP/2 to the DoH client: 0 of 15 tasks done.
- A speed test section in the mixnet playground: an offline traffic-shape simulator, a throughput ramp and an RTT histogram over a MixWebSocket echo ([nym#7464](https://github.com/nymtech/nym/pull/7464), draft).
- The Rust SDK importing page documents `tls-ring` and `tls-aws-lc-rs` ([nym#7466](https://github.com/nymtech/nym/pull/7466), draft). The SOCKS5 listener binds its port before the client starts, and invalid country codes and addresses return errors ([nym#6929](https://github.com/nymtech/nym/pull/6929), draft).
- [add-semver-release-gate](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-semver-release-gate) fails the crate publish dry run when the version bump is too small for the API change: 10 of 15 tasks done. nym-bridges moves to 0.4.1-rc.1 after the v0.4.0 release ([nym-bridges#128](https://github.com/nymtech/nym-bridges/pull/128), in review).

<details>
<summary>Merged pull requests in public nymtech repositories in the last 180 days, since 2026-06-10 (70)</summary>

| Merged | PR | Title |
|---|---|---|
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
