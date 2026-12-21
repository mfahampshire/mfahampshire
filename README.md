<!-- Generated from site/src/copy/readme.md by scripts/update_profile.py --render. Edit the files in site/src/copy/, not this part of README.md. -->

Website, writing and the full log: [mfahampshire.pages.dev](https://mfahampshire.pages.dev)

I have two streams of work. One is [SDKs](https://nym.com/docs/developers) for networking abstractions, and other technical work under them. The other is [constrained knowledge bases](https://mfahampshire.pages.dev/work/): typed records, the relations between them, and checks against the code. Agents work from the records, and documentation for people is one output of them.

The knowledge bases are now my main focus. They hold what I used to maintain by hand, and from them I give workshops and talks in public and make DevEx tools that help developers integrate with open-source SDKs.

I do this work at [Nym](https://nym.com). Its Mixnet hides who communicates with whom. I maintain the [docs](https://nym.com/docs) and do integrations for third-party applications that want to gain from Mixnet's privacy properties.

## Now

<!-- agent:start -->
_An agent writes this section from my pull requests in public repositories and from OpenSpec changes in `nymtech/nym`. It covers the last 365 days. Last updated: 2026-12-21. Full log, with no time limit: [HISTORY.md](HISTORY.md)._

### Latest: Specifications pushed to codex on merge (2026-12-21)

retrieval-indexer v0.8.0 adds `retrieval-openspec publish` ([retrieval-indexer#17](https://github.com/nymtech/retrieval-indexer/pull/17)). The command pushes a producer's commit to a `push/<repo>/<commit>` branch on codex and waits for the `archive` and `owned-paths` checks. It then fast-forwards codex `main` with no force. It stops with no push when the repository owns no public path, the manifest is malformed, or the commit on codex is not an ancestor of the new one. If `main` has moved, it cherry-picks onto the new `main` and checks again, up to 3 tries. v0.9.0 adds the codex taxonomy check and the `docs/specs` push ([retrieval-indexer#18](https://github.com/nymtech/retrieval-indexer/pull/18)). In v0.9.1, `publish` waits for the codex jobs through the Actions API, because a fine-grained token cannot read check runs ([retrieval-indexer#19](https://github.com/nymtech/retrieval-indexer/pull/19)). `CODEX_PUSH_TOKEN` needs Contents read and write and Actions read, on codex only.

Each merge to `develop` in nym now pushes snippets, OpenSpec specifications, requirement records and the `docs/specs/` tree to codex in one commit ([nym#7532](https://github.com/nymtech/nym/pull/7532)). The tree has 30 leaf sections, and 29 of them are stubs. The `overview` spec moved to `docs/specs/intent/overview/node-status.md`, and `NYM-REQ-00467` is retired. nym-vpn-client has the OpenSpec tooling: id, name and index checks, the `ci-openspec.yml` workflow, numbering rules, and `openspec/ids.lock.json` for 499 requirements ([nym-vpn-client#7496](https://github.com/nymtech/nym-vpn-client/pull/7496)). The same pull request adds the `core-secure-dns` and `core-nym-favorites` specifications. The `cd-codex-push.yml` workflow pushes them to codex when a merge to `develop` changes the specifications ([nym-vpn-client#7552](https://github.com/nymtech/nym-vpn-client/pull/7552)).

### Upcoming

_Upcoming lists only work that has a public record: an open pull request in a public repository, or an open OpenSpec change on the default branch of a public nymtech repository._

- The other 41 NymVPN specifications are in review in five topic pull requests: tunnel and networking ([nym-vpn-client#7555](https://github.com/nymtech/nym-vpn-client/pull/7555)), account, credential and API ([nym-vpn-client#7556](https://github.com/nymtech/nym-vpn-client/pull/7556)), daemon and CLI ([nym-vpn-client#7557](https://github.com/nymtech/nym-vpn-client/pull/7557)), desktop app ([nym-vpn-client#7558](https://github.com/nymtech/nym-vpn-client/pull/7558)) and mobile app ([nym-vpn-client#7559](https://github.com/nymtech/nym-vpn-client/pull/7559)). Each pull request has a generated commit and a commit that rewrites the requirements the current code contradicts.
- A `workflow_run` trigger on `release-all-platforms` will start `cd-retrieval-store` when a release is published ([nym-vpn-client#7563](https://github.com/nymtech/nym-vpn-client/pull/7563)). This keeps the retrieval store on the newest release. The pull request is in review.
- The docs will get a NymVPN section, a System Map page and a new top bar with Specs and Threat Model entries ([nym#7527](https://github.com/nymtech/nym/pull/7527)). The pull request is a draft. The Specs dropdown and the snippets for the new content are still to do.
- The [add-codex-snippets](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-codex-snippets) change has 79 of 154 tasks done. Its next stage adds specs for the Sphinx packet format, cover traffic and mix node delay. A draft with mixnet core specs is open ([nym#7395](https://github.com/nymtech/nym/pull/7395)).
- Three OpenSpec changes target the WASM tunnel behind mix-fetch. [switch-mixdns-to-doh](https://github.com/nymtech/nym/tree/develop/openspec/changes/switch-mixdns-to-doh) replaces UDP DNS with DNS over HTTPS, 20 of 28 tasks done. [add-ipr-connect-retry](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-ipr-connect-retry) moves to another exit when a handshake fails, 14 of 20 tasks done. [add-doh-http2](https://github.com/nymtech/nym/tree/develop/openspec/changes/add-doh-http2) adds HTTP/2 to the DoH client, 0 of 15 tasks done.
- The mixnet playground will get a speed test with a traffic-shape simulator, a throughput ramp and an RTT histogram ([nym#7464](https://github.com/nymtech/nym/pull/7464)). The pull request is a draft.

<details>
<summary>Merged pull requests in public repositories in the last 365 days, since 2025-12-21 (130)</summary>

| Merged | PR | Title |
|---|---|---|
| 2026-12-21 | [nymtech/nym-vpn-client#7496](https://github.com/nymtech/nym-vpn-client/pull/7496) | OpenSpec: the tooling and the first two NymVPN specifications |
| 2026-12-21 | [nymtech/nym-vpn-client#7552](https://github.com/nymtech/nym-vpn-client/pull/7552) | codex push: OpenSpec, records and the specifications tree on merge to develop |
| 2026-12-17 | [nymtech/nym#7532](https://github.com/nymtech/nym/pull/7532) | codex push: snippets, OpenSpec, records and the specifications tree on merge to develop |
| 2026-12-17 | [nymtech/retrieval-indexer#19](https://github.com/nymtech/retrieval-indexer/pull/19) | publish: wait for the codex jobs through the Actions API (v0.9.1) |
| 2026-12-17 | [nymtech/retrieval-indexer#18](https://github.com/nymtech/retrieval-indexer/pull/18) | codex specifications |
| 2026-12-15 | [nymtech/retrieval-indexer#17](https://github.com/nymtech/retrieval-indexer/pull/17) | retrieval-openspec publish: put a producer's push on codex main by fast-forward (v0.8.0) |
| 2026-12-14 | [nymtech/nym#7523](https://github.com/nymtech/nym/pull/7523) | OpenSpec: numbered requirement ids, one claim per requirement, and requirement records in codex |
| 2026-12-14 | [nymtech/nym#7466](https://github.com/nymtech/nym/pull/7466) | docs: nym-sdk TLS crypto provider features |
| 2026-12-14 | [nymtech/retrieval-indexer#16](https://github.com/nymtech/retrieval-indexer/pull/16) | OpenSpec requirement records: the openspec export and the retrieval-openspec CLI (v0.7.0) |
| 2026-12-14 | [nymtech/nym#7520](https://github.com/nymtech/nym/pull/7520) | chore: TS SDK 0.3.7 / mix-fetch 3.1.2 |
| 2026-12-14 | [nymtech/nym#7514](https://github.com/nymtech/nym/pull/7514) | Docs: Routing Report reference with a Node.js bypass check |
| 2026-12-09 | [nymtech/nym#7513](https://github.com/nymtech/nym/pull/7513) | chore: TS SDK 0.3.6 / mix-fetch 3.1.1 |
| 2026-12-09 | [nymtech/retrieval-indexer#15](https://github.com/nymtech/retrieval-indexer/pull/15) | mcp-checks: nym's nym-ts code shard probe file |
| 2026-12-08 | [nymtech/nym#7498](https://github.com/nymtech/nym/pull/7498) | Docs: name the runtime of each TypeScript package, and add Node.js examples |
| 2026-12-08 | [nymtech/nym#7499](https://github.com/nymtech/nym/pull/7499) | Index the TypeScript packages from develop in a separate code shard |
| 2026-12-07 | [nymtech/nym#7497](https://github.com/nymtech/nym/pull/7497) | chore: TS SDK 0.3.5 / mix-fetch 3.1.0 |
| 2026-12-07 | [nymtech/nym#7492](https://github.com/nymtech/nym/pull/7492) | Document fetch() arguments, cancellation, viem and ethers for mix-fetch |
| 2026-12-07 | [nymtech/nym#7491](https://github.com/nymtech/nym/pull/7491) | Accept fetch() arguments in mixFetch and add mixGetUrl for ethers |
| 2026-12-07 | [nymtech/nym#7481](https://github.com/nymtech/nym/pull/7481) | Run mix-fetch, mix-dns and mix-websocket in Node.js |
| 2026-12-04 | [nymtech/nym#7485](https://github.com/nymtech/nym/pull/7485) | Add agent instruction files for the Nym docs MCP |
| 2026-12-03 | [nymtech/nym#7476](https://github.com/nymtech/nym/pull/7476) | Docs MCP: nym code indexed at releases, retrieval-indexer v0.6.1, how the MCP server finds an answer |
| 2026-12-03 | [nymtech/nym#7465](https://github.com/nymtech/nym/pull/7465) | nym-sdk: tls-ring and tls-aws-lc-rs features to select the rustls crypto provider |
| 2026-12-03 | [nymtech/nym#7478](https://github.com/nymtech/nym/pull/7478) | Codex push: records and OpenSpec specifications, no pages |
| 2026-12-02 | [nymtech/nym-vpn-client#7272](https://github.com/nymtech/nym-vpn-client/pull/7272) | Retrieval indexer: pin v0.6.1, store checks for the vpn shards |
| 2026-11-30 | [nymtech/retrieval-indexer#12](https://github.com/nymtech/retrieval-indexer/pull/12) | v0.6.1: tracks for each modality; one bad probe file no longer stops the others |
| 2026-11-26 | [nymtech/retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11) | v0.6.0: import-only headers dropped, store checks, package docs |
| 2026-11-26 | [nymtech/nym#7457](https://github.com/nymtech/nym/pull/7457) | Docs MCP: NymVPN in the index; the route reads only the store; one MCP-SERVER.md |
| 2026-11-25 | [nymtech/retrieval-indexer#10](https://github.com/nymtech/retrieval-indexer/pull/10) | mcp-checks: nym-vpn-client's probe file; README: index a new repository |
| 2026-11-25 | [nymtech/nym-vpn-client#7222](https://github.com/nymtech/nym-vpn-client/pull/7222) | Retrieval store: probe file and post-write check |
| 2026-11-25 | [nymtech/nym-vpn-client#7160](https://github.com/nymtech/nym-vpn-client/pull/7160) | Write the code and docs shards to the retrieval store |
| 2026-11-25 | [nymtech/retrieval-indexer#9](https://github.com/nymtech/retrieval-indexer/pull/9) | mcp-checks: a Zulip DM on each passing run, and Zulip's error when a DM fails |
| 2026-11-25 | [nymtech/retrieval-indexer#6](https://github.com/nymtech/retrieval-indexer/pull/6) | mcp-checks: Zulip on a self-hosted server |
| 2026-11-25 | [nymtech/nym#7456](https://github.com/nymtech/nym/pull/7456) | MCP checks: probe files run by retrieval-indexer's retrieval-mcp-check |
| 2026-11-25 | [nymtech/retrieval-indexer#5](https://github.com/nymtech/retrieval-indexer/pull/5) | MCP endpoint checks: probe-file runner, ci and mcp-checks workflows |
| 2026-11-25 | [nymtech/nym#7455](https://github.com/nymtech/nym/pull/7455) | Docs MCP store: storeConnection from retrieval-indexer v0.4.0, codex as an archive, and evergreen docs |
| 2026-11-25 | [nymtech/retrieval-indexer#4](https://github.com/nymtech/retrieval-indexer/pull/4) | store test: no port in the example URL |
| 2026-11-25 | [nymtech/retrieval-indexer#3](https://github.com/nymtech/retrieval-indexer/pull/3) | README: the steps to set up a store |
| 2026-11-25 | [nymtech/retrieval-indexer#2](https://github.com/nymtech/retrieval-indexer/pull/2) | Add storeConnection for TLS with a private CA |
| 2026-11-25 | [nymtech/nym#7405](https://github.com/nymtech/nym/pull/7405) | Shared retrieval indexer: package, tree-sitter chunker, store read and write paths, OpenSpec change |
| 2026-11-25 | [nymtech/nym#7447](https://github.com/nymtech/nym/pull/7447) | docs: replace captured --help output with checked command lists |
| 2026-11-24 | [nymtech/nym#7452](https://github.com/nymtech/nym/pull/7452) | chore: TS SDK 0.3.4 / mix-fetch 3.0.4 |
| 2026-11-24 | [nymtech/retrieval-indexer#1](https://github.com/nymtech/retrieval-indexer/pull/1) | Move the store schema to node-pg-migrate migrations |
| 2026-11-24 | [nymtech/nym#7448](https://github.com/nymtech/nym/pull/7448) | Use nym-bridges 0.4.0 from crates.io |
| 2026-11-23 | [nymtech/nym#7445](https://github.com/nymtech/nym/pull/7445) | chore: TS SDK 0.3.3 / mix-fetch 3.0.3 |
| 2026-11-23 | [nymtech/nym#7443](https://github.com/nymtech/nym/pull/7443) | ci(crates): shared pin bump, wasm-utils default features, unused workspace deps |
| 2026-11-23 | [nymtech/nym#7444](https://github.com/nymtech/nym/pull/7444) | Make root links absolute in the Markdown copies and the search index |
| 2026-11-22 | [nymtech/nym#7429](https://github.com/nymtech/nym/pull/7429) | Add a page on how the docs are checked, move the MCP page to Use with AI, and explain the docs system |
| 2026-11-20 | [nymtech/nym#7434](https://github.com/nymtech/nym/pull/7434) | typedoc fresh content |
| 2026-11-20 | [nymtech/nym#7436](https://github.com/nymtech/nym/pull/7436) | fix(release): unblock the 3.0.0 crate release and TS SDK reruns |
| 2026-11-18 | [nymtech/nym#7393](https://github.com/nymtech/nym/pull/7393) | docs: copy edits to developer and network pages, fix stream-rate and … |
| 2026-11-17 | [nymtech/nym#7424](https://github.com/nymtech/nym/pull/7424) | TS SDK 0.3.2 / 3.0.2 release |
| 2026-11-09 | [nymtech/nym#7352](https://github.com/nymtech/nym/pull/7352) | codex snippets |
| 2026-10-22 | [nymtech/nym#7354](https://github.com/nymtech/nym/pull/7354) | semver checks canary |
| 2026-10-20 | [nymtech/nym#7312](https://github.com/nymtech/nym/pull/7312) | Run ci-docs-autodoc only on workflow_dispatch |
| 2026-10-14 | [nymtech/nym#7198](https://github.com/nymtech/nym/pull/7198) | Docs/nextra4 phase1 |
| 2026-10-13 | [nymtech/nym#7222](https://github.com/nymtech/nym/pull/7222) | docs(developers): add anon-rpc worker one-pager |
| 2026-10-08 | [nymtech/nym#7218](https://github.com/nymtech/nym/pull/7218) | ts sdk always latest |
| 2026-10-07 | [nymtech/nym#7216](https://github.com/nymtech/nym/pull/7216) | ts sdk doh release |
| 2026-10-07 | [nymtech/nym#7151](https://github.com/nymtech/nym/pull/7151) | mixfetch connect retry doh |
| 2026-10-05 | [nymtech/nym#7122](https://github.com/nymtech/nym/pull/7122) | docs(rust-sdk): document cargo feature flags |
| 2026-09-29 | [nymtech/nym#7192](https://github.com/nymtech/nym/pull/7192) | threat model transport corrections |
| 2026-09-08 | [nymtech/nym#7123](https://github.com/nymtech/nym/pull/7123) | nym sdk feature gating |
| 2026-09-08 | [nymtech/nym#7141](https://github.com/nymtech/nym/pull/7141) | openspec archive stream liveness |
| 2026-09-08 | [nymtech/nym#7120](https://github.com/nymtech/nym/pull/7120) | stream keepalive |
| 2026-09-08 | [nymtech/nym#7098](https://github.com/nymtech/nym/pull/7098) | lwd stream patch |
| 2026-09-03 | [nymtech/nym#7131](https://github.com/nymtech/nym/pull/7131) | docs: add 'what a Nym client is' page and fold in concepts/ |
| 2026-08-25 | [nymtech/nym#7089](https://github.com/nymtech/nym/pull/7089) | docs integration pages |
| 2026-08-25 | [nymtech/nym#7094](https://github.com/nymtech/nym/pull/7094) | swizzle crates io release |
| 2026-08-25 | [nymtech/nym#7093](https://github.com/nymtech/nym/pull/7093) | chore: reorder workspace dependencies for publication & add nym-swizz… |
| 2026-08-20 | [nymtech/nym#7081](https://github.com/nymtech/nym/pull/7081) | docs sdk version sync |
| 2026-08-20 | [nymtech/nym#7079](https://github.com/nymtech/nym/pull/7079) | ts sdk 0.2.1 |
| 2026-08-19 | [nymtech/nym#7077](https://github.com/nymtech/nym/pull/7077) | fix wasm instant and smoke gate |
| 2026-08-19 | [nymtech/nym#7075](https://github.com/nymtech/nym/pull/7075) | ts sdk release and publishing docs |
| 2026-08-19 | [nymtech/nym#7027](https://github.com/nymtech/nym/pull/7027) | docs ai assistant mcp + threat model overhaul |
| 2026-07-29 | [nymtech/nym#7000](https://github.com/nymtech/nym/pull/7000) | nym smoldvpn docs |
| 2026-07-28 | [nymtech/nym#6997](https://github.com/nymtech/nym/pull/6997) | chore(openspec): archive nym-prefix-smol-crates change |
| 2026-07-28 | [nymtech/nym#6996](https://github.com/nymtech/nym/pull/6996) | smol family crate cleanup |
| 2026-07-27 | [nymtech/nym#6928](https://github.com/nymtech/nym/pull/6928) | Docs: socks5 autodiscovery, exit security, rust socks5 page |
| 2026-07-24 | [nymtech/nym#6962](https://github.com/nymtech/nym/pull/6962) | Fix/ipr selection and mtu |
| 2026-07-22 | [nymtech/nym-bridges#40](https://github.com/nymtech/nym-bridges/pull/40) | Restrict publishing to the nym-bridges library |
| 2026-07-22 | [nymtech/nym-bridges#38](https://github.com/nymtech/nym-bridges/pull/38) | Prep for crates.io publication |
| 2026-07-02 | [nymtech/nym#6920](https://github.com/nymtech/nym/pull/6920) | socks5 autodiscovery |
| 2026-06-30 | [nymtech/nym#6922](https://github.com/nymtech/nym/pull/6922) | bump docs sdk version |
| 2026-06-29 | [nymtech/nym#6888](https://github.com/nymtech/nym/pull/6888) | plumbing for configurable EG |
| 2026-06-15 | [nymtech/nym#6872](https://github.com/nymtech/nym/pull/6872) | wasm demos docs components |
| 2026-06-09 | [nymtech/nym#6840](https://github.com/nymtech/nym/pull/6840) | TS SDK docs |
| 2026-06-05 | [nymtech/nym#6858](https://github.com/nymtech/nym/pull/6858) | Update scripts + CI for dryrun + version checking |
| 2026-06-05 | [nymtech/nym#6839](https://github.com/nymtech/nym/pull/6839) | New TS SDK packages |
| 2026-06-03 | [nymtech/nym#6846](https://github.com/nymtech/nym/pull/6846) | Smolmix RTT storm fix |
| 2026-05-28 | [nymtech/nym#6784](https://github.com/nymtech/nym/pull/6784) | smolmix wasm |
| 2026-05-28 | [nymtech/nym#6835](https://github.com/nymtech/nym/pull/6835) | test CI |
| 2026-05-22 | [nymtech/nym#6801](https://github.com/nymtech/nym/pull/6801) | Remove dom-utils |
| 2026-05-22 | [nymtech/nym#6800](https://github.com/nymtech/nym/pull/6800) | Remove Node tester |
| 2026-05-22 | [nymtech/nym#6798](https://github.com/nymtech/nym/pull/6798) | Remove nym-browser-extension |
| 2026-05-22 | [nymtech/nym#6796](https://github.com/nymtech/nym/pull/6796) | wasm cleanse full nym wasm |
| 2026-05-19 | [nymtech/nym#6776](https://github.com/nymtech/nym/pull/6776) | mobile integrations docs tweak |
| 2026-05-13 | [nymtech/nym#6716](https://github.com/nymtech/nym/pull/6716) | smolmix docs |
| 2026-05-13 | [nymtech/nym#6769](https://github.com/nymtech/nym/pull/6769) | docs voicing consistency |
| 2026-05-01 | [nymtech/nym#6722](https://github.com/nymtech/nym/pull/6722) | Move pricing into table format |
| 2026-04-30 | [nymtech/nym#6721](https://github.com/nymtech/nym/pull/6721) | tweak subheading |
| 2026-04-30 | [nymtech/nym#6719](https://github.com/nymtech/nym/pull/6719) | BYON section in NymVPNCLI docs |
| 2026-04-22 | [nymtech/nym#6699](https://github.com/nymtech/nym/pull/6699) | Remove unused header in changelog |
| 2026-04-14 | [nymtech/nym#6321](https://github.com/nymtech/nym/pull/6321) | mixtcp |
| 2026-04-10 | [nymtech/nym#6660](https://github.com/nymtech/nym/pull/6660) | docs redirect tweaks |
| 2026-04-10 | [nymtech/nym#6566](https://github.com/nymtech/nym/pull/6566) | sdk docrs |
| 2026-04-10 | [nymtech/nym#6659](https://github.com/nymtech/nym/pull/6659) | Update revs for all tutorials to current release & tweak tutorial |
| 2026-04-09 | [nymtech/nym#6658](https://github.com/nymtech/nym/pull/6658) | Minor grammar tweaks |
| 2026-04-09 | [nymtech/nym#6494](https://github.com/nymtech/nym/pull/6494) | docs-diataxis-ify |
| 2026-03-27 | [nymtech/nym#6320](https://github.com/nymtech/nym/pull/6320) | sdk stream wrapper |
| 2026-03-24 | [nymtech/nym#6605](https://github.com/nymtech/nym/pull/6605) | Make mobile friendly |
| 2026-03-24 | [nymtech/nym#6603](https://github.com/nymtech/nym/pull/6603) | hotfix |
| 2026-03-24 | [nymtech/nym#6593](https://github.com/nymtech/nym/pull/6593) | docs theme rework |
| 2026-03-19 | [nymtech/nym#6573](https://github.com/nymtech/nym/pull/6573) | lp stream framing |
| 2026-03-18 | [nymtech/nym#6523](https://github.com/nymtech/nym/pull/6523) | mixfetch docs tweak |
| 2026-03-18 | [nymtech/nym#6560](https://github.com/nymtech/nym/pull/6560) | Only publish mixfetch in script |
| 2026-03-13 | [nymtech/nym#6318](https://github.com/nymtech/nym/pull/6318) | asyncread asyncwrite nym client |
| 2026-03-12 | [nymtech/nym#6559](https://github.com/nymtech/nym/pull/6559) | update nymvpn cli docs |
| 2026-03-12 | [nymtech/nym#6553](https://github.com/nymtech/nym/pull/6553) | Version bump |
| 2026-03-11 | [nymtech/nym#6539](https://github.com/nymtech/nym/pull/6539) | mixfetch concurrentcy tweak |
| 2026-03-04 | [nymtech/nym#6515](https://github.com/nymtech/nym/pull/6515) | sitemap generation fix |
| 2026-02-25 | [nymtech/nym#6488](https://github.com/nymtech/nym/pull/6488) | ci seo tweaks |
| 2026-02-25 | [nymtech/nym#6480](https://github.com/nymtech/nym/pull/6480) | docs theme tweaks |
| 2026-02-24 | [nymtech/nym#6479](https://github.com/nymtech/nym/pull/6479) | Update MixFetch docs playground + components |
| 2026-02-23 | [nymtech/nym#6417](https://github.com/nymtech/nym/pull/6417) | mixfetch concurrent test |
| 2026-02-11 | [nymtech/nym#6447](https://github.com/nymtech/nym/pull/6447) | quick patch docs |
| 2026-02-10 | [nymtech/nym#6443](https://github.com/nymtech/nym/pull/6443) | remove doubled and bring up to date |
| 2026-02-10 | [nymtech/nym#6438](https://github.com/nymtech/nym/pull/6438) | Add Lychee linkchecker for inter-doc links |
| 2026-02-03 | [nymtech/nym#6343](https://github.com/nymtech/nym/pull/6343) | crates publishing tweaks |
| 2026-01-19 | [nymtech/nym#6270](https://github.com/nymtech/nym/pull/6270) | crates io prep v2 |
| 2026-01-09 | [nymtech/ci-playground#11](https://github.com/nymtech/ci-playground/pull/11) | crates io prep build.yml |

</details>
<!-- agent:end -->

*Note on the Git commit heatmap: we use squash-and-merge for PRs, so most of the commits in the heatmap below are merged PRs into the Nym monorepo.*
