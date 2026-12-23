---
name: professional-document-studio
description: >-
  Use when designing a neutral survey or questionnaire, interpreting survey
  evidence, preparing a tailored CV or résumé and interview materials, or
  creating or reviewing a polished report, form, or print-ready PDF where
  accuracy, legibility, source provenance, and privacy matter.
---

# Professional Document Studio

## Outcome
Produce an artefact that its real recipient can read, use, and trust: accurate content first, clear design second, verified delivery third. Use the smallest suitable workflow. This is a general-purpose skill, not a LocalEats product specification. For LocalEats-specific customer research, also consult its specialist research skill only when relevant.

## Choose one route
| Request | Work product |
| --- | --- |
| Survey / feedback questionnaire | Decision brief, short question set, recruitment/analysis plan, optionally printable form |
| CV / résumé / job application | Evidence-matched tailored CV, editable source when useful, requested submission format |
| Interview preparation | Verified appointment and employer facts, role-specific preparation, grounded examples |
| PDF / document / report | Audience-appropriate structured document with real source data and visual and text QA |

Read the brief, recipient requirements and only the source material needed. If a missing fact materially changes the result, ask specifically; otherwise draft around it without invention. Do not send, submit, publish or recruit until authorised. Do not transfer private records to an unapproved external service to improve appearance. Use installed free/local tools whenever possible.

## Survey: decision to evidence
1. **Decision:** state what choice the survey will inform and why a survey is the right method. Define population, inclusion criteria, geography, period, and evidence threshold. If behavior or usability observation is more suitable, recommend that method instead.
2. **Design:** make each question measure one issue. Use a fixed, realistic recall period. Prefer plain, neutral wording and brief questions. Ask about recent behavior before opinions or proposals. Avoid leading, double-barrelled, assumed or hypothetical claims; use a balanced scale with explicit endpoints, relevant "Not applicable" or "Prefer not to answer" choices, and non-overlapping options. Do not force optional demographic or sensitive questions. Put sensitive items late and only if genuinely needed.
3. **Sampling:** explain recruitment, sampling method, inclusion, sample size and selection/nonresponse limitations. A convenience sample is directional feedback, never population prevalence. Use no margin of error for non-probability samples without defensible estimation.
4. **Pilot:** have a small intended-audience sample try the questionnaire in its actual mode; check comprehension, length, skip logic, inaccessible fields, mobile/print layout and answer completeness. Revise before fielding. A simulation only verifies the form; it is not respondent evidence.
5. **Data protection:** tell participants the purpose, voluntary nature, what data is collected, use/sharing, and retention. Collect minimum necessary personal information and restrict access. Separate contact/recruitment details from responses. Use anonymous or pseudonymous responses when possible, never imply anonymous when identifiable. Confirm applicable local privacy requirements, including POPIA in South Africa, before real collection.
6. **Analysis:** preserve missing, mixed and negative responses. For each finding give counts and denominator, collection period, question wording, sample method, missing/excluded responses and caveats. Separate recorded observations from inference. Cite only actual data. Never invent responses, statistics, significance, ratings or participant quotes.

Example: replace "Would you love our faster and cheaper app?" with "In the past 7 days, how many times did you order food for collection?" followed separately by a neutral question about the last order's waiting time. A 10-person convenience survey can identify themes; report counts and limitations rather than claiming market-wide demand.

## Tailored CV and interview preparation
- Read the verified job notice and the latest authorised CV/work history. Create a private evidence map of requirement → actual evidence → missing/unknown. Distinguish required conditions from preferences and employer-specific questions.
- Use confirmed facts only: exact name, current contact details, dates, employment/self-employment, duties, qualifications, training and supported achievements. Do not invent employers, titles, experience, certifications, results, metrics, awards, skills, references or eligibility claims. A transferable skill is not work experience in that target sector. Label willingness to learn as such, not an existing qualification. Where history is unclear, omit or flag for confirmation rather than hiding the gap.
- Open with the name, verified reachable contact information and broad relevant location; no unnecessary national ID, photo, full home address, protected demographic information or ID scans. Include additional personal details only when legitimately required and approved for that recipient. Do not publish applicant information in a public repo. Never include another person's reference details without appropriate permission.
- Use a clear, honest target line such as "Applying for Bakery Counter Assistant", followed by a 2–3-line profile, relevant skills, reverse-chronological work history with verified dates and specific duties, education, and languages or other genuinely relevant qualifications. For each bullet: action + concrete task/useful outcome; quantify only from evidence. Use the posting's relevant vocabulary naturally. Avoid empty adjectives, keyword stuffing, unsupported superlatives, and claiming the target job as a job already held.
- Default to a one-page entry-level CV on A4 if readable; use a second page rather than shrinking type excessively. Keep a single-column reading order, familiar section headings, selectable text, no decorative tables/textboxes/photos/ratings, and a restrained accent. Follow the employer's requested file type; a simple PDF is useful for printing, but offer an editable DOCX if useful. Do not guarantee ATS success or an interview.
- Prepare a separate interview sheet when requested: verify employer and role, location, date/time and required documents from supplied confirmation and first-party sources; distinguish likely duties and suggested questions from a published job specification. Ground answers in the candidate's own examples (situation, task, action, result); acknowledge missing experience honestly, show learning readiness. Let the applicant answer applicant-only declarations/assessments themselves. Do not coach fabricated stories or guessed qualifications.

