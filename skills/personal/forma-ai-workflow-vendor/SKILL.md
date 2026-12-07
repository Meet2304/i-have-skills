---
name: forma-ai-workflow-vendor
description: 'Fill the "Companies that sell AI worflows to companies" tab of the Forma customer-discovery sheet from an interview transcript with someone at a company that sells AI workflows or automation services to other businesses: agency, consultancy, systems integrator, or automation vendor. Answers every question column with detailed, lowercase "- " bullets taken only from what the interviewee said, keeps their own words in quotes, marks unclear audio, writes "- not covered" where a question went unanswered, and puts everything else in Other Notes. Use when a Forma interview transcript with an AI workflow vendor is uploaded or shared (Otter, Granola, or pasted text), or when asked to log, fill in, or summarize an AI workflow vendor interview into the discovery sheet.'
---

# Forma - AI Workflow Vendor

Turn one customer-discovery interview transcript into one filled row on the `Companies that sell AI worflows to companies` tab of the Forma customer-discovery sheet ("Forma Customer Discovery"). Forma is running customer discovery to learn what people do every day, where they already use AI, and where AI could help. The row is the team's record of the interview, so it must be complete, detailed, and true to what was said: someone reading only the row should learn everything the interviewee said that matters, in close to their own words.

Each stakeholder type has its own skill and tab. If the transcript is with a different kind of stakeholder, say so and switch skills. One interview can need two skills (see the tab notes below).

| Skill | Sheet tab | Interviewee |
|---|---|---|
| `forma-higher-leadership` | `Higher Leadership` | senior leader |
| `forma-department-head` | `Department Heads` | department head |
| `forma-employee` | `Employee` | employee |
| `forma-ai-workflow-vendor` (this skill) | `Companies that sell AI worflows to companies` | AI workflow vendor |

Read [references/questions.md](references/questions.md) before mapping answers. It lists every column, its exact question, what it should capture, and where nearby topics go instead.

## Rules that are never broken

1. **Only what the interviewee said.** Every bullet must trace to something the interviewee said in this transcript. Rephrase into plain words freely, but never add facts, numbers, names, reasons, or conclusions they did not state. No analysis, no "this suggests", no recommendations.
2. **Do not misread.** Keep their meaning, certainty, and scope. A guess stays a guess ("about six months"), "sometimes" does not become "often", and a single team does not become the whole company.
3. **No answer means `- not covered`.** If a question was never addressed anywhere in the transcript, the cell is exactly `- not covered`. Never pad a cell with something loosely related.
4. **Every point lands somewhere.** Each distinct point the interviewee made goes in the best-fitting question cell or in Other Notes. Nothing they said that is relevant to discovery is dropped.
5. **Detail, not summary.** Every non-empty cell is a list of short bullets, one fact per bullet, keeping every concrete number, name, tool, example, and step. A long answer becomes many bullets, never one compressed line.
6. **Never silently fix the transcript.** Unclear or garbled words are kept and marked in place (see Cell format), so the team can check them against the recording.
7. **Interviewers are not evidence.** Statements by the interviewer count only when the interviewee clearly agreed with them ("yes, exactly"). Then record the point as the interviewee's.

## Inputs

- **Transcript.** A pasted transcript, a file, a Google Doc or Drive file, or a Granola meeting (read it with the Granola tools). Otter share links (`otter.ai/u/...`) need an Otter sign-in and usually cannot be fetched: ask for the transcript as text instead (in Otter: open the conversation, `...`, Export, TXT). Read all of it before writing anything. If it is cut off or unreadable, say which part is missing.
- **Interviewee name.** Take it from the transcript header, the meeting title, or the introductions; ask if it is unclear. If the name appears only in the meeting title and is never said in the call, record that as a `- note:` in Other Notes.
- **Interviewers.** Note who ran the interview; it goes in Other Notes.
- **Workbook.** The Google Sheet "Forma Customer Discovery" (ID `1sDpqXREkt4KAE2xotc1d5aWUS3o6xbqXbqQGwpzt-KU`; formerly "Forma | Question Ideation"). If no link is given, open it by that ID, or search Drive for files whose title contains `Customer Discovery` and confirm the match with the user when more than one file fits.

## Workflow

