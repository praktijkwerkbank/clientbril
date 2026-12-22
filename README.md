# Client Lens (Cliëntbril, Lente del cliente)

A Claude skill for people with their own practice (coach, therapist, physio, dietitian). It puts **eight made-up but recognisable clients** of your practice in a waiting room, built on what your real clients say, and lets them react to a price, an idea, a name, your website or a mail. Light and fast, for sparring. You keep the panel as a text file in your Claude project, so it is ready in every later conversation.

It is a fast first round, not research. Every question ends with a small test to run with real people this week.

Works in **English, Nederlands and Español**.

## Install

1. Download `clientbril.zip` from the [latest release](https://github.com/praktijkwerkbank/clientbril/releases/latest), under Assets.
2. In Claude, go to Settings, Capabilities and turn on code execution ("Code execution and file creation" or "Create and edit files"), so the skill can draw the waiting room.
3. In the sidebar, open Plugins, click Add, then Upload plugin, and choose the zip. Does your sidebar still show Customize? Then upload it under Customize, Skills.
4. In a project for your practice, type: "Build my client panel".
5. Put the text file you get (`my-client-panel.md`) in the project knowledge. After every new question, replace it with the new version.

## What you get

- Eight clients who really differ, two of them on a no-chair: they defend the strongest reason not to buy. The card describes the person, not your offer, so the panel works for every next question.
- A short first conversation of four questions. No clients yet? Then you recognise typical phrases and Claude reads your site and public reviews.
- Three modes: a question to the panel, a round table and practising a first call.
- One page per question, at most one A4: three sentences, the heaviest objections, who says what, and a test block (a bet, a question for three real clients, the smallest test and a stop rule with a date).
- No false precision: price feel in words, and a warning when the panel is suspiciously positive.
- A visual waiting room (`clientenpanel.html`) with an index of your questions, and a text file for your project knowledge.

## Privacy

Never paste names or anything else that makes a real client recognisable. The skill reminds you.

Made by Jens Kemna, Praktijkwerkbank (praktijkwerkbank.nl). Texts CC BY 4.0, code MIT (see LICENSE). Provided as is: see BOUWPAKKET.md.
