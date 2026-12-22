# 01 Building the panel: intake and eight cards

## Intake: four questions, one per message

Read the website yourself first (home page, offer and prices, about page) and let the practitioner only confirm what you found there.

1. **What do you do, and for whom?** In everyday words, not the tagline on the site.
2. **What do you offer, and what does it cost?** Free things too.
3. **Five things clients actually said.** From an intake, an email, a review. No names, nothing that points to a person.
4. **Who drops out, or never comes?** Where does it go wrong: the price, the first call, after one session?

Keep the answers in `intake`, so a later conversation never asks them again.

**If someone pastes something identifying,** say so kindly, don't repeat it, and use only the anonymous part.

### No clients yet, or no phrases?

Don't invent a panel out of thin air. Work in this order:
- **Recognise:** offer ten phrases clients typically say in this profession and this country (see `03`). The practitioner picks the ones they recognise. Those count as `herkend`.
- **Public language:** with Claude's search and read tools, four searches at most: colleagues' reviews and a forum where people ask about this problem. Take the tone, never names, and rewrite in your own words. Those count as `markt`.
- **Everything else is an assumption.** Say so. With no own and no market phrases, set `"op_aannames": true`.

## The eight cards

**A card describes the person, never your offer.** No product names, no prices of your offer, no reactions to an idea. Those belong to a question. So the panel works for every next question.

| Field | What goes in it |
|---|---|
| `kop` | Their problem in their own tone, may raise a smile |
| `situatie` | Work, where they live, what happened, in two sentences |
| `waarom_nu` | What made them start looking this week |
| `geprobeerd` | What they already did, free things and doing nothing included |
| `zegt` | One or two sentences. The first rests on a real client phrase, lightly reworded |
| `geld` | How they think about money, in their words, without your prices |
| `haakt_af` | What generally puts them off: jargon, long pages, a big promise |
| `vindt_je` | Where they look for help: their GP, Instagram, a friend |
| `nachtelijk_googelen` | What they type into Google at 2 a.m. |
| `dimensies` | Four numbers from 0 to 100, see below |

**The mix of eight:** about four core clients, two doubters, one edge case (someone you are not the right place for: practice saying no and referring on) and optionally one referrer or partner who has a say.

**Two no-chairs.** Give two clients `"nee_stoel": true`. They defend the strongest reason not to buy that fits this practice: the sceptic, the person who wants something other than what you offer, the one who bought something once and never used it. They are not caricatures: their reason is real.

**Four dimensions,** spread as widely as you can:
- `geld`: 0 = every penny counts, 100 = if it helps, price doesn't matter
- `fase`: 0 = just happened, it has to stop now, 100 = been going on for years
- `hulp`: 0 = never sought help, 100 = tried a lot already
- `scepsis`: 0 = believes promises quickly, 100 = wants proof

If a scale fits this practice badly, rephrase it at the top of the panel (`dimensies` with `links` and `rechts`).

## Check before you show anything

1. **Every card rests on a real phrase.** Use each real phrase twice at most, worded differently each time.
2. **No two cards in the same spot.** The script warns when they are too alike.
3. **No caricatures.** Everyone has a reason to say yes and a reason to say no.
4. **No stacked vulnerability.** Not one person who is poor, ill, lonely and old. Age is not a weakness.
5. **Care that holds up.** The edge case shows where your boundary is. Red flags go to the GP today; the employer only via occupational health.
6. **Nothing identifying** from the intake ends up on a card.
7. **Who is missing?** Show the eight headlines as a list and ask: who often comes to you that isn't here? Swap once at most. Has the panel already answered questions, then the old card moves to `archief` and the new client gets a new number. Otherwise the old answers end up under the new client's name.

## Humour

Only in `kop` and `nachtelijk_googelen`. Laugh at the situation, never at the person, their pain, body, culture or money. Edge cases and referrers are never the joke. When in doubt, leave it out.
