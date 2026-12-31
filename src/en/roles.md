---
title: Seven roles and what each one checks
summary: Which kind of mistake each role catches and what it sends back for rework.
---
A spec passes seven gates before a person is asked to approve it. Each role answers for its own class of mistakes and may send the work back until its criteria are met.

The split is not there to imitate a team. One pass of the model over everything gives an average text with no obvious failures and no obvious depth, because attention is spread over a dozen different quality requirements. Separate roles work differently: each comes with one question and follows it to the end.

## Navigator

**What it does.** Collects the use case: who the actor is, what they want, under what conditions they start and how it ends.

**What it checks.** That the problem is stated as a problem, not as a solution. That the borders are known: where the scenario starts, where it ends, what stays outside. That there is a main flow and the alternative flows are named.

**What it sends back.** Wording such as "add a button", with a ready solution inside and no sign of the original scenario. Scenarios without a clear end: they can be neither split into steps nor tested.

**Input:** business requirements, meeting notes, existing documentation. **Output:** a use case and a concept for the customer to approve.

## Detailer

**What it does.** Decides which parts of the solution the scenario affects and expands the use case into specifications. Component requirements always. UI requirements, integration contracts, database structure and algorithm description only where they apply.

**What it checks.** That each part was explicitly judged as applicable or not, and none was simply forgotten. That every step of the scenario appears in at least one document, and no step is described as "and then the system processes it".

**What it sends back.** To the Navigator: scenarios that fall apart in detail because one use case hides two different ones. Also specs where a part is affected but has no specification. A missing document is harder to notice than a mistake in one, so this is the most common hole.

**Input:** the use case. **Output:** a set of specifications that matches the real shape of the solution.

## Guardian

**What it does.** Reviews the architecture of the spec before the architect sees it.

**What it checks.** That it agrees with the decisions and constraints of the project. That it does not contradict existing integration contracts. That the requirement can be implemented in the current architecture, not only in a vacuum.

**What it sends back.** Specs that require changing something nobody planned to change, and do not say so directly. The hidden price of a change is what architects most often send back by hand.

## Business lens

**What it does.** Checks whether the spec solves the problem it was started for.

**What it checks.** That the link between the original problem and the described solution is visible, not implied. That the acceptance criteria test the result for the user, not the fact that code was written.

**What it sends back.** Technically perfect specifications that do not say what will change for the people who use the product. This is the most common kind of spec that passes every technical gate and falls apart at the demo.

## Pragmatist

**What it does.** Judges whether it can be done in the current conditions, not in principle.

**What it checks.** That the amount of work matches the value of the result. That dependencies on other teams are named. That the requirement can be delivered in a reasonable increment, not only as a whole.

**What it sends back.** Specs that cannot be released in parts although the value could be split. And those where a hidden dependency would surface only at planning.

## Standard

**What it does.** The final gate for the quality of the document.

**What it checks.** That acceptance criteria are worded the same way. That the required sections are complete. That terms follow the project glossary, with one word for one concept in all documents. That links are in place: requirement to task, specification to related specifications.

**What it sends back.** Everything that would fail the reviewer's formal check, so that people spend their attention on the meaning and not on the formatting.

This gate provides the traceability that the later check against the implementation depends on. Without the links the loop cannot be closed technically.

## Evolution

**What it does.** Collects feedback and corrects the rules of the other six roles.

**What it checks.** Which remarks reviewers still have to write by hand although the gates were passed. Each one is a sign that a criterion of some role is imprecise or missing.

**What changes.** The rules of the roles, not individual specs. This is the only role that works on the process and not on a document. It turns the pipeline from a fixed construction into something that improves from project to project.

## What stays with people

All seven roles produce a draft. The analyst is responsible for the content, and no gate changes that. The gates take away the mechanical part of the check, not the decision whether the spec is right.

Nothing is written to the working systems without confirmation. First a plan of what will be written and where, then a person confirms it, then one batch of changes.

[← Back to the closed loop](closed-loop.html)

The cases are described in general terms. No names of systems, services, tasks or data objects are given. This is about the method, not about a particular installation.