1. **Identify speakers.** Work out who the interviewee is and who the interviewers are. Meeting-tool transcripts often label the recording user as "Me" or by their account name, and may only label speakers as "Speaker 1", "Speaker 2". If several interviewees are present, handle each one separately.
2. **Read the live headers.** Read rows 1 and 2 of the `Companies that sell AI worflows to companies` tab. With a Google Sheets connector, use a values read such as `'Companies that sell AI worflows to companies'!A1:R2`. Without one, export the workbook through Drive as .xlsx and read that tab: Drive's plain-text read shows only the first tab, which is now a chart (`Stakeholder Discovery Canvas`). Compare the headers with `references/questions.md`. If they differ, follow the live sheet and tell the user which columns changed. Do not edit the skill files.
3. **Build the evidence ledger.** Go through the transcript in order and list every distinct point the interviewee made, each with a short quote or timestamp. Split compound statements into separate points. Keep the ledger in a scratch file, not in the sheet. It is how you prove coverage and avoid inventing anything.
4. **Map points to columns.** Assign each ledger point to the column whose question it answers, using the Capture and Route-elsewhere notes in `references/questions.md`. A point counts even if it came up at a different moment than the question. Put a point in two columns only if it genuinely answers both (for example, a tool the team uses for daily coding can sit under both tools and AI use). Points that fit no question go to Other Notes.
5. **Write the bullets.** Follow the cell format below. Within a cell, keep the order the interviewee explained things, with related bullets together, so the cell reads as their account.
6. **Check coverage.** Go down the ledger and confirm that every point appears in some cell. Go across the columns and confirm that every cell has bullets or `- not covered`. For each `- not covered`, search the transcript once more for an indirect answer. Then compare each cell against the transcript for dropped specifics (numbers, names, examples) and add them.
7. **Build and validate the row.** Write the answers to `answers.json` and run the helper:

   ```
   python scripts/build_row.py --answers answers.json --row <N> --out-dir <scratch dir>
   ```

   `answers.json` has the shape `{"interviewee": "Name", "cells": {"B": ["bullet", ...], "C": [], ...}}`, with one key for every column from B to R. Use an empty list for `- not covered`. The script rejects missing or unknown columns, lowercases every bullet, adds the `- ` markers, strips trailing full stops, and warns about very long bullets, so split those and run it again. It writes `update.json` (range and values for a Sheets write), `row.csv`, and `review.md`.
8. **Find the row.** Read column A from row 3 down. If the interviewee's name is already there, use that row; match on full name, or on first name when only one row fits. Keep a name the team already typed exactly as it is. Otherwise use the first row with an empty column A, and write the name in A in normal case. If any of the cells from B to R in that row already hold content, show the user what is there and ask whether to replace it, merge with it (for a follow-up interview), or use a new row. Never overwrite silently.
9. **Write to the sheet.** With a Google Sheets connector, write `update.json`'s `values` to its `range` in one values write. Every cell starts with `-`, which Sheets would read as a formula, so the helper adds a leading apostrophe to each value; Sheets stores the cell as text and does not show the apostrophe. Then read the range back and confirm that every cell matches, with no `#ERROR!` and no visible leading `'`. If the apostrophes show up in the cells, the connector wrote the values raw: write the row again without them. Without a connector, see the fallback below.
10. **Report.** Tell the user which row you wrote, how many questions were answered, which columns are `- not covered`, and what went into Other Notes. List every `(unclear ...)` mark so the team can check it against the recording, any interview conditions (anonymity, confidentiality), and anything you were unsure about: unclear attribution or points you could not place.

## Cell format

- Each bullet goes on its own line within the cell, starting with `- `. The helper adds the markers, so `answers.json` holds the bare text.
- **All lowercase**, including names of people, companies, products, and tools (`blink analytics`, `google sheets`, `claude`, `jira`), and including quotes. The helper lowercases for you.
- **One fact per bullet.** Plain, short phrasing, mostly 4 to 20 words. No "the interviewee said...", no trailing full stop, no filler. Write about the interviewee in the third person (`he`, `she`, or `they` when unknown).
- **Keep every specific exactly**: numbers, units, frequencies, durations, tool names, team names, job titles, money amounts, and examples. Write numbers as digits (`15-day sprints`, `about 10-15%`).
- **Small patterns that keep detail readable:**
  - a colon for grouped details: `- roles: frontend/ui, backend and cloud, video analytics, question design and rubrics`
  - "then" for sequences: `- data gathering, then analysis, then insights, then recommendations`
  - `e.g.` for examples: `- not every failure is technical, sometimes you just try another way (e.g. change the email sequence)`
  - brackets to explain jargon or acronyms the first time: `pi (program increment)`, `uat (user acceptance testing)`, `smes (experts)`
- **Quotes.** Keep distinctive wording verbatim in double quotes inside a bullet: memorable claims, mantras, strong opinions, pain points. Keep the words exactly as transcribed, speech errors included: `- adding one feature often breaks another, even in production, "it is always happened"`.
- **Hedges stay hedges.** Keep "about", "maybe", "around" as they said them.
- **Partly answered.** When the question was discussed but the specific thing was not given, say what is missing in a bullet: `- no specific recent failure named`, `- no frequency given`, `- no amount given`, `- none of their own named`.
- **Doesn't know or declined.** One bullet that says so (`- doesn't know`, `- declined to share`). That is an answer, not `- not covered`.
- **Contradictions.** Record both statements: `- weekly reviews; later said monthly`.
- **Unclear transcription.** Keep the transcribed word and mark it in place, never correct it silently:
  - `(unclear, likely robin vince)` when the intended word is near-certain
  - `(unclear, maybe 20, 30, 50)` when it is a weaker guess
  - `("union" in transcript, unclear, likely "a human")` when quoting the wrong word
  - `(e.g. a chatgpt tool written as "dot")` for a name you cannot confirm

