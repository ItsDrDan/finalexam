# Final Boss! Final Exam Review (ItsDrDan)

Practice for standardized multiple-choice chemistry finals in **CHEM 3A, 3B, 1A, 1B, 28A and 28B** at Fresno City College, and for chemistry students anywhere.

**Play:** https://itsdrdan.github.io/finalexam/ (add `?course=3A`, `3B`, `1A`, `1B`, `28A` or `28B`)

- 👾 **Living boss logo:** eight pieces of glassware (flask, beaker, test tube, Erlenmeyer, cylinder, volumetric flask, sep funnel, buret) with 12 rotating liquids; the boss takes a hit and loses HP on every correct answer, taunts on misses, gets worried when low, and KOs then respawns stronger.
- ⏱️ **Boss Battle:** timed practice exam. Every exam has the same topic counts and the same mix of easy, medium and hard questions, and never two near-identical questions. 🎮 Practice style (Boss HP, pace meter, 💡 hints and ✅ check-as-you-go feedback; the clock pauses while the student reads the explanation; hinted answers are sent without an exam code so exam statistics stay clean) or 🎓 Exam Day style (directions, bubble sheet, data sheet only, answers at the end).
- 🎯 **Topic Training:** pick a topic; hints and step-by-step explanations.
- 🩹 **Weak Spots:** brings back what you missed until you get it right twice.
- ⚡ **Quick 10:** ten mixed questions.
- 🎉 **Class Game** (teacher link: https://itsdrdan.github.io/finalexam/class/, not on the students' page): a teacher-run team game for the projector. Teams answer on whiteboards; the teacher reveals the answer and taps the teams that got it. 90-second clock (adjustable), Double Points, streak bonus, Final Wager, steals, and the whole class against the Boss. The end screen shows a QR code students scan to practice the same questions on their phones (`?set=` links). Every course has presets for its printed mock exams (Versions 1 to 4) with the booklet's letters.
- 💥 **Blitz:** beat the clock (90, 60 or 30 s per question), 3 lives, speed bonus and streak multiplier. After each answer the clock stops and shows why your pick is right or wrong, the explanation, and why the other choices are wrong.
- 🧮 **Practice calculator:** TI-36X Pro style, for practicing the keystrokes you'll use on exam day.
- 💬 **Every wrong answer explained:** pick a wrong choice and see why it's wrong, plus a list of why the other choices are wrong.
- ⚑ **Report a problem:** every explanation shows the question ID and a short report form that goes to Dr. Dan.

**Instructors:** ready-to-paste links for every course, topic keys, Boss Battle link options and Canvas steps are in [INSTRUCTORS.md](INSTRUCTORS.md).

**Courses:** 3A = intro chem · 3B = organic midterm + biochem final · 1A = gen chem I · 1B = gen chem II · 28A = organic chemistry I (majors) · 28B = organic chemistry II (majors). 5,775 questions in all, including ACS-style I/II/III statement items in every course.

- 🧪 **Organic (28A/28B):** skeletal structures with wedges and dashes, curved-arrow mechanisms with lone pairs, Newman projections, chair conformations, energy diagrams, and ¹H/¹³C NMR, IR and mass spectra drawn in the game, using real measured peaks (NIST WebBook IR and MS, literature NMR shifts; sources in tools/organic/SPECTRA_SOURCES_28A.md and _28B.md). Combined-spectra unknowns.

- 🔢 **New numbers (CHEM 1A pilot):** in Topic Training, pick *🔢 New numbers every time* for endless calculation practice (density, molecules, element mass, stoichiometry, limiting reactant, molarity, dilution, q = mcΔT, q = n·ΔH, PV = nRT, combined gas law). After a CHEM 1A calculation question, *🔢 Practice … with new numbers* gives another one. Wrong choices come from real mistakes (°C instead of K, mole ratio skipped, q = m·ΔH), each with its reason. Practice only: Boss Battle, Quick 10, Daily 5, Blitz and the Class Game keep their fixed questions. Templates are in `assets/gen.js`; `tools/check_gen.js` re-solves 3,000 versions of each from the question text. The 🔢 option also works offline after one online visit: `sw.js` saves `assets/gen.js` and the shared `chemparse.v2.js` (checked by `tools/test-sw.js`).
- 🎯 **ACS Traps (CHEM 3A and 1A):** in Topic Training, pick *🎯 ACS Traps* for 59 questions built around the wrong answers students chose most often on the Fall 2026 ACS finals (lone pairs and bond angles, subscript vs. charge, mole ratios, coefficients in ΔH, K expressions, osmosis, ions per formula unit). Original questions; no exam items are copied.

- 🩹 **Weak Spots** brings back your misses in a new random order every time (v105; v107: a question that leaves and comes back is still asked).
- 🟢 **CHEM 3A Boss Battle mix (v105):** 40% easy, 45% medium, 15% hard (other courses follow their bank's mix). 70 easier 3A questions (3A-861 to 3A-930) fill out Stoichiometry, Moles, Acids & Bases, Equilibrium, Gases and Heat. Set per course in `DMIX` in index.html.
- 🟢 **CHEM 1A Boss Battle mix (v106):** the same 40/45/15 mix. 70 easier 1A questions (1A-888 to 1A-957) fill out Thermochemistry, Moles & Composition, Reactions & Stoichiometry, Atoms/Ions/Naming, Gases and Measurement.

- 📶 **Fast and offline:** each course's questions are their own file (`data/bank-<course>.json`), so a phone downloads only the course it opens. After one visit, a course works offline.

All questions are original. Not affiliated with or endorsed by any exam publisher.

Current version: v108

For editors: the question banks live in `data/`. The tools in `tools/` (append_questions.js, apply_fixes.js, validate_bank.js, organic/install_banks.js) read and write them through `tools/bankio.js`, which also refreshes the version stamps in index.html so browsers and the offline cache fetch updated files.


`assets/qrcode.js`: QR Code Generator for JavaScript, Copyright (c) 2009 Kazuhiko Arase, MIT license (header in the file).
