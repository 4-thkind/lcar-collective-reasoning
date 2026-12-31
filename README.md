# LCAR: Learning Complementary Abstractions for Collective Reasoning

This project asks a simple question. Can a team become smarter than its members by learning different ways to see a problem and by fixing those views when a teammate exposes a blind spot?

Two language model agents grow up in different worlds. Each one learns a small library of executable concepts from its own experience. These concepts are plain Python functions that decide whether an action will work. Neither agent sees the other's raw data. When one agent's concept is wrong, its teammate runs that concept on its own private experience and sends back the exact cases where it fails. The first agent then revises the concept. The team keeps its specialization. No raw data is pooled.

The work targets the IJCAI 2027 main track. The benchmark, the protocol and every baseline are implemented and tested. GPU results are pending, so this page describes the method and setup and makes no performance claims yet.

## The idea

Most multi agent setups either give every agent the same information or let agents argue in free text. Neither captures how real experts help each other. A route planner and a cargo planner know different things. When the route planner proposes a route that cannot carry the goods, the cargo planner does not write an essay. It points to a concrete case where the route breaks. The route planner then refines what it means by a usable route.

LCAR turns that intuition into a learning loop. A teammate's success becomes evidence about what the other agent's representation is missing. Agent A may only ever see that ferries fail at night. Agent B's world shows a refrigerated truck crossing a ferry at night without trouble. That single counterexample makes A split its concept into ferries fail at night unless the truck is refrigerated. Nothing in A's own data could have taught it this.

```mermaid
flowchart LR
    subgraph A["Agent A: routes, places, time"]
        LA[(Private log A)] --> CA["Concepts A<br/>can_drive and can_load"]
    end
    subgraph B["Agent B: cargo and capacity"]
        LB[(Private log B)] --> CB["Concepts B<br/>can_drive and can_load"]
    end
    CA -- "B runs A's code on log B" --> XB{{"Counterexample<br/>input, actual outcome, A's answer"}}
    XB -- revise --> CA
    CB -- "A runs B's code on log A" --> XA{{"Counterexample<br/>input, actual outcome, B's answer"}}
    XA -- revise --> CB
    CA --> M["Team model<br/>per action: A, B or A AND B"]
    CB --> M
    M --> P["Planner"] --> E["Execute in the true world"]
```

## How the revision loop works

Each agent first induces its concepts from its own log. The model reasons briefly and then writes two Python predicates, `can_drive(ctx)` and `can_load(ctx)`. After that the agents run a few rounds of exchange. In every round each agent hands its current code to the teammate. The teammate executes that code on its private log and returns the failing cases as structured triples: the input, what really happened and what the code predicted. The agent revises using its own mistakes plus every counterexample it has received so far, so evidence from earlier rounds is never forgotten.

At the end the team must produce one model for planning. For each action it chooses between A's function, B's function and their conjunction, whichever makes the fewest errors across both private logs. The agents only exchange error counts for this choice, never data.

```mermaid
sequenceDiagram
    participant A as Agent A
    participant B as Agent B
    A->>A: Induce concepts from log A
    B->>B: Induce concepts from log B
    loop R rounds
        A->>B: Current code
        B->>B: Run A's code on log B
        B-->>A: Failing cases
        B->>A: Current code
        A->>A: Run B's code on log A
        A-->>B: Failing cases
        A->>A: Revise with all teammate evidence so far
        B->>B: Revise with all teammate evidence so far
    end
    A-->>B: Error counts only
    Note over A,B: Choose A, B or A AND B for each action
```

## The benchmark

The testbed is a procedurally generated logistics world with trucks, roads, locations and packages. Two actions can fail because of hidden rules: driving a truck along a road and loading a package onto a truck. The physical preconditions are known to everyone. Only the hidden domain rules must be learned. A breadth first planner uses the learned predicates as its transition model. The resulting plan is executed in the true world. Plan success is the main metric, so a concept only counts if it actually leads to a valid plan.

The hidden rules come in three groups. The way they are split across the two worlds is what makes the agents complementary at the level of concepts, not just individual examples.

| Rule group | Where it can be observed | Examples |
|---|---|---|
| Family A: routes, places and time | Only in agent A's world | lorries cannot use dirt roads, toll roads need a permit, ports do not load at night |
| Family B: cargo and capacity | Only in agent B's world | weight capacity, perishables need refrigeration, hazardous and fragile goods never travel together |
| Exceptions | The owner sees only the base rule and the partner's world reveals the exception | ferries stop at night unless the truck is refrigerated, bridges have a weight limit unless the truck has a permit |

