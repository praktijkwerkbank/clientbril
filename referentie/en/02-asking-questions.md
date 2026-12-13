# 02 Asking questions: three modes, one page

## The modes

**`vraag`** for anything you want to test: a price, an idea, the name of an offer, the first line of your website, an email. All eight react, each in one sentence in their own words.

**`gesprek`** when you want to hear where people disagree. Four or five clients who differ, with at least one no-chair. An opening question from the moderator (`nr` 0), then six turns at most in which they respond to each other, not a round of monologues. Everyone else gets `nvt`. Afterwards, the same page as for a question.

**`oefenen`** to rehearse a first call. The practitioner talks, you play one client, briefly and for real, with the doubts from their card. When the call ends, the client says in three sentences what it did for them, where they dropped out and what would have won them over. That becomes the `kort`.

## The page

1. **`kort`, three sentences.** What the panel says, where it splits, what you learn. No percentages as proof.
2. **`bezwaren`, three at most,** by weight: the objection that blocks the purchase hardest goes first, even if only one client raises it. Name who says it in brackets.
3. **`antwoorden`:** per client an `oordeel` and a `waarom` in one sentence. For a price, also `prijsgevoel`: `te_goedkoop` (suspiciously cheap), `goed`, `duur` (but worth considering) or `te_duur`. Never amounts.
4. **`toetsblok`,** see below.
5. **`anders`** (optional): what clients could choose instead, with at least one free route (a book, the GP, doing nothing). Only name a price if you have a source.
6. **`controle`** when five or more of the eight say yes, or nobody says no. Then look honestly: who says yes too easily, and is that yes worth anything?

In the chat, give only the three sentences and the bet, and point to the page. If the practitioner asks more ("why does Rob drop out?"), answer briefly, in that client's voice.

## The test block

The panel gives direction. The test block makes it real, this week, in a small way.

- **`weddenschap`:** "At least X of Y do Z within 7 days." With real numbers from the practice if there are any.
- **`vraag`:** one question for three real clients about something that already happened: "Tell me about the last time you...". Not "would you...", because a compliment or a "yeah, maybe" is not information.
- **`minitest`:** the smallest test that costs time or money: a payment button for an offer that doesn't exist yet, a fixed evening slot, a deposit, quoting the new price to the next three enquiries.
- **`stopregel`:** "If ... hasn't ... by [date], I stop or change ...". With a date, written down beforehand.

## Example (physio practice in Leeds, price question)

```json
{
 "werkvorm": "vraag", "datum": "2026-11-22", "prijs": 295, "valuta": "£",
 "vraag": "Back Strong: 8 weeks, 6 sessions and an exercise app, for £295. What do you do?",
 "kort": ["Three of the eight say yes, mostly the ones whose back keeps going again and who are fed up with it.",
          "It splits on the NHS: whoever is already on the waiting list for free physio sees £295 as paying for something that is coming anyway.",
          "What you learn: not the price but the unknown wait is what stands in the way, and it cuts both ways."],
 "antwoorden": [{"nr": 2, "oordeel": "nee", "prijsgevoel": "te_duur", "waarom": "I'm on the NHS list already, I'm not paying for what I'll get free in March."},
                {"nr": 4, "oordeel": "ja", "prijsgevoel": "goed", "waarom": "A plan with an end date beats another run of one-off sessions."}],
 "bezwaren": ["I'm already on the NHS list, why pay twice? (Karen, Dave)", "An app, when what I want is someone watching me do it (Pat)", "Eight weeks locked in before I know if it works (Liam)"],
 "toetsblok": {"weddenschap": "At least 2 of the next 10 new back patients choose Back Strong when it is mentioned at the first appointment.",
               "vraag": "Tell me about the last time your back went: what did you do, and what did it cost you?",
               "minitest": "Mention Back Strong with its price at the next ten first appointments and write down word for word what people say back.",
               "stopregel": "If fewer than 2 of the 10 have chosen it by 20 December, I turn it into a follow-on after three single sessions."}
}
```
