---
title: Two sets of agents on one project
summary: The analysts and the architect each built an AI toolkit on their own. Where the two collided and how to separate them without a war over registries.
---
Two AI toolkits live on one project at the same time. The analysts built theirs: agents take a spec from concept to grooming. The architect built his: decisions, checks against the code, watching over operations, technical debt. Each is sensible. Together they begin to conflict quietly, and nobody notices, because the conflict is not between people but between instructions.

I noticed it when I moved both sets into a common library and put them side by side. There were ten conflicts. None of them was obvious from inside one set.

## The border runs along the source of truth

First you need to see who is responsible for what. Not by role and not by stage, but by what the result is compared with.

| | Analyst package | Architect package |
|---|---|---|
| Question | what the system must do and how | how the system is built and whether reality matches the description |
| Result | a set of specs: use cases, UI, contracts, data model | an architecture decision, findings of the check, technical debt |
| Mode | step by step, the analyst approves every step | autonomous within the task, forks go to a person |
| Compares | documents with each other and with the registries | documents with the code, database schema, API and operations |

The analysts answer for documents that agree with each other. The architect answers for documents that agree with the system. Almost all the conflicts turned out to be violations of this border.

## Three conflicts worth knowing

### Registries with two owners

Both sets rely on the component registry, the API standard and the registries of error codes and resources. The analyst set had a rule: the agent adds a new error code to the registry itself after the analyst confirms it. In the architect set the same registries belonged to the architect.

The analyst's confirmation solves nothing here. The analyst confirms that the spec needs the code. The analyst does not check whether the range is taken or whether the new resource duplicates one in a neighbouring service. Two agents, each with the honest consent of its own person, will bring the registry within a month to a state nobody trusts.

The rule: every registry has one owner, written down in the project profile. Everyone else proposes a change instead of writing. The analysts' agent finds a new error code, the analyst confirms that it is needed, the owner of the registry adds it. One step slower, but the registry remains a registry.

### The reviewer who made decisions

The analyst set has an agent called Guardian, the reviewing architect. Its job is to check the architecture of a spec. But its description had another output: solution options at "gold, silver and bronze" levels and a log of architecture decisions.

So architecture decisions were recorded in two places: in the Guardian's log inside the spec and in the architect's own records. After six months such logs diverge, and nobody knows which one is in force.

The rule: the Guardian does not record decisions. It finds an architecture question, words the options and passes the question to the architect. The decision is one record in the architecture repository, and the spec refers to its number. The Guardian checks that the reference exists and the decision has been made.

Inside one set the old version made sense: there was simply no other place for decisions. The conflict appears only when a second package turns up next to it.

### Self-learning without a check

The analyst set has an agent called Evolution. It collects the analysts' feedback and edits the prompts of the skills itself. The architect's description has a requirement: a changed skill is checked on control tasks before and after.

An automatic prompt edit after one remark can fix one case and quietly break several others. You can learn this only by running the skill on tasks where the answer is known in advance.

The rule: self-learning proposes an edit but does not apply it. The edit goes through control examples and needs the package owner's confirmation. The feedback log stays. It is the best source of ideas for improving skills, just not a source of automatic changes.

## How the packages exchange results

A handover between the packages is a file or a tracker record in a fixed format. An agreement in a chat does not count.

```text
Analyst package                             Architect package

use case approved ------------------------>  check against code and schema
spec is reworked           <-- finding ----+

Guardian: architecture question ---------->  decision is prepared
spec refers to it          <-- decision ---+

proposed registry change ----------------->  owner applies it
new registry version       <---------------+
```

There are three formats: an architecture question, a proposed registry change and a finding of the check. A finding looks like this:

```text
Finding 12. Request status in the contract does not match the schema
Severity: MAJOR
Claim: contract, "Response" section, version 3 - field status, 4 values
Fact: migration in the service repository - 5 values, including CANCELLED
Fact status: confirmed
Action: correct the spec
```

One important detail: the architect package does not edit specs. The finding goes back to the analyst, and the analyst package makes the correction with all its own checkpoints. Otherwise the fix goes around the very process the checkpoints exist for.

## The other seven

The other conflicts are smaller but of the same kind:

- two severity scales for remarks, now merged into one: BLOCKER, MAJOR, MINOR;
- two checks: comparing artifacts with each other stays with the analysts, comparing with code and schema stays with the architect, and the second does not repeat the first;
- two reviewing roles ask almost the same thing: "is this enough to implement?";
- colour marking of changes in the spec against the rule "history lives in the repository, not in the text": allowed until approval, removed after it;
- overlapping numbers: agents 10-70, FR requirements, goals, mechanisms;
- the statement "the agent cannot see the wiki and the tracker", true in one environment and false in another;
- registries stored in two places.

## What the agreement does not solve

It does not say who owns the registries on a project without an architect. My suggestion is the lead analyst, but this has not been tested.

It does not say where the exchange should live, in the tracker or in files. That depends on whether the agents are integrated with the tracker.

And it has not been tested on a live exchange. The agreement comes from comparing two sets, not from a month of them working together. How well it survives reality will be seen on the first project where both packages run from day one.

How the library that holds both packages is built is described in the article about [portable pipelines](portable-pipelines.html).
