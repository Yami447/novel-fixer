# Style rules (v1)

The goal is NOT just grammar. The source is machine-style translation, so the result must read like natural English written by a native author.

## Core
- Correct grammar (tense consistency, articles, plurals, prepositions, word order, punctuation).
- Also fix **unnatural or illogical phrasing**: if a sentence is grammatical but a native reader would say "that makes no sense" or "nobody says that", rewrite it the way a native author would. Keep the meaning, events, and tone; never add, remove, or summarise content.
- Keep paragraph structure and `******` scene breaks. Use curly quotes “ ” ’. Continuing paragraphs of a multi-paragraph quote have no closing quote (as in the source).
- Names/terms follow rules/glossary.yaml.

## Known mistakes to avoid (found by the reader — re-check every chapter for these)
1. **Pronouns for characters.** Named characters and people (including non-human sapient ones such as elders, commanders, Ferguson, Knowles, Mir, Jones) are **he/she/his/her/him — never "it/its"**. Use "it" only for objects, animals, or truly non-sentient things. Pick gender from context, and keep it consistent. For an unidentified figure, repeat "the figure" instead of "it".
2. **Literal word-for-word renderings.** Replace stiff adverb/adjective constructions with natural ones.
   - "his expression was exceedingly ugly" → "his expression was very ugly"
   - "The scene was enormously exaggerated" → "The scene was very exaggerated"
   - Intensifier adverbs like exceedingly / enormously / sublimely / starkly / cardinally / utmost are almost always machine-translation artifacts. Use plain very / extremely / incredibly / completely, whichever fits. Keep "enormously" only where it is natural ("enormously difficult", "reduced enormously").
3. **Illogical subject/verb pairings.** Check that the grammatical subject can actually do the verb.
   - "Following a superior like me won't mistreat you" → "You won't be mistreated if you follow a superior like me."
4. **Wrong collocations.** Use the idiomatic noun.
   - "the chill of the atmosphere" → "the chill in the air"
5. **Awkward abstract-noun subjects** → make the person the subject.
   - "The utmost sincere gratitude filled its tone." → "His tone was filled with the utmost gratitude."
6. **Odd single-word mistranslations** (e.g. "sublime" for an expression, "Tibetan soldier card", "GG's script"): choose the word that fits the context, and note it in the final report so the user can check it.

## Required companion files
- rules/glossary.yaml — characters, pronouns, place names.
- rules/troops.md — troop rarity tiers, the Rare→Advanced translation bug, the per-chapter ledger, and the pre-scan procedure. Apply it in every batch.
- "Jujube" → "Russian olive" (mistranslation).

## Unit terminology (USER-DECIDED, final)
Source ch.14: "One squad had 10 people, one squadron had 10 squads, and one legion had 10 squadrons." The translation also calls the 10-person unit a "team" and sometimes a "company". Use ONLY these three words for troop units:
- **squad** = 10 troops. Source "team" / "small team" / "squad" (when it means troops, ~10) -> **squad**. "a small team of X" -> "a squad of X".
- **squadron** = 10 squads = 100 troops. Source "squadron" -> **squadron**. Ch.16 "more than a squadron, more than a hundred people"; ch.194 "100 dark gargoyles… a squadron".
- **legion** = 10 squadrons = 1,000 troops.
- Source "company/companies": decide from the numbers in context (about 10 -> squad; about 100 -> squadron; unclear -> report it). Never write "company" for troops.
- Check the arithmetic: "three squads" = 30 troops, "five squadrons" = 500, etc.; if the text gives a head-count, the unit must match it.
- "Battalion" and "Brigade" in the source (ch.255, 257, 297, 298: same unit, e.g. 1 brigade + 4 battalions + 1 brigade = "six units"; 21 brigades = 2 legions) = **squadron** (100 troops); write squadron. Original note on brigade: (ch.297-298, where "21 brigades = 210 squadrons" is stated loosely) = **squadron** (100 troops); write squadron.
- NOT troop units (keep "team"): non-military groups such as "search team", "exploration team", "rescue team", "carriage team", a player/guild "team". Real businesses (the "Shining Era" company) stay "company". "companions" is a different word.

### Ch.298 exception (verified against raw)
Ch.298 states the author's own chain: "21 brigades, 210 squadrons, 2100 squads" (=21,000 troops; text also says 20,000 vs 2,000, "tens of thousands", 10,000 reinforcements). So in ch.298 brigade = battalion = **legion** (1,000), 210 squadrons, 2,100 squads. The source's "two legions" (twice) contradicts this and is written as "more than twenty legions". In ch.255/257 "brigades" sit alongside "companies" of ~100, so those stay squadron. Rule: brigade/battalion = legion if the text gives a total of thousands, squadron if it sits beside companies/squadrons of ~100.
Ch.298 follow-ups: kobold army = 6 legions (~6,000) of the 21+ legions (~21,000) Chris brought; ch.299 "an entire legion of kobolds" is fine; ch.301 "10,000 soldiers" = "more than ten legions" (source says four — author slip); ch.303 "two legions" = "more than twenty legions".
