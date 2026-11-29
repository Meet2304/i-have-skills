---
name: forma-ai-workflow-vendor
description: 'Fill the "Companies that sell AI worflows" tab of the Forma customer-discovery sheet from an interview transcript with someone at a company that sells AI workflows or automation services to other businesses: agency, consultancy, systems integrator, or automation vendor. Answers every question column with short bullets taken only from what the interviewee said, puts "-" where a question went unanswered, and puts other useful points in Other Notes. Use when a Forma interview transcript with an AI workflow vendor is uploaded or shared, or when asked to log, fill in, or summarize an AI workflow vendor interview into the discovery sheet.'
---

# Forma - AI Workflow Vendor

Turn one customer-discovery interview transcript into one filled row on the `Companies that sell AI worflows` tab of the Forma question sheet ("Forma | Question Ideation"). Forma is running customer discovery to learn what people do every day, where they already use AI, and where AI could help. The row is the team's record of the interview, so it must be complete, short, and true to what was said.

Each stakeholder type has its own skill and tab. If the transcript is with a different kind of stakeholder, say so and switch skills.

| Skill | Sheet tab | Interviewee |
|---|---|---|
| `forma-higher-leadership` | `Higher Leadership` | senior leader |
| `forma-department-head` | `Department Heads` | department head |
| `forma-employee` | `Employee` | employee |
| `forma-ai-workflow-vendor` (this skill) | `Companies that sell AI worflows` | AI workflow vendor |

Read [references/questions.md](references/questions.md) before mapping answers. It lists every column, its exact question, what it should capture, and where nearby topics go instead.

## Rules that are never broken

1. **Only what the interviewee said.** Every bullet must trace to something the interviewee said in this transcript. Rephrase and shorten freely, but never add facts, numbers, names, reasons, or conclusions they did not state.
2. **Do not misread.** Keep their meaning, certainty, and scope. A guess stays a guess (`~20 people (est.)`), "sometimes" does not become "often", and a single team does not become the whole company.
3. **No answer means `-`.** If a question was never addressed anywhere in the transcript, the cell is exactly `-`. Never pad a cell with something loosely related.
4. **Every point lands somewhere.** Each distinct point the interviewee made goes in the best-fitting question cell or in Other Notes. Nothing they said that is relevant to discovery is dropped.
5. **Bullets, not sentences.** Every non-empty cell is a list of short bullets: the gist, one idea per bullet.
6. **Interviewers are not evidence.** Statements by the interviewer count only when the interviewee clearly agreed with them ("yes, exactly"). Then record the point as the interviewee's.

## Inputs

- **Transcript.** A pasted transcript, a file, or a Google Doc or Drive file. Read all of it before writing anything. If it is cut off or unreadable, say which part is missing.
- **Interviewee name.** Take it from the transcript header or the introductions; ask if it is unclear.
- **Workbook.** The Google Sheet "Forma | Question Ideation". If no link is given, search Drive for files whose title contains `Question Ideation`, and confirm the match with the user when more than one file fits.

## Workflow

1. **Identify speakers.** Work out who the interviewee is and who the interviewers are. Meeting-tool transcripts often label the recording user as "Me" or by their account name. If several interviewees are present, handle each one separately.
2. **Read the live headers.** Read rows 1 and 2 of the `Companies that sell AI worflows` tab. With a Google Sheets connector, use a values read such as `'Companies that sell AI worflows'!A1:R2`. Without one, export the workbook through Drive as .xlsx and read that tab: Drive's plain-text read shows only the first tab. Compare the headers with `references/questions.md`. If they differ, follow the live sheet and tell the user which columns changed. Do not edit the skill files.
3. **Build the evidence ledger.** Go through the transcript in order and list every distinct point the interviewee made, each with a short quote or timestamp. Keep the ledger in a scratch file, not in the sheet. It is how you prove coverage and avoid inventing anything.
4. **Map points to columns.** Assign each ledger point to the column whose question it answers, using the Capture and Route-elsewhere notes in `references/questions.md`. A point counts even if it came up at a different moment than the question. Put a point in two columns only if it genuinely answers both. Points that fit no question go to Other Notes.
5. **Write the bullets.** Follow the cell format below. Within a cell, put the most important bullet first.
6. **Check coverage.** Go down the ledger and confirm that every point appears in some cell. Go across the columns and confirm that every cell has bullets or `-`. For each `-`, search the transcript once more for an indirect answer.
7. **Build and validate the row.** Write the answers to `answers.json` and run the helper:

   ```
   python scripts/build_row.py --answers answers.json --row <N> --out-dir <scratch dir>
   ```

   `answers.json` has the shape `{"interviewee": "Name", "cells": {"B": ["bullet", ...], "C": [], ...}}`, with one key for every column from B to R. Use an empty list for `-`. The script rejects missing or unknown columns. It also warns about long or multi-sentence bullets, so fix those and run it again. It writes `update.json` (range and values for a Sheets write), `row.csv`, and `review.md`.