## PDF / report creation: design and production
1. Set a document contract: audience, task, format, page count target, paper size, hierarchy, data/source inventory, accessibility and print constraints. A report uses answer-first summary, findings linked to evidence, limitations and actions; a form uses clear labels and adequate handwriting/touch space. CV layout follows the simpler route above.
2. Design using a restrained type scale, consistent spacing and semantic colour, strong contrast (no colour-only meaning), clean alignment and clear page boundaries. Practical defaults for A4: 16–22 mm margins; body ~10.5–12 pt; headings 13–18 pt; name/title 19–26 pt with readable line height. Adjust to content; avoid tiny fonts or excessive blank space. For reports use meaningful page numbers, sharp charts, clear units and source/caveat captions; prefer direct labels and sensible axes. For forms, protect signature fields and keep a question with its answer options. Avoid unnecessary decorative elements, logos and copyrighted designs; use approved brand assets only.
3. Use the existing native PDF/document skill if installed for tooling. For simple deterministic PDF use installed ReportLab or comparable layout tooling; for visual reports use local HTML/CSS and a browser PDF export with print styles; for editable documents use a native DOCX authoring tool. For diagrams, retain source if useful. Use free installed fonts with permitted embedding and support the required glyphs. No blind third-party script installs, paid APIs, remote private-data templates, or external upload.
4. Inspect actual final file: check PDF page count and paper size (for example with `pdfinfo`); extract text with `pdftotext`, pdfplumber or comparable to check reading order, critical names, dates, amounts, headings and missing glyphs. Render every page to images (for example `pdftoppm -r 144 -png input.pdf preview`) and inspect at readable zoom. Text extraction alone is not visual verification. Check clipping, overflow, wrapping, spacing, print margins, contrast and headings/page breaks; tables must not truncate, charts must have labels, and QR codes must decode to the verified intended URL. For an interactive PDF, verify actual form field values and interaction as well as rendering. Test grayscale printing appearance for CVs and questionnaires. Fix the source, export again, and recheck the final version. Do not claim physical print or ATS acceptance if only a digital rehearsal was performed.
5. When sharing, inspect document metadata, hidden edits, links and attachments; remove private internal notes and unnecessary identifiers. Keep private CVs and raw research data private. Use descriptive filenames, e.g. `Name_Bakery_Counter_Assistant_CV.pdf` (actual verified name) and provide the real file, not a screenshot or a claim of success without an attachment. Keep reusable sources separate and label what was verified, limitations and what the recipient needs to do.

## Release checks
- Content matches the verified brief and authoritative source; caveats visible.
- No fabricated fact, personal detail, data point, logo, or claim.
- The visual PDF is clean, readable and correctly paginated; extracted text matches source.
- Target-specific CV is ATS-readable by structure and selectable text, not a promise of machine scoring.
- Survey is pilot-ready; collecting real responses requires permission and cannot be replaced by AI.
- Only approved destinations and audience; no paid tools without approval.
- For `evals/evals.json`, run each assertion in fresh sessions with fictional data; these are evaluation specifications, not proof of measured success.

## Primary references (consult if the task needs current details)
Original synthesis; no external skill code copied.
- [OpenAI PDF skill](https://github.com/openai/skills/blob/main/skills/.curated/pdf/SKILL.md) — local generation, text extraction, rendering and final visual inspection.
- [OpenAI report-to-PDF workflow](https://github.com/openai/plugins/blob/main/plugins/data-analytics/skills/build-report/report-to-pdf/SKILL.md) — styled report export, selectable text and source data.
- [AAPOR best practices](https://aapor.org/standards-and-ethics/best-practices/) and [ethics](https://aapor.org/standards-and-ethics/) — sampling, neutral measurement, pretesting, disclosure and limitations.
- [CareerOneStop formatting](https://cloudfront.careeronestop.org/JobSearch/Resumes/ResumeGuide/formatting.aspx) and [work experience](https://cloudfront.careeronestop.org/JobSearch/Resumes/ResumeGuide/work-experience.aspx) — conventional headings, readable format and relevant evidence.
- [Western Cape Government CV guide](https://www.westerncape.gov.za/how-create-cv) — tailoring an application to the job. Verify current employer requirements; avoid unnecessary sensitive identifiers even if general older CV templates suggest them.
- [South African POPIA](https://www.dffe.gov.za/sites/default/files/legislations/popia04of2013_vol581no37067.pdf) — purpose-specific, proportionate personal-data processing; seek responsible privacy guidance where required.
