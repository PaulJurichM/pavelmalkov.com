---
title: Requirements reach the code as something else
summary: How to close the path from a requirement to merged code: seven review roles and a regular check of the spec against the implementation.
---
Between a spec and a merged merge request there is no point where anyone has to compare one with the other. The loop is open, and the differences pile up in silence.

## The analyst is the last to know

The spec and the implementation always drift apart. Not because someone works badly, but because they are different texts, written by different people at different times, and nobody is obliged to compare them regularly.

The requirement lives in the specification, the task in the tracker, the implementation in the code, the consequences in the data schema. To see a contradiction you have to keep all of it open at once, and do so regularly. Nobody works like that by hand: it takes too long to do all the time, and by the time you finally do it, it is too late.

::map

The solid line is what works and has been tried on a real project. The dashed line is **closing the loop**: running the check on the tasks closed during the week and returning each difference to the author of the spec. That part is proposed for a pilot, where it can be built and measured.

@ Working, tried in practice

## A spec passes seven gates before it goes to a person

The process is split into roles, each with its own area and its own criteria. The point of the split is to catch the typical remarks of the architect and the lead analyst before approval. One pass of the model over everything at once does not do that. It gives an average text with no obvious failures and no obvious depth.

- **Navigator** collects the use case
- **Detailer** expands it into specifications for the affected parts of the solution
- **Guardian** runs the architecture review
- **Business lens** checks whether the spec solves the stated problem
- **Pragmatist** judges feasibility
- **Standard** closes the final quality gate
- **Evolution** collects feedback and corrects the rules

[What each role checks and what it sends back →](roles.html)

@ Working, measured

## The model reads the specification, the code and the data schema at the same time

This is not a chatbot that writes text. It is a set of connectors with rules: what to read, in what order, what counts as a difference, what to show to a person, and when to stop and ask.

On one service in a large customer's project:

- **5 differences** between the spec and the implementation, found before the technical pilot and closed as tasks, not as incidents
- **4 hours against about 16** for checking the specification against the code and the data schema, compared with doing it by hand
- **an E2E checklist**: the target specification laid over the actual process and split into required, postponed and different

A person started the check when they decided to, which means exactly when somebody already suspected a problem. It is useful, but only once: between the runs the loop is open again.

@ Proposed for a pilot

## A regular procedure instead of a one-time effort

A playbook that runs every week. It takes the tasks closed since the last run, finds the requirements they grew from, and compares those with what was really merged. It checks only the documents that were touched, not all of them, so the procedure stays cheap and can become daily over time.

- **The result lands where somebody owns it.** A comment on the task, or a separate task for the analyst. Not a report in a chat that people stop reading after three weeks.
- **Accepted deviations are marked as accepted.** Some differences are legitimate: agreed simplifications, things moved out of scope. Without this mechanism the procedure drowns in repeated noise within a month.
- **Every run gives a number.** How many differences, how many were confirmed, how long the review took. After three or four runs there are statistics instead of a single case.

## Sources and rules

The model connects to the working systems, not to a chat. It reads the same places the analyst does, but all at once.

| Source | What it gives |
|---|---|
| Confluence, Jira | Specifications, tasks, version history and page diffs, search with CQL and JQL |
| Git | Source code, configs, branches and merge requests, to compare the spec with what was written |
| PostgreSQL | The schema structure: tables, types, keys, constraints |
| HTTP calls to the API | A method called on a test stand: the contract in the specification against the real behaviour |
| Figma | Designs, frame structure and tokens as input for UI specifications |
| Browser agent | Systems that have no API |

Database access is limited to the structure. The method does not need the contents of the rows at any stage: the check works with the schema, not with the data. This is not caution but a property of the task, and it removes half of the questions at the start.

Nothing is written without confirmation. First a plan of what will be written and where, then a person confirms it, then one batch of changes. The model is confidently wrong about domain details, and such a mistake in a spec costs more than automatic writing saves. The analyst stays responsible for the result.

## Where it does not work

- **Without traceability.** The loop depends on the link between requirement, task and merge request. If tasks have no link to the specification and merge requests have no task numbers, there is nothing to close. The method uses this discipline, it does not create it.
- **Without documentation.** If there are no specs, or they contradict each other, there is nothing to compare. Documentation first, automation second.
- **As a junior's first tool.** To edit a draft you must be able to tell a good specification from a bad one.
- **Without a sorted-out infrastructure.** Timeouts on large pages, no partial updates, connectors that lose their registration. None of this is described anywhere. You learn it the hard way, and half of the value of passing on the practice is exactly here.

AI does not make the analyst's work faster. It changes the moment when you learn that the spec and reality have parted ways.

The cases are described in general terms. No names of systems, services, tasks or data objects are given. This is about types of findings and the method, not about a particular installation.
