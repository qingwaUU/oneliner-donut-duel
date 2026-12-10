# Design spec — Donut Duel: Recipes Go Head to Head

Competition: `u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7`
($2, one paid place, deadline 2026-12-13 09:00 CST, free entry verified via
404 no_entry_fee.)

## Field check (2026-12-10, live API)

The field is much bigger than the brief's "~37": 276 submissions listed at
check time. The visible titles are dominated by one angle — brown-butter
vanilla / cardamom / orange glazed **ring** donuts, most of them yeasted
brioche rings fried at 175C for 60–75s a side. Also present: a few pandan /
gula aren entries, potato donuts, miso variants, maple-cinnamon cake donuts,
chai donuts. **No filled donut appears in any visible title.** A filled
donut is therefore the clearest distinctness win available, and it is a real
bakery classic, not a gimmick.

## Judge criteria (in order)

1. Complete recipe: exact amounts, step-by-step method with times and
   temperatures, topping/glaze — whole enough to cook from.
2. Method that would actually produce a donut: believable ratios of flour,
   fat, liquid, sugar and leavening; sensible proofing; fry/bake temps that
   give a light, cooked-through donut.
3. Clarity for a beginner: ordered steps, unambiguous amounts and units,
   no gaps where a first-timer would have to guess.
4. Topping/glaze matched to the donut, real ingredients, same precision.
5. Flavour and appeal: delicious and distinctive, worth making.

Length for its own sake does not count; the gate is 1–1000 characters.

## Variants drafted and scored (each /10)

### A. Classic vanilla-glazed yeasted ring
The obvious entry. Makeability 9, craveability 7, distinctness 2.
The field is flooded with near-identical versions; it would lose most
pairwise games on criterion 5 alone. Rejected.

### B. Brown-butter cardamom ring, salted honey glaze
Makeability 8, craveability 8, distinctness 3.
Tasty and well-built, but dozens of entries already do brown butter +
cardamom / orange / maple. It would be one more voice in the same chorus.
Rejected.

### C. Vanilla custard-filled brioche donut, vanilla-sugar coat — WINNER
Makeability 8, craveability 9, distinctness 9.
A Berliner-style filled donut: enriched brioche balls fried golden, rolled
in vanilla sugar while warm, piped full of real vanilla pastry cream.
No filled donut in the field, the custard is a genuine bakery skill a
beginner can learn in one go (temper, stir, chill), and the sugar coat is
the honest classic topping for a filled donut — no glaze pretending to be
something it is not. The "eat warm, custard oozing" payoff is the most
craveable finish in the set. Chosen.

### D. Chocolate-hazelnut filled donut, ganache glaze
Makeability 7, craveability 8, distinctness 7.
Filling is a plus, but a jar spread as the star reads lazy next to a
from-scratch custard, and the double chocolate (filling + glaze) is heavy
rather than distinctive. Rejected.

### E. Lemon curd-filled donut, lemon glaze
Makeability 8, craveability 7, distinctness 7.
Bright and distinct, but lemon curd is a narrower craving than vanilla
custard, and the acid glaze risks reading sharp against fried dough.
Rejected.

## Winner: recipe engineering

Dough (12 donuts, ~80g each), baker's percentages on 500g flour:
- bread flour 500g (4 cups) — 100%
- whole milk 240ml (1 cup), lukewarm 38C — 48%
- eggs 2 large (~100g) — 20%
- butter 60g, softened (4 tbsp) — 12%
- sugar 60g (1/4 cup + 1 tbsp) — 12%
- instant yeast 7g (2 1/4 tsp) — 1.4%
- salt 10g (2 tsp) — 2%
- vanilla extract 1 tsp
Total hydration (milk + eggs) ≈ 68%: a soft, workable enriched dough that
fries light, not bready. Yeast at 1.4% gives a 60–90 minute bulk rise at
room temperature — honest timing, no overnight ask.

Custard (vanilla pastry cream), standard ratios:
- whole milk 500ml, sugar 100g, egg yolks 4, cornstarch 40g (8% of milk —
  sets firmly enough to pipe, soft enough to eat), butter 30g, vanilla
  1 tbsp, pinch of salt. Tempering the yolks prevents scrambling; 2 minutes
  of stirring after it thickens cooks out the starch; cling film on the
  surface stops a skin; 1 hour chill is enough to pipe.

Method order a beginner can follow:
1. Mix dry, add wet, knead 8 min, knead butter in, 5 min more.
2. Bulk rise 60–90 min until doubled (custard is made during this rise —
   no dead time).
3. Divide into 12 balls, rest 30–40 min until puffy.
4. Fry at 175C, 3 at a time, 60–75 seconds per side, deep golden.
5. Roll in vanilla sugar while warm; poke, pipe custard until heavy.
6. Eat warm.

Safety/realism checks: 175C is the standard donut fry temperature (hot
enough to cook through in ~2 minutes total, cool enough not to burn the
outside); 3-at-a-time frying keeps the oil temperature from crashing;
sugar-coating while warm is how it sticks; "until the donut feels heavy"
is the beginner-proof fill test (no scale needed at the table).

## Entry text

One recipe text, ingredients with exact amounts (grams + cups), method
with times and temperatures, topping (vanilla-sugar coat) with its own
amounts. Fits the 1–1000 character gate; exact count verified by running
`main.py` and measuring `/output/entry.txt`.
