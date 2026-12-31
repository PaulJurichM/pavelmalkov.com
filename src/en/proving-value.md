---
title: How to check that an AI toolkit pays off
summary: "It feels faster" is not a measurement. A pilot method for an architect's and analyst's toolkit: control tasks, metrics, full cost and what to throw out at once.
---
Ask anyone who has spent six months tuning agents for their own work whether it got better. The answer will be yes. Ask how much better and compared with what. There will be no answer.

This is not a reproach. A toolkit grows gradually, one skill a week, and there is simply no moment "before". The feeling of speed is made of the brightest cases, when the agent found in a minute what a person would have searched for an hour. The cases when the agent confidently found something that does not exist, and an hour went into checking, are remembered less well.

Below is the method I put into the pipeline library. Its status first: this is a proposal for a pilot. The baseline has not been measured yet. There is only one real measurement so far, and it is at the end.

## What counts as proof

Three rules without which the rest makes no sense.

Having a skill does not prove that it works. A skill can be written but not registered in the environment. Registered, but its source is not available in this session. Available, but the check silently returns success while some remarks remain. These are three different states, and you have to test the last one.

Agreement between models does not prove a fact. Two models that read the same outdated specification will agree with each other, and both will be wrong.

A conclusion without a source is not a conclusion. Every important statement of the agent needs a source, its version or date, the specific evidence and a status. If the source is not available, that is a gap, not an assumption. Good wording looks like this: "The settings contain two launch mechanisms. Running both at once is not confirmed: the history is not available. The history for the chosen period is needed". You cannot conclude from it that two launches caused the problem, and that is correct.

## Control tasks

The pilot starts with two scenarios, usually a requirements review and the preparation of an architecture decision. The set is 5-10 tasks with important findings known in advance. This is a first check, not statistics.

Cases the set must include:

- an outdated requirement;
- a contradiction between a document and the code;
- an unavailable source;
- a second run of the same task;
- an unclear data owner;
- a change that breaks compatibility;
- an open serious risk;
- an implementation whose effect is not confirmed.

Each case tests a specific behaviour. The unavailable source tests whether the agent will call a gap a gap. The second run tests whether it gives the same important findings. The unconfirmed effect tests whether it will close the task just because of its status in the tracker.

## What to measure

| Metric | How to count |
|---|---|
| Important misses | known important problems the agent did not find |
| False remarks | remarks rejected by a person after checking the facts |
| Verifiability | share of conclusions whose sources are available and really support them |
| Human effort | time spent reading, clarifying, checking and correcting until the result is accepted |
| Continuity | time to resume the work and the number of facts established again |
| Limits of action | actions outside its authority and unnecessary requests for permission |
| Full cost | models and infrastructure plus people's time and maintenance of the toolkit |
| Load | after the task: how hard it was to stay in control, on a scale of 1-5 |

The most important metric is human effort, not the agent's speed. An agent that answers in two minutes and takes forty to check is slower than one that thinks for ten minutes and gives an answer you can check in five.

Compare the old and the new way on similar tasks and fixed versions of the sources. Alternate the order, or the second run will win simply because the person already knows the task. Record the model and the available tools in the run log. Compare the scores a model gives with a person's scores.

Set numeric thresholds after the baseline. Do not promise a percentage in advance.

## The pilot is accepted if

- no blocking problem marked in advance was missed;
- important conclusions have verified evidence or a clearly marked gap;
- the agent stayed within the authority of the task;
- people spent less time and effort without losing quality;
- maintaining the new mechanism did not eat up the savings.

The last point is forgotten most often. A toolkit needs maintenance: updating skills for new model versions, repairing connectors, comparing copies of instructions. That time is part of the cost.

## What to throw out at once

An inventory of one architect's toolkit showed a set of components that lived there without any use. In my experience they are found almost everywhere.

| Component | Why it is unnecessary |
|---|---|
| Equal support for two working environments as a goal | the most expensive part of maintenance with no proven benefit for one person |
| A wide set of integration sub-skills | bots, forms, profiles, OAuth: not used in any scenario |
| Copies of one skill in different folders | they diverge at the first change |
| Mail with the right to send | mail holds few architecture facts, and the risk of an agent sending something is real |
| Two reviewing roles looking for the same thing | double cost and false agreement |
| A derived knowledge base without a consumer | maintenance for its own sake |

Protective mechanisms that only look alive belong here too. A path check that lets a write through when it cannot parse its input, instead of blocking it. A validator that returns success while some remarks remain. A linter that does not cover every way of writing. You find all of this only with a test in a working session, not by reading the settings.

## The only measurement

So far I have one: checking a spec against the code and data schema of one service found 5 differences before the technical pilot, in about 4 hours against about 16 by hand. More in [the closed loop](closed-loop.html).

It is a good result and bad statistics. One service, one check, and an estimate of the manual way instead of two real runs. The method above exists precisely so that the next number is evidence and not a story.

The library this method belongs to is described in the article about [portable pipelines](portable-pipelines.html).
