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

## Unit terminology
- The source mixes "company", "companies", "squadron(s)" and "squad(s)" for the SAME troop unit (a group of troops, e.g. "three companies of void hunters"). Always write **squad / squads**. Never "company" (for troops) or "squadron". (Real businesses like the "Shining Era" company are unaffected.)

### Troop unit hierarchy (user-confirmed; text evidence in ch.162, 194, 298)
1 team = 10 troops; 1 squad (squadron/company) = 10 teams = 100 troops; 1 legion = 10 squads = 1,000 troops.
Use team / squad / legion only. Evidence: ch.162 "a team of ten people"; ch.194 "100 dark gargoyles… just enough for a squad"; ch.298 "five legions". Ch.163 "squad of longsword warriors" and 178 "more than a squad of sandworms" are the translator's own wording — left as is.
