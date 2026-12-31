---
title: Looking for a home: an animal catalogue for volunteers in Georgia
summary: The takemehome.top pet project: a catalogue of cats and dogs looking for a home, and a workspace for volunteers. What it consists of, what it is built on and how it helps.
---
@ Launched in December 2026 · [takemehome.top](https://takemehome.top)

Georgia has many homeless cats and dogs, and many people who pick them up, treat them, have them sterilised and look for owners. Almost all of this happens in a feed: a post in a Facebook group, a repost to a Telegram chat, a photo in stories. A day later the post has moved down, and in a week nobody can find it. A person who wants a dog sees a random slice, and the volunteer gets the same questions over and over, with spam mixed into real requests.

"Looking for a home" tries to give these people one place where an animal stays visible until somebody takes it. An initiative group of volunteers asked for the site. It has no brand and no money behind it: I built it as a pet project and will hand it over to the people who run it.

## What a visitor sees

- A catalogue of cats and dogs with filters: species, city, sex, age, size, and whether it gets on with children, cats and dogs.
- A page for every animal: photos, description, sterilisation and vaccinations, city and district. Each page has its own link and preview, so it is easy to share in the same Facebook and Telegram groups.
- An adoption request form and, if the volunteer allows it, buttons for Telegram, WhatsApp and showing the phone number.
- A "Happy stories" section with animals that have found a home.
- Russian and English versions. Georgian is prepared and can be switched on with one setting.

## What a volunteer sees

The volunteer workspace opens at `/volunteer/`. You sign in with a one-time code from an email, without passwords.

- **Cards.** A volunteer adds an animal, uploads photos and writes a description. An English description can be added next to the Russian one.
- **Contacts.** Everyone chooses the mode. In hidden mode the site shows only the request form, a Telegram bot forwards it, and nobody sees the volunteer's phone number. In open mode there are messenger buttons plus the same form.
- **Requests.** All requests are collected on one tab, even if the bot is not connected.
- **Statuses.** Looking for a home, reserved, home. An animal that has found a home moves from the catalogue to "Happy stories".

A coordinator approves new volunteers and moderates cards. Moderation can be switched off, applied to everyone, or applied only to newcomers until they have a set number of approved cards.

## How it is built

| Layer | Technology | Why |
|---|---|---|
| Public site | Astro, static build | fast pages and social previews without a server |
| Volunteer workspace | Preact inside Astro | a light interactive app in the same build |
| Data | Supabase Postgres | animals, photos, profiles, requests, settings |
| Access rights | Row Level Security | a volunteer sees and edits only their own, a coordinator everything |
| Photos | Supabase Storage | photos are compressed in the browser before upload |
| Sign-in | Supabase Auth, Resend | a code sent by email |
| Server logic | Supabase Edge Functions (TypeScript) | rebuilds, requests, the Telegram bot |
| Hosting and build | GitHub Pages, GitHub Actions | free, deployed from the repository |

The main decision is that the site is static. The catalogue does not query the database on every visit: pages are built in advance and served by GitHub Pages. So it is fast, does not fall over under load and costs nothing.

The price of this decision is updating. When a volunteer saves a card, a function starts a build in GitHub Actions, and the card appears on the site a minute or two later. Once a day the site rebuilds itself, so that the animals' ages stay correct and missed changes are picked up. This nightly build also keeps the free Supabase project from going to sleep.

## What it costs

Nothing, as long as the site fits into the free plans. The tightest limit is 1 GB of Supabase storage. Photos are compressed to 150-250 KB including the preview, so it holds about a thousand cards with three or four photos each.

For a volunteer initiative this matters as much as the features: there is no monthly bill for somebody to pay and no server for somebody to look after.

## How it helps volunteers

- **An animal does not sink in the feed.** The card stays in the catalogue until somebody takes the animal, and the link can be posted again and again.
- **Contacts are protected.** Hidden mode saves volunteers from spam and night calls: requests arrive in Telegram and say which animal they are about.
- **All requests are in one place.** You can see who asked and when, instead of searching through chats.
- **Quality without bureaucracy.** Moderation works where it is needed and does not get in the way of trusted volunteers.
- **The project can be handed over.** The repository and the Supabase project go to a new owner as a whole, and the README explains how to start from zero.

## What comes next

The site is in open beta and already has its first animals. Next we bring in more volunteers and coordinators and see which of the ideas are really needed and which can be removed.
