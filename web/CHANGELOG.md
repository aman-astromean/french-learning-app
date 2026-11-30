# Parole UI change log

## 2026-11-11 · Consistent French word audio

- Expanded the Kokoro audio bank to dictionary words and word forms, verb headwords, and flashcards. A failed recording no longer falls back to a different voice.

## 2026-11-11 · Flashcard deck and visual refresh

- Added Previous and Next, left/right swipe and arrow-key navigation. The deck wraps and opens each new card on its French side.
- Added layered cards, drag feedback and directional transitions. Tap still reveals the translation; motion is reduced when requested by the device.
- Refreshed surfaces, progress, controls and heading hierarchy with lavender, pink and dark plum. Uses the Apple system font where available with system fallbacks.
- Established front-end as the UI branch. Pages publishes it with course data built from main.

## 2026-11-25 · Interactive Practice

- Added Practice to sidebar and mobile navigation with A0–C2 level and topic selection.
- Added visual choices, typed gaps, true/false, matching and tap-to-order model sentences.
- Added instant explanations, hints, first-pass results, mistake-only review and browser-local best scores.
- Includes 145 sets: original mixed-skill practice plus project-authored sentence and reading activities.

## 2026-11-29 · Browse the dictionary

- Empty dictionary search now shows the complete word bank in French alphabetical order.
- More entries appear as the word list scrolls, with a Show more fallback.
- Desktop search stays in a sticky side rail; Back to first words clears search and returns to the first batch.

## 2026-11-29 · Unlock the flashcard library

- All French-facing cards are available from every level without lesson-progress restrictions.
- Added alphabetical browsing, A–Z first-letter filters and French/English search.
- Added incremental list scrolling, a Show more fallback, and Back to first cards.
- Preserved stacked review, swipe, Previous/Next and remembered-card tracking.

## 2026-11-29 · Remove repeated flashcards

- Display identical French/English card pairs only once across lessons.
- Ignore cosmetic differences in case, whitespace and apostrophe style.
- Preserve accents, punctuation, different translations and explicit context differences.
- Keep original lesson cards and learner history unchanged.

## 2026-11-29 · Consistent pronunciation voice

- Removed browser speech synthesis entirely: missing or failed recordings show a clear message instead of changing voices.
- Expanded the audio generation targets to sentence examples, dialogue turns and conjugation forms.
- Audio is generated in independently cached batches and published only after all batches validate.

## 2026-11-29 · Playback coverage and update reliability

- Fingerprint browser assets together and offer a refresh when a new deployment is detected.
- Preserve the verified duplicate filter, including invisible-character cleanup.
- Include every exported example and pronominal variant in the audio manifest; require exact coverage before publication.

- Further duplicate audit: merge plain/IPA-only versions of the same meaning while retaining the phonetic guidance; preserve genuinely different IPA variants.
