---
title: Work
description: Constrained knowledge bases, docs with checks, and the Nym SDKs.
---

A constrained knowledge base gives agents guardrails to reason inside. It also lets me make documentation for each reader without several hand-written versions to maintain. It has two jobs: it adjusts itself when the system changes, so it stays correct as the system grows, and agents and people can both work from it.

For most of my career I explained complex systems to people: documentation, talks, workshops, and software abstractions that make those systems easier to use. I maintained each of those by hand.

At [Nym](https://nym.com) each packet goes through several mixnet nodes, with cover traffic and timing delays, so the network hides who communicates with whom. I am the network and developer half of DevRel. The other half looks after node operators.

## A knowledge base with checks

The target is one set of typed records: prose snippets, code items, and records of motivation and constraint. A typed threat model that justifies a decentralised design is one example. People write the prose and the model records. A tool extracts the code records by symbol, and a check fails when someone renames or removes a symbol. A knowledge graph holds typed relations between the records and asserts that they agree with each other and with the code.

Each reader gets a view generated from the same records. An integrator or an operator gets documentation, and a coding agent gets retrieval and constraints. The links in each view come from the graph, so they are deterministic and checked. Automation compares the records with the code, and later it will repair them when they differ.

What works today:

- Most sections of the docs have one source, and CI fails when a fact that comes from the code differs from the code ([how the docs are checked](https://nym.com/docs/about/how-these-docs-are-checked)).
- One retrieval store holds the docs and the code of the Nym monorepo and the NymVPN client. The [docs MCP server](https://nym.com/docs/use-with-ai/mcp) reads from it for coding agents.
- A scenario suite tests whether an agent that reads only the docs finds the answer and stays inside what Nym does ([nym#7027](https://github.com/nymtech/nym/pull/7027)). Probe files state what the server must return, and a workflow runs them each day ([nym#7456](https://github.com/nymtech/nym/pull/7456)).
- Retrieval changes are measured: one release cut the import-only hits in the top six results for 10 NymVPN questions from 18 of 60 to 0 ([retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11)).

My [GitHub profile](https://github.com/mfahampshire) tracks the work in progress, and a weekly run keeps it current.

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
