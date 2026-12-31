---
title: Pipelines that move from project to project
summary: How I took an architect's AI toolkit and the analysts' set of agents apart into a portable core and a project profile.
---
Every project where AI does serious work grows its own toolkit over time. An instruction file for the agent, two dozen skills, checking scripts, hooks, connectors to the wiki, the tracker, Git and the database. After six months it is a working tool. After a year it has grown into the project for good: component names in the instructions, paths to other people's folders in the skills, one customer's API response format in the templates.

The project ends and the toolkit stays in somebody else's repository. The next project starts from a blank page, and you have to remember your experience instead of bringing it with you.

I tried another way: take two toolkits from one project and split them into a core that moves and a profile that stays.

## What I started with

Two sets that had grown independently.

The first was my own architect's platform: skills for architecture decision records, diagrams, reviews, technical debt, access to code, database schema, metrics and logs, plus reviewing roles and protective hooks. It came with a working description and an audit: what is set up, what really works, what is broken.

The second was the set of agents and skills that the project's analysts use. The analyst team built it, not me. Seven roles take a spec from studying the task to grooming: Navigator, Detailer, Guardian, Business lens, Pragmatist, Evolution and Standard. There are templates for a use case, UI, component, API contract, algorithm, data model and orchestrator scenario, plus a designer skill with a design system.

## What came out

| Part | What is inside |
|---|---|
| Platform frame | scenarios, goals, requirements for the agent's work, artifact rules, pilot method, order of introduction |
| Analyst package | seven roles and the detailing skills, without a single customer name |
| Project profile | a template for everything that makes one project different from another |
| Agreement between the packages | who owns what and how the packages exchange results |
| Pipeline catalogue | 12 architecture and 4 analysis pipelines with their statuses |

The main idea is the profile. A skill no longer knows that the import component has a certain name and number. It knows that a component registry exists and refers to it by the key `{{profile.components}}`. The API standard, the requirement number format, the unit of versioning, the design system, the paths to templates and reference documents are all profile keys. The profile is filled in once, when you join a project, and it lives in the project's repository, not in the library.

## Where the project details were hiding

I expected to rewrite everything. It turned out differently: of 26 files in the analyst set, only three places needed serious work.

The root instructions. They held the customer's context, the frontend stack and the rule "the agent maintains the registries of error codes and resources itself". The first two moved to the profile. The third had to be rethought, and there is [a separate article](two-toolkits.html) about it.

The API standard. The response wrapper, the error format, the authentication method, the ranges of error codes per component. You cannot leave it even "as an example", because these details identify the project. Now there is a template of a standard, where each section says what has to be defined and gives a neutral example that does not match the original.

The design system. Brand palette, link to the designs, template name. It became a template with neutral colours and a note to replace them with the project's values.

The rest (roles, steps, checklists, artifact templates, methods) was almost fully portable. The work came down to replacing examples from the customer's domain with neutral ones: requests, clients, contracts.

The practical conclusion: if you write a skill and hope to take it with you one day, keep values apart from rules from day one. The rule "the contract follows the API standard" moves. The rule "the response wrapper looks like this" never does.

## Honest statuses

Every pipeline in the catalogue has one of three statuses: draft, implemented on a project, measured.

| Status | Architecture | Analysis |
|---|---|---|
| Measured | 1 | 0 |
| Implemented, not measured | 4 | 2 |
| Partial or draft | 7 | 2 |

There is one measurement. Checking a spec against the code and data schema of one service found 5 differences before the technical pilot, in about 4 hours against about 16 by hand. This is a single comparison, not statistics. The check itself is described in [the closed loop](closed-loop.html).

"Implemented" means that the skills exist and people used them. It does not mean that they work well: having a skill does not prove that the source is available in the session or that the check passes. This caveat stands at the beginning of the library and is repeated in all its statuses.

## What the library does not have

The analyst set was handed over incomplete. It has no review and self-learning skills and no knowledge base. In the library they are marked as drafts, and the references to them are kept.

The library has not yet been run on a second project. For now it is the carefully sorted experience of one project. The first run in a new place will show which keys the profile lacks, and that is a normal price: a profile that foresees everything in advance has usually foreseen the wrong things.

This is not a product and not a framework. It is a way not to start every project with an empty `CLAUDE.md`.

## What comes next

Two things turned out to be more interesting than removing the names.

First, two sets of agents on one project were quietly claiming the same registries and the same decisions. How to separate them is in the article about [two toolkits on one project](two-toolkits.html).

Second, neither set could answer whether the work had become better. How to check that without fooling yourself is in the article on [whether a toolkit pays off](proving-value.html).
