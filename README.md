# TOEFL iBT Study Project

Study materials based on **Barron's TOEFL iBT, 15th Edition** by Pamela J. Sharpe, Ph.D.

- **Source PDF provided by user:** https://dl.languagecentre.ir/barron/TOEFL_iBT_15th_Edition.pdf
- **Publisher / date:** Barron's Educational Series, 2016 (15th edition, 864 pages, ISBN-13: 9781438076256)
- **Status in this sandbox:** The host `dl.languagecentre.ir` is not reachable from here
  (outbound access is limited to GitHub / npm / PyPI, and the TLS connection to that
  host fails), so the PDF could **not** be downloaded into this repo automatically.

## How to add the book locally

Run the helper script from your own machine/network:

```bash
bash tools/download_book.sh
# -> books/TOEFL_iBT_15th_Edition.pdf
```

Or download it in your browser and drop the file into `books/`, then tell the
agent to process the uploaded/local file (summarize, extract vocabulary,
build practice sets, etc.). PDF/MP3 files are git-ignored — do not commit the
copyrighted book to GitHub.

## Book structure

1. **Orientation** — how to use the book, FAQs, study habits
2. **Review of TOEFL iBT Sections** — Reading, Listening, Speaking, Writing
3. **Academic Skills** — Campus Vocabulary, Taking Notes, Paraphrasing,
   Summarizing, Synthesizing
4. **Model Tests** — Model Test 1 (Pretest) through Model Test 7, plus a CD-ROM test (Model Test 8)
5. **Answers and Audio Scripts** for activities, quizzes, and model tests
6. **Score Estimates** — scoring procedure and reference charts
7. **Resources** — registration centers, websites, glossary

See [STUDY_PLAN.md](STUDY_PLAN.md) for an 8-week plan built around this structure.

> Note: This is the 2016 edition. Check ETS for the current TOEFL iBT format
> and scoring before your test date — formats have been revised since 2016.

## Interactive learning app (start here to learn TOEFL)

Open `index.html` in a browser (or run any static server, e.g. `python3 -m http.server`
in this folder), then work through the tabs:

- **Home** — set your target score / test date, see today's 45-minute session
- **Reading** — 2 original passages with 10 questions + explanations
- **Listening** — 2 lectures/conversations played aloud by your browser, with note-taking
- **Speaking** — timed 45s prep / 60s speak prompts (+ optional live voice transcription)
- **Writing** — timed independent & integrated tasks with word counts and checklists (drafts auto-save)
- **Vocabulary** — 36 campus/academic flashcards with examples
- **Academic Skills** — paraphrasing quiz and summarising-order exercise
- **Study Plan** — the 8-week plan below as an interactive checklist

All content in `data.js` is original practice material written for this project
(it follows the Barron's chapter structure but copies no book questions or text).
Progress is stored only in your browser (`localStorage`).
