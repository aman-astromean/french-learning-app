# Interactive Practice

145 sets with 520 activities span A0–C2: seven original mixed-skill sets, 80 model-sentence sets and 58 reading/dialogue sets adapted from the project's authored course. Tasks include visual-label choices, typed gaps, true/false, matching and sentence ordering. Levels are curriculum targets, not independent CEFR certification. Advanced practice tests discourse and meaning as well as grammar. It does not certify fluency.

Topic discovery references: [French worksheet listings](https://www.liveworksheets.com/search-worksheets/language/fr), [negation topic listing](https://www.liveworksheets.com/worksheet/fr/francais-langue-etrangere-fle/240851), [negation and restriction listing](https://www.liveworksheets.com/worksheet/fr/francais-langue-etrangere-fle/7698819). The review covered public listings/descriptions. No worksheet images, recordings, answer keys or complete third-party exercises are copied or bundled. Activities are authored for this project; Liveworksheets does not endorse them.

`practice_content.py` populates `practice_sets` and `practice_items` during the database build. `export_practice.py OUTPUT_DIRECTORY` produces the catalog and level JSON for the UI. Canonical content remains on main; the interactive runner remains on front-end.

Each question has a model answer and explanation. Typed answers normalise spaces, case and apostrophes while preserving accents. Sentence-order questions target the supplied model; alternatives are not exhaustively assessed. Matching requires every pair to be correct. Hints and answers remain learner-controlled. Results are stored only in the current browser, independent of course progress.