The exception rules are the heart of the benchmark. Without them, two agents could learn their own rules separately and a simple conjunction of their concepts would already be perfect. Collaboration would add nothing. With them, the owner of a rule is confidently wrong. Only the partner holds the evidence that fixes it. No communication free method can recover these cases.

```mermaid
flowchart TB
    R["Hidden ruleset<br/>plain rules per family plus exceptions"] --> WA["A's world<br/>routes, places and time vary"]
    R --> WB["B's world<br/>cargo varies"]
    R --> WT["Test worlds<br/>everything varies"]
    WA --> LA[(Log A)]
    WB --> LB[(Log B)]
    WT --> T["Planning tasks tagged A, B, AB or X"]
    WT --> H[(Held out transitions)]
```

Every generated instance is checked before use. Each hidden rule must be observable in at least one log. Neither family's plain rules may leak into the other agent's world. Each exception must have a witness in the partner's log and none in the owner's. Test tasks are kept only if they are solvable under the true rules and become invalid when the rules are ignored. Each task is tagged by which rule families it needs and whether it depends on an exception.

## What we compare against

The central question is whether a team of specialists can match or beat one model that is simply given everything. That comparison is the one a skeptical reader cares about most, so it is matched carefully. The union model receives both private logs in a single context and gets execution feedback on all of it, with the same number of model calls as the team. A second single model baseline is the one people usually suggest first, a model told to keep checking its own output. It gets the same data but no code executor.

| Condition | Agents | Data each agent sees | Feedback |
|---|---|---|---|
| Team (ours) | A and B | Own private log | Own mistakes plus teammate counterexamples |
| Team without revision | A and B | Own private log | Error counts only |
| Team without exchange | A and B | Own private log | None, concepts are joined with AND |
| Solo A, Solo B | One agent | Own private log | Own mistakes |
| Union A, Union B | One model | Both logs in one context | Mistakes on all data, equal call budget |
| Self check A, Self check B | One model | Both logs in one context | Told to recheck its code, no executor |
| Symbolic union, Symbolic without exchange | Set cover rule learner | Privileged feature vocabulary | None |
| Oracle, Null | Reference | True rules, or allow everything | None |

Results are reported as plan success overall, plan success on tasks that need an exception and on tasks that need both families, held out accuracy for each rule family and the full cost in calls, tokens and message bytes. If the union model wins, the work still makes a clear point. The team would reach union level performance while sharing only counterexamples and never moving a raw log between agents.

## Models

The two agents are deliberately different checkpoints, so the team is heterogeneous in weights as well as experience.

| Agent | Checkpoint |
|---|---|
| A | `Qwen/Qwen2.5-14B-Instruct` |
| B | `Qwen/Qwen2.5-Coder-14B-Instruct` |

Both run in BF16 on a single GPU with roughly 95 GB of memory. Generation is batched across all pending requests and cached on disk. Sampling uses temperature 0.7 and top p 0.95.

## Running it

Everything lives in one self contained [marimo](https://marimo.io) notebook, `N1_logistics_pilot.py`. The source modules are embedded inside it and checked against SHA 256 hashes before use. Open it on a GPU runtime and run all cells. The last cell offers a results ZIP. The ZIP holds the generated benchmark instances, every model reply and code version, the scores, a summary table, a progress log and the exact code that ran, so any number can be traced back to its source.

```mermaid
flowchart LR
    V["Build benchmark instances on CPU"] --> G["Load both 14B models"] --> R["Run all conditions in lock step<br/>with batched, cached generation"] --> S["Plan, execute and score"] --> Z["Results ZIP"]
```

The code inside the notebook is organised into five modules.

| Module | What it does |
|---|---|
| `world.py` | Rule library, world generator, exploration logs, planner and task tagging |
| `learner.py` | Prompts, sandboxed execution of model code, counterexamples, team merge and the symbolic baseline |
| `protocols.py` | Every experimental condition as a generator, plus the lock step batched runner |
| `analysis.py` | Scoring and summary tables |
| `gpu_batch.py` | Loading two checkpoints, batched sampling and the disk cache |

## Related work

LCAR builds on several lines of research. Library learning systems such as DreamCoder and LILO induce reusable programs. Code world models such as WorldCoder write executable models of an environment from interaction. Voyager keeps an executable skill library. There is also earlier work on agents learning relational action models together. Recent multi agent skill evolution systems such as MASkills and RELIC are close in spirit. What sets this project apart is the combination of complementary private evidence with revision driven by executable counterexamples from a teammate, rather than free text critique or pooled data.

## License

MIT