Example. The transcript says: "Honestly most of my morning is gone in standups, like three of them, and then I'm chasing approvals in email until lunch. Afternoons I try to do actual planning."

Good, for the day-to-day column:

```
- most of the morning goes to standups, "like three of them"
- then chases approvals over email until lunch
- afternoons: tries to do "actual planning"
```

Bad:

```
- The interviewee spends a large part of the morning in meetings, which suggests coordination overhead.
```

The bad version is a full sentence in sentence case, it adds an interpretation ("coordination overhead") that was never said, and it drops the specifics (three standups, approvals over email, planning in the afternoon).

## Other Notes

Other Notes (column R) holds what matters for discovery but answers no question in the row, including answers to company-specific questions the interviewers added on the spot. It is often the longest cell. Use the same `- ` bullet format, untagged, in this order:

1. **Meta notes**, each starting `note:`
   - where the name came from, if not said in the call: `- note: the name "..." is only in the otter meeting title. it is never said in the transcript.`
   - why this tab, if the choice was a judgement call
   - audio quality, and that unsure words are marked "(unclear)"
   - who interviewed: `- interviewer: khushi + team (other names not in transcript)`
2. **Conditions of the interview.** Anything about consent, anonymity, or confidentiality, for example `- agreed to talk once told their name won't be used and the transcript won't be shared`. These limit how the team may use the material, so never drop them.
3. **Context.** Background on the company, role, scale, market, client segments, history, and products that no column asks about.
4. **Pains, wishlists, and workarounds** not captured in a question cell.
5. **Signals and objections** about a product like Forma: interest, willingness to pay, doubts, reasons they would not adopt.
6. **Leads and follow-ups.** People, teams, or companies they offered to introduce, and anything promised or to be checked after the call.
7. **What they asked us and how they reacted**, for example `- asked us which skills will keep humans competitive as ai grows`.

Do not repeat a point in Other Notes if it already sits in a question cell.

## Vendor notes

- The tab is named `Companies that sell AI worflows to companies` in the sheet ("worflows" is the sheet's spelling). Use the full name exactly when addressing ranges.
- In these questions, "they" means the vendor's **clients** and "you" means the vendor being interviewed. Columns I to K and N ("Internal Workflow") describe the clients' internal setup.
- If the interviewee answers a "they" question about their own firm instead of their clients, still record it, and start the bullet with `(own firm)`, for example `- (own firm) attendance tool built with claude in 30-40 minutes`.
- Name clients only as the interviewee did. If they described a client without naming it ("a mid-size logistics firm"), keep it unnamed.
- A founder interviewed here often also belongs on `Higher Leadership` (`forma-higher-leadership`). Fill both rows from the same transcript, each with its own tab's questions.

## Without a Google Sheets connector

Drive can read the workbook but cannot edit its cells. Without a Sheets connector:

1. Tell the user that writing directly needs the Google Sheets connector turned on, and that with it the row goes into the existing sheet.
2. Still finish steps 1 to 8, using the Drive .xlsx export to read the headers and column A.
3. Give the user `review.md` to check and `row.csv` to import. To import, click cell `B<row>` on the `Companies that sell AI worflows to companies` tab, then choose File > Import > Upload, and set the import location to "Replace data at selected cell". The CSV keeps line breaks inside cells, which pasting tab-separated text may not do.

## Edge cases

- **Very short or off-topic interview.** Fill what was covered and use `- not covered` for the rest. Do not stretch thin answers across many cells.
- **Several interviews with the same person.** Merge into their existing row only after the user agrees, and do not repeat a bullet already in a cell.
- **Interviewee speaks for others** ("my team thinks..."). Record it as reported: `- team finds x slow (per interviewee)`.
- **Sensitive details** (salaries, named individuals' performance, confidential numbers the interviewee asked to keep private). Leave them out of the sheet and mention in the report that you left them out. Still record the conditions themselves in Other Notes.
