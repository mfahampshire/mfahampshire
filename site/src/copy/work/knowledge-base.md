For most of my career I explained complex systems to people: documentation, talks, workshops, and software abstractions that make those systems easier to use. I maintained/prepared each of those by hand.

A constrained knowledge base gives agents guardrails to reason inside. It also lets me make documentation for each reader without several hand-written versions to maintain. It has two jobs: it adjusts itself when the system changes, so it stays correct as the system grows, and agents and people can both work from it.

The target is one set of typed records: prose snippets, code items, and records of motivation and constraint. A typed threat model that justifies a decentralised design is one example. People write the prose and the model records. A tool extracts the code records by symbol, and a check fails when someone renames or removes a symbol. A knowledge graph holds typed relations between the records and asserts that they agree with each other and with the code.

Each reader gets a view generated from the same records. An integrator or an operator gets documentation, and a coding agent gets retrieval and constraints. The links in each view come from the graph, so they are deterministic and checked. Automation compares the records with the code, and later it will repair them when they differ.

What works today:

- Most sections of the docs have one source, and CI fails when a fact that comes from the code differs from the code ([how the docs are checked](https://nym.com/docs/about/how-these-docs-are-checked)).
- One retrieval store holds the docs and the code of the Nym monorepo and the NymVPN client. The [docs MCP server](https://nym.com/docs/use-with-ai/mcp) reads from it for coding agents.
- A scenario suite tests whether an agent that reads only the docs finds the answer and stays inside what Nym does ([nym#7027](https://github.com/nymtech/nym/pull/7027)). Probe files state what the server must return, and a workflow runs them each day ([nym#7456](https://github.com/nymtech/nym/pull/7456)).
- Retrieval changes are measured: one release cut the import-only hits in the top six results for 10 NymVPN questions from 18 of 60 to 0 ([retrieval-indexer#11](https://github.com/nymtech/retrieval-indexer/pull/11)).

### Principles

- Start from the domain model. An agent system cannot be better than the model under it: the expertise, the ontology and the constraints. The behaviour of the agents follows from that structure.
- Record knowledge by kind. Intent, implementation and motivation are different records, and each kind has its own checks. Mixed text, such as a long system prompt, does not give an agent a coherent model.
- Measure coherence. Records that should agree should sit close together in an embedding space, so the distance between them can show a contradiction before a person reviews it.
- Write checks that can fail. A check that always passes tells you nothing about the records.
- A coherence check finds the contradictions in what is recorded. It does not add knowledge.
- Record the constraints and the design space, not only the current state. Code changes faster than a person can document it by hand.
- An agent in a discussion says that it is an agent.