8. **Find the row.** Read column A from row 3 down. If the interviewee's name is already there, use that row; match on full name, or on first name when only one row fits. Otherwise use the first row with an empty column A, and write the name in A as well. If any of the cells from B to R in that row already hold content, show the user what is there and ask whether to replace it, merge with it (for a follow-up interview), or use a new row. Never overwrite silently.
9. **Write to the sheet.** With a Google Sheets connector, write `update.json`'s `values` to its `range` in one values write. The values are already escaped: a cell starting with `-`, `=`, `+`, or `@` gets a leading apostrophe so Sheets stores it as text. Then read the range back and confirm that every cell matches, with no `#ERROR!`. Without a connector, see the fallback below.
10. **Report.** Tell the user which row you wrote, how many questions were answered, which columns are `-`, and what went into Other Notes. List anything you were unsure about: unclear attribution, transcription errors you corrected, or points you could not place.

## Cell format

- Each bullet goes on its own line within the cell, starting with `• `. The helper adds the `• ` markers, so `answers.json` holds the bare text.
- Aim for 3 to 12 words per bullet. Use fragments, not sentences: no "The interviewee said...", no trailing period, no filler.
- Keep the specifics exactly: numbers, units, frequencies, tool names, team names, job titles, and money amounts.
- Keep their hedges short: `(est.)`, `(unsure)`, `~`. Keep their strong wording in short quotes when the wording itself matters, such as a pain point: `"nightmare every month-end"`.
- If they said they do not know, or declined to answer, write one bullet that says so (`Doesn't know`, `Declined to share`). That is an answer, not a `-`.
- If they contradicted themselves, record both statements: `Weekly reviews; later said monthly`.
- Fix obvious transcription errors only when the intended word is unambiguous from context (for example, "Sales Horse" meaning Salesforce). Otherwise keep the word and add `(sp?)`. List every correction in the report.

Example. The transcript says: "Honestly most of my morning is gone in standups, like three of them, and then I'm chasing approvals in email until lunch. Afternoons I try to do actual planning."

Good, for the day-to-day column:

```
• 3 standups every morning
• Chases approvals over email until lunch
• Afternoons: planning work
```

Bad:

```
• The interviewee spends a large part of the morning in meetings, which suggests coordination overhead.
```

The bad version is a full sentence, it adds an interpretation ("coordination overhead") that was never said, and it drops the specific facts.

## Other Notes

Other Notes (column R) holds what matters for discovery but answers no question in the row. That includes answers to company-specific questions the interviewers added on the spot. Start each bullet with one tag so the column can be scanned:

| Tag | Use for |
|---|---|
| `[Context]` | Background on the company, role, or market |
| `[Pain]` | A problem or frustration not captured in a question cell |
| `[Workaround]` | How they cope with a problem today |
| `[Signal]` | Interest in, or willingness to pay for, a product like Forma |
| `[Objection]` | Concerns, doubts, or reasons they would not adopt |
| `[Lead]` | People, teams, or companies they offered to introduce, or suggested we talk to |
| `[Follow-up]` | Things promised or to be checked after the call |
| `[Quote]` | A short line worth keeping word for word |

Do not repeat a point in Other Notes if it already sits in a question cell.

## Vendor-specific notes

- The tab name is spelled `Companies that sell AI worflows` in the sheet ("worflows" is the sheet's spelling). Use it exactly when addressing ranges.
- In these questions, "they" means the vendor's **clients** and "you" means the vendor being interviewed. Columns I to K and N ("Internal Workflow") describe the clients' internal setup.
- If the interviewee answers a "they" question about their own firm instead of their clients, still record it, and start the bullet with `(own firm)`.
- Name clients only as the interviewee did. If they described a client without naming it ("a mid-size logistics firm"), keep it unnamed.

## Without a Google Sheets connector

Drive can read the workbook but cannot edit its cells. Without a Sheets connector:

1. Tell the user that writing directly needs the Google Sheets connector turned on, and that with it the row goes into the existing sheet.
2. Still finish steps 1 to 8, using the Drive .xlsx export to read the headers and column A.
3. Give the user `review.md` to check and `row.csv` to import. To import, click cell `B<row>` on the `Companies that sell AI worflows` tab, then choose File > Import > Upload, and set the import location to "Replace data at selected cell". The CSV keeps line breaks inside cells, which pasting tab-separated text may not do.

## Edge cases

- **Very short or off-topic interview.** Fill what was covered and use `-` for the rest. Do not stretch thin answers across many cells.
- **Several interviews with the same person.** Merge into their existing row only after the user agrees, and do not repeat a bullet already in a cell.
- **Interviewee speaks for others** ("my team thinks..."). Record it as reported: `Team finds X slow (per interviewee)`.
- **Sensitive details** (salaries, named individuals' performance, confidential numbers the interviewee asked to keep private). Leave them out of the sheet and mention in the report that you left them out.
