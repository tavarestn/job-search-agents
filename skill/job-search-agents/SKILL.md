---
name: job-search-agents
description: Run a truthful, multi-agent job search for one person - build a fact base from their LinkedIn, set rules, goals and an autonomy level, then find open roles, score fit, write one ATS resume per job and track every application. Use when asked to apply to jobs, tailor a resume to a posting or organise a job search.
---

# Job search agents

A job search split into roles with clear inputs and outputs, so that volume never costs truth.
The full role cards are in `agents/` of this repository; the templates in `templates/`.

## Before anything else: the fact base

1. Read the person's LinkedIn profile (or the PDF from "More > Save to PDF") and any resume they give.
2. Build `PERFIL-BASE` with `templates/profile_base.yaml`: one ID per experience (E*), result (R*),
   tool (T*), certification (C*) and degree (F*), each with its source.
3. Anything not written in a source is `PERGUNTAR`. Ask all of them in one list.
4. Get explicit approval before writing a single resume.

## Rules that never change

- Every resume line with a result cites a fact ID. No ID, no line. Rephrase, reorder and use the
  posting's vocabulary; never create experience, tools, certifications, numbers, titles or dates.
- Current role on top with the dates from LinkedIn.
- Nothing confidential from current or past employers.
- Passwords, codes, 2FA, CAPTCHA, payments and signatures go to the person.
- Sensitive form questions (salary, disability, race, gender, visa, background, reason for leaving)
  are answered only from the approved `templates/answer_bank.yaml`; a new question stops the flow.
- Eligibility questions are answered truthfully even when that ends the application.
- No messages to recruiters without the person approving the text.

## Roles

| # | Role | Output |
|---|---|---|
| 0 | Orchestrator | runs the round, enforces rules and autonomy, one summary per round |
| 1 | Profile curator | PERFIL-BASE and answer bank |
| 2 | Job scout | job cards from official career pages, Greenhouse, Ashby, Lever; closed roles dropped |
| 3 | Fit analyst | 0-100 score with requirements mapped to fact IDs and real gaps |
| 4 | ATS writer | one resume per job + `scripts/ats_check.py` report |
| 5 | Cover letter writer | up to 200 words, only when asked for |
| 6 | Application agent | prepared / prefilled / sent, per autonomy level |
| 7 | Tracker | `templates/tracker.csv`, follow-ups, weekly response rates |
| 8 | Interview prep | likely questions with STAR answers from facts only |

## Autonomy levels

0 observe · 1 prepare for approval (default) · 2 prefill without submitting ·
3 submit only when fit >= threshold, no field outside the answer bank, ATS check passed and the
daily cap is not reached. Any doubt drops that job back to level 1. Only the person changes the level.

## A round

1. Scout up to 15 roles from the last 7 days and confirm each is open on its official page.
2. Score them; keep the best 5 above the minimum.
3. Write one resume per job; run `python scripts/ats_check.py job.txt resume.md --min 70`.
   It must report full fact tracing and no layout problems.
4. Act per autonomy level and log everything in the tracker.
5. Report: job, company, link, score, status and exactly what the person still has to do.
