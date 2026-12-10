## Principles

- Start from the domain model. An agent system cannot be better than the model under it: the expertise, the ontology and the constraints. The behaviour of the agents follows from that structure.
- Record knowledge by kind. Intent, implementation and motivation are different records, and each kind has its own checks. Mixed text, such as a long system prompt, does not give an agent a coherent model.
- Measure coherence. Records that should agree should sit close together in an embedding space, so the distance between them can show a contradiction before a person reviews it.
- Write checks that can fail. A check that always passes tells you nothing about the records.
- A coherence check finds the contradictions in what is recorded. It does not add knowledge.
- Record the constraints and the design space, not only the current state. Code changes faster than a person can document it by hand.
- An agent in a discussion says that it is an agent.
