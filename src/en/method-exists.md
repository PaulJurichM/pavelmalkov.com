---
title: The method exists, and it does not help
summary: Why "we already have a method for that" is not an answer yet, and how to check an API against a design before the task goes to development.
---
Geppetto's room had a fireplace: a fire, a pot, steam rising from the pot. Everything was in place except the warmth, because the fireplace was painted on the wall. Pinocchio found out in a simple way. He got hungry and tried to look into the pot.

It is the same with API methods. When someone asks "is the backend ready for this screen?", the usual answer is "yes, we have a method for that". And everyone puts a green tick in the table. Nobody has looked into the pot.

## What hides behind the word "exists"

Take an invented but familiar screen: a list of requests. The design shows a table with number, date, status and the name of the person responsible, and a status filter above it. The repository has a method that returns a list of requests. A tick?

Look closer:

- the method returns the identifier of the person responsible, and the screen needs the name;
- the request has no status filter;
- the list comes as a whole, without pages, and with twenty test requests nobody notices.

The method exists. You cannot build the screen on it. And the frontend developer will learn this in the middle of the sprint, when the task has already been estimated as "just connect it".

## Check the fields

That is why I compare elements of the screen, not methods. Every field, filter and button gets one question: what provides this? There are four answers.

| What you found | What it means | Decision |
|---|---|---|
| The request accepts everything needed, the response returns everything shown | the method fits | reuse |
| The request lacks a parameter, a filter or pages | the screen cannot ask | extend |
| The response lacks a field, or needs a separate call for every row | the screen cannot show | extend |
| There is no suitable method | there is nothing to call | build new |

"Reuse" is allowed only when both conditions are met: the method has been tested and the fields are sufficient. One of the two is not enough.

## How to check

1. Start from the design, not from the code. List the elements of the screen and find a candidate method for each. Then you read only what matters in the repository.
2. Call the method on a test stand and save the real request and the real response. The description says what was intended. The response says what is.
3. If there is no test data, read the handler and the response structure in the code. This is weaker than a call, but more honest than trusting the name.
4. Write down what the design does not say: which fields can be empty, whether there are pages, which permissions are needed, what an error looks like.

The saved response then goes into the specification. It is harder to argue with than an analyst's opinion.

## Why this is the analyst's job

You could say that the developer will find it anyway. True. The question is when. Before the estimate, "the response has no name of the person responsible" is a row in a table and a separate backend task. After the estimate it is a blocker, a call and a missed date.

Besides, it is sometimes cheaper to change the design than the method. But that conversation is possible only while the design is still being discussed.

You can give almost all of this to an AI agent: split the design into elements, find candidates, compare fields. But the agent fails exactly where a person does. It sees a method with a suitable name and reports that everything is covered. So the rule for it is the same. No sample response and no link to the code means no tick.

## What this check will not give you

It will not tell you whether the screen itself is a good idea. It will not catch a field that is in place and of the right type but has long meant something other than the documentation says. And it does not replace load testing: a response with twenty requests promises nothing about twenty thousand.

But it answers the question we started with. Not "is there a method?" but "does it give any warmth?".

By the way, in Alexei Tolstoy's Russian retelling there is a real door behind the painted fireplace. It happens with methods too: you go to check one and find a neighbour that fits. But first you have to poke the canvas with your nose.
