---
title: Work
description: Constrained knowledge bases, docs with checks, and the Nym SDKs.
---

A constrained knowledge base gives agents guardrails to reason inside. It also lets me make documentation for each reader without several hand-written versions to maintain. It has two jobs: it adjusts itself when the system changes, so it stays correct as the system grows, and agents and people can both work from it.

For most of my career I explained complex systems to people: documentation, talks, workshops, and software abstractions that make those systems easier to use. I maintained/prepared each of those by hand.

For the past five years I have done this at [Nym](https://nym.com), a project that builds a mixnet: each packet goes through several mixnet nodes, with cover traffic and timing delays, so the network hides who communicates with whom. I lead Developer Experience (/DevRel) and Integrations.

## A knowledge base with checks

The target is one set of typed records: prose snippets, code items, and records of motivation and constraint. A typed threat model that justifies a decentralised design is one example. People write the prose and the model records. A tool extracts the code records by symbol, and a check fails when someone renames or removes a symbol. A knowledge graph holds typed relations between the records and asserts that they agree with each other and with the code.

Each reader gets a view generated from the same records. An integrator or an operator gets documentation, and a coding agent gets retrieval and constraints. The links in each view come from the graph, so they are deterministic and checked. Automation compares the records with the code, and later it will repair them when they differ.

What works today:

- Most sections of the docs have one source, and CI fails when a fact that comes from the code differs from the code ([how the docs are checked](https://nym.com/docs/about/how-these-docs-are-checked)).
- One retrieval store holds the docs and the code of the Nym monorepo and the NymVPN client. The [docs MCP server](https://nym.com/docs/use-with-ai/mcp) reads from it for coding agents.
- A scenario suite tests whether an agent that reads only the docs finds the answer and stays inside what Nym does ([nym#7027](https://github.com/nymtech/nym/pull/7027)). Probe files state what the server must return, and a workflow runs them each day ([nym#7456](https://github.com/nymtech/nym/pull/7456)).
- Retrieval changes are measured: one release cut the import-only hits in the top six results for 10 NymVPN questions from 18 of 60 to 0 ([retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11)).

My [GitHub profile](https://github.com/mfahampshire) tracks the work in progress, and a weekly run keeps it current.

## SDKs

The [Nym SDKs](https://nym.com/docs/developers) let Rust, browser and Node.js applications use the Mixnet. I build and maintain them.

### Rust

The Rust SDK lets an application use the Mixnet at several levels: messages with anonymous replies, byte streams that work like TCP sockets, a TCP proxy, and TCP and UDP sockets to hosts on the internet through a userspace network stack.

- Streams: the first stream abstraction ([nym#4743](https://github.com/nymtech/nym/pull/4743)), then `AsyncRead` and `AsyncWrite` streams on the client ([nym#6318](https://github.com/nymtech/nym/pull/6318), [nym#6320](https://github.com/nymtech/nym/pull/6320)), with framing ([nym#6573](https://github.com/nymtech/nym/pull/6573)) and keepalive ([nym#7120](https://github.com/nymtech/nym/pull/7120)).
- The TCP proxy ([nym#5354](https://github.com/nymtech/nym/pull/5354)) and the client pool ([nym#5188](https://github.com/nymtech/nym/pull/5188)).
- [`smolmix`](https://crates.io/crates/nym-smolmix) ([nym#6321](https://github.com/nymtech/nym/pull/6321)): TCP and UDP sockets to hosts on the internet, with [`smoltcp`](https://github.com/smoltcp-rs/smoltcp) as the userspace stack. Later work fixed an RTT storm ([nym#6846](https://github.com/nymtech/nym/pull/6846)) and cleaned up the smol crates ([nym#6996](https://github.com/nymtech/nym/pull/6996)).
- Bindings for C++ ([nym#4348](https://github.com/nymtech/nym/pull/4348)) and Go ([nym#4394](https://github.com/nymtech/nym/pull/4394)).
- The crates.io releases ([nym#6270](https://github.com/nymtech/nym/pull/6270), [nym#6343](https://github.com/nymtech/nym/pull/6343)), feature flags ([nym#7123](https://github.com/nymtech/nym/pull/7123)) and a choice of TLS provider ([nym#7465](https://github.com/nymtech/nym/pull/7465)).

### Browser and Node.js

A browser has no raw sockets for sending traffic outside its sandbox, so the stack runs in a Web Worker as one Rust WASM module: `smoltcp` for TCP and UDP, [`rustls`](https://github.com/rustls/rustls) for TLS, and DNS-over-HTTPS ([nym#6784](https://github.com/nymtech/nym/pull/6784)). This allows developers to interact with the Mixnet from a resource- and security-constrained WebView environment.

- TypeScript packages on top of the module, with replacements for `fetch` and `WebSocket` ([nym#6839](https://github.com/nymtech/nym/pull/6839)).
- Connection retry and DNS-over-HTTPS in `mixFetch` ([nym#7151](https://github.com/nymtech/nym/pull/7151)).
- `fetch()` arguments in `mixFetch`, and `mixGetUrl` for ethers ([nym#7491](https://github.com/nymtech/nym/pull/7491)).
- A Node.js entry point for `mix-tunnel` ([nym#7481](https://github.com/nymtech/nym/pull/7481)).

| Language | Packages |
|---|---|
| Rust (crates.io) | [`nym-sdk`](https://crates.io/crates/nym-sdk), [`nym-smolmix`](https://crates.io/crates/nym-smolmix), [`nym-smol-core`](https://crates.io/crates/nym-smol-core), [`nym-smoldvpn`](https://crates.io/crates/nym-smoldvpn), [`nym-swizzle`](https://crates.io/crates/nym-swizzle), [`nym-swizzle-zcash`](https://crates.io/crates/nym-swizzle-zcash), [`nym-bridges`](https://crates.io/crates/nym-bridges) |
| TypeScript (npm) | [`@nymproject/sdk`](https://www.npmjs.com/package/@nymproject/sdk), [`@nymproject/mix-fetch`](https://www.npmjs.com/package/@nymproject/mix-fetch), [`@nymproject/mix-tunnel`](https://www.npmjs.com/package/@nymproject/mix-tunnel), [`@nymproject/mix-dns`](https://www.npmjs.com/package/@nymproject/mix-dns), [`@nymproject/mix-websocket`](https://www.npmjs.com/package/@nymproject/mix-websocket) |

## Principles

- Start from the domain model. An agent system cannot be better than the model under it: the expertise, the ontology and the constraints. The behaviour of the agents follows from that structure.
- Record knowledge by kind. Intent, implementation and motivation are different records, and each kind has its own checks. Mixed text, such as a long system prompt, does not give an agent a coherent model.
- Measure coherence. Records that should agree should sit close together in an embedding space, so the distance between them can show a contradiction before a person reviews it.
- Write checks that can fail. A check that always passes tells you nothing about the records.
- A coherence check finds the contradictions in what is recorded. It does not add knowledge.
- Record the constraints and the design space, not only the current state. Code changes faster than a person can document it by hand.
- An agent in a discussion says that it is an agent.
