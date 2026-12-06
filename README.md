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
_An agent (claude-opus-5-5) writes this section from my pull requests and OpenSpec changes in public `nymtech` repositories. It covers the last 180 days. Last updated: 2026-12-06. Full log, with no time limit: [HISTORY.md](HISTORY.md)._

### Latest: Nym code shard follows the newest release (2026-12-06)

The docs MCP store now indexes the nym code at the newest published `nym-binaries-v*` release, with links at its tag, and the docs shard stays on develop ([nym#7476](https://github.com/nymtech/nym/pull/7476)). The `cd-retrieval-store.yml` workflow has a `docs` job and a `code` job, and a dispatch can select the shard. The same pull request pins retrieval-indexer v0.6.1. At `nym-binaries-v2026.23-jakarta` the code shard drops from 7853 to 7053 chunks, because file headers with only imports are no longer chunks. A new page explains [how the MCP server finds an answer](https://nym.com/docs/use-with-ai/finding-an-answer). The NymVPN client also pins v0.6.1 and adds a `store` block to its probe file, so `mcp-checks` reports stale shards and code roots with no chunks ([nym-vpn-client#7272](https://github.com/nymtech/nym-vpn-client/pull/7272)).

A root `AGENTS.md` in the nym repository tells coding agents to check claims with the docs MCP tools and cite the deep link ([nym#7485](https://github.com/nymtech/nym/pull/7485)). `CLAUDE.md` and `GEMINI.md` import it. `nym-sdk` has two new features, `tls-ring` (default) and `tls-aws-lc-rs`, that select the rustls crypto provider ([nym#7465](https://github.com/nymtech/nym/pull/7465)). A build without `credentials` can now leave ring out of its dependency graph. The `push.mts` script now writes the snippet records and the OpenSpec specifications into an archive checkout, and writes no pages ([nym#7478](https://github.com/nymtech/nym/pull/7478)). The push fails when a specification has no requirement.

### Current work by area

#### Docs MCP server and retrieval index

- Root `AGENTS.md`, `CLAUDE.md` and `GEMINI.md` files point coding agents at the docs MCP server ([nym#7485](https://github.com/nymtech/nym/pull/7485)).
- The nym code shard follows the newest `nym-binaries-v*` release, and the docs shard follows develop ([nym#7476](https://github.com/nymtech/nym/pull/7476)). The NymVPN client checks its shards for staleness ([nym-vpn-client#7272](https://github.com/nymtech/nym-vpn-client/pull/7272)).
- retrieval-indexer v0.6.0 and v0.6.1 were released. They drop import-only header chunks, add `tracks` for each modality, and load each probe file on its own ([retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11), [retrieval-indexer#12](https://github.com/nymtech/retrieval-indexer/pull/12)).
- The `/api/mcp` route reads only from the retrieval store, and the function loses about 120 MB ([nym#7455](https://github.com/nymtech/nym/pull/7455), [nym#7457](https://github.com/nymtech/nym/pull/7457)).
- The NymVPN client writes its code and docs shards on each release and checks them with a probe file ([nym-vpn-client#7160](https://github.com/nymtech/nym-vpn-client/pull/7160), [nym-vpn-client#7222](https://github.com/nymtech/nym-vpn-client/pull/7222), [retrieval-indexer#10](https://github.com/nymtech/retrieval-indexer/pull/10)).
- `retrieval-mcp-check` runs the probe files in a daily `mcp-checks` workflow that reports failures to a tracking issue and a direct message ([nym#7456](https://github.com/nymtech/nym/pull/7456), [retrieval-indexer#5](https://github.com/nymtech/retrieval-indexer/pull/5), [retrieval-indexer#6](https://github.com/nymtech/retrieval-indexer/pull/6), [retrieval-indexer#9](https://github.com/nymtech/retrieval-indexer/pull/9)).
- The retrieval code moved into the shared `@nymproject/retrieval-indexer` package, with schema migrations and `storeConnection` for TLS with a private CA ([nym#7405](https://github.com/nymtech/nym/pull/7405), [retrieval-indexer#1](https://github.com/nymtech/retrieval-indexer/pull/1), [retrieval-indexer#2](https://github.com/nymtech/retrieval-indexer/pull/2), [retrieval-indexer#3](https://github.com/nymtech/retrieval-indexer/pull/3), [retrieval-indexer#4](https://github.com/nymtech/retrieval-indexer/pull/4)).
- The first docs MCP server and a threat model overhaul were merged ([nym#7027](https://github.com/nymtech/nym/pull/7027)).

#### Docs records and pages

- `push.mts` writes the snippet records and the OpenSpec specifications into an archive checkout, with no pages ([nym#7478](https://github.com/nymtech/nym/pull/7478)).
- The nym-client, nym-socks5-client and nym-cli pages use command tables checked against the clap definitions ([nym#7447](https://github.com/nymtech/nym/pull/7447)).
- Root links in the Markdown copies and the search index are absolute ([nym#7444](https://github.com/nymtech/nym/pull/7444)).
- A new page explains [how the docs are checked](https://nym.com/docs/about/how-these-docs-are-checked), and the MCP page moved to Use with AI ([nym#7429](https://github.com/nymtech/nym/pull/7429)).
- The TypeDoc reference was regenerated ([nym#7434](https://github.com/nymtech/nym/pull/7434)), and the stream-rate and latency figures were corrected ([nym#7393](https://github.com/nymtech/nym/pull/7393)).
- Snippet records were added ([nym#7352](https://github.com/nymtech/nym/pull/7352)). The docs moved to Nextra 4 ([nym#7198](https://github.com/nymtech/nym/pull/7198)), and `ci-docs-autodoc` runs only on dispatch ([nym#7312](https://github.com/nymtech/nym/pull/7312)).
- New and revised pages: the anon-rpc worker ([nym#7222](https://github.com/nymtech/nym/pull/7222)), threat model transport ([nym#7192](https://github.com/nymtech/nym/pull/7192)), what a Nym client is ([nym#7131](https://github.com/nymtech/nym/pull/7131)), integration planning ([nym#7089](https://github.com/nymtech/nym/pull/7089)), SOCKS5 and exit security ([nym#6928](https://github.com/nymtech/nym/pull/6928)), `nym-smoldvpn` ([nym#7000](https://github.com/nymtech/nym/pull/7000)), ENS and Railgun demos ([nym#6872](https://github.com/nymtech/nym/pull/6872)), Rust SDK feature flags ([nym#7122](https://github.com/nymtech/nym/pull/7122)) and the TS SDK ([nym#6840](https://github.com/nymtech/nym/pull/6840)).

#### Rust SDK

- `tls-ring` and `tls-aws-lc-rs` features select the rustls crypto provider ([nym#7465](https://github.com/nymtech/nym/pull/7465)).
- Feature flags gate storage, SOCKS5, IPR, streams, TCP proxy and client pools ([nym#7123](https://github.com/nymtech/nym/pull/7123)).
- Streams send Ping/Pong keepalives and report `PeerUnresponsive` ([nym#7120](https://github.com/nymtech/nym/pull/7120)). Streams also get establishment acknowledgements and peer activity tracking ([nym#7098](https://github.com/nymtech/nym/pull/7098)), and the OpenSpec change was archived ([nym#7141](https://github.com/nymtech/nym/pull/7141)).
- IPR tunnels support protocol v10 and negotiate the MTU ([nym#6962](https://github.com/nymtech/nym/pull/6962)).
- The SOCKS5 module discovers requesters and can restrict them by country ([nym#6920](https://github.com/nymtech/nym/pull/6920)).
- The smol crates take the `nym-` prefix ([nym#6996](https://github.com/nymtech/nym/pull/6996), [nym#6997](https://github.com/nymtech/nym/pull/6997)).

#### TypeScript SDK

- TS SDK 0.3.2 to 0.3.4 and mix-fetch 3.0.2 to 3.0.4 were published ([nym#7424](https://github.com/nymtech/nym/pull/7424), [nym#7445](https://github.com/nymtech/nym/pull/7445), [nym#7452](https://github.com/nymtech/nym/pull/7452)).
- The publishing guide defines the `latest` and `next` npm tags ([nym#7218](https://github.com/nymtech/nym/pull/7218)).
- mix-fetch resolves names over DNS-over-HTTPS, rotates resolvers and retries exit gateways ([nym#7151](https://github.com/nymtech/nym/pull/7151)). The DoH configuration was released ([nym#7216](https://github.com/nymtech/nym/pull/7216)).
- TS SDK 0.2.1 was published ([nym#7079](https://github.com/nymtech/nym/pull/7079)), and the docs versions were synced ([nym#7081](https://github.com/nymtech/nym/pull/7081)).
- Release builds run browser smoke tests in Chromium and Firefox ([nym#7077](https://github.com/nymtech/nym/pull/7077)). Tunnels report named lifecycle states ([nym#7075](https://github.com/nymtech/nym/pull/7075)).
- Tunnel setup accepts a preferred gateway ([nym#6888](https://github.com/nymtech/nym/pull/6888)).

#### Crate releases

- The 3.0.0 crate release was unblocked and released, with follow-ups to the pin bump and workspace dependencies ([nym#7436](https://github.com/nymtech/nym/pull/7436), [nym#7443](https://github.com/nymtech/nym/pull/7443)).
- The workspace uses `nym-bridges` 0.4.0 from crates.io ([nym#7448](https://github.com/nymtech/nym/pull/7448)). The `nym-bridges` library was prepared for crates.io ([nym-bridges#38](https://github.com/nymtech/nym-bridges/pull/38), [nym-bridges#40](https://github.com/nymtech/nym-bridges/pull/40)).
- The publish dry run checks semver compatibility ([nym#7354](https://github.com/nymtech/nym/pull/7354)).
- Swizzle 1.21.5 and `nym-swizzle-zcash` were published ([nym#7093](https://github.com/nymtech/nym/pull/7093), [nym#7094](https://github.com/nymtech/nym/pull/7094)).
- CI bumps the SDK versions in the docs ([nym#6922](https://github.com/nymtech/nym/pull/6922)).

### Upcoming

_Upcoming lists only work that has a public record: an open pull request in a public nymtech repository, or an open OpenSpec change on the default branch of one._

- `@nymproject/mix-fetch`, `mix-dns` and `mix-websocket` will run in Node.js 22 and later, through a Node entry point for mix-tunnel ([nym#7481](https://github.com/nymtech/nym/pull/7481), in review).
- `mixFetch` will accept the same arguments as `fetch()`, and a new `mixGetUrl` will serve ethers v6. The docs add viem and ethers guides and a cancellation page ([nym#7491](https://github.com/nymtech/nym/pull/7491), [nym#7492](https://github.com/nymtech/nym/pull/7492), both in review).
- The Rust SDK importing page will document the `tls-ring` and `tls-aws-lc-rs` features ([nym#7466](https://github.com/nymtech/nym/pull/7466), draft).
- The mixnet playground will get a speed test with a traffic-shape simulator, a throughput ramp and an RTT histogram ([nym#7464](https://github.com/nymtech/nym/pull/7464), draft).
- Specifications will define the Sphinx packet format, client cover traffic and mix node delay ([nym#7395](https://github.com/nymtech/nym/pull/7395), draft). This is part of [add-codex-snippets](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-codex-snippets), 73 of 147 tasks done.
- The shared retrieval index will replace the bundled index for all producers ([add-shared-retrieval-index](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-shared-retrieval-index), 22 of 36 tasks done). A coverage gate will require a probe for each indexed root ([add-code-index-coverage-gate](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-code-index-coverage-gate), 5 of 8 tasks done).

<details>
<summary>Merged pull requests in public nymtech repositories in the last 180 days, since 2026-06-09 (67)</summary>

| Merged | PR | Title |
|---|---|---|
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

</details>
<!-- agent:end -->

*Note on the Git commit heatmap: we use squash-and-merge for PRs, so most of the commits in the heatmap below are merged PRs into the Nym monorepo.*
