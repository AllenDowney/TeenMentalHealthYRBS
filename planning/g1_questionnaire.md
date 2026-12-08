# Gate G1: the 2023 and 2025 questionnaires

Checked 2026-12-08 for [`plan.md`](plan.md), gate G1. Sources, read as documentation from the pdt-yrbss clone's `data/raw/` (fetched there by its download script):

- 2023 National YRBS Data User's Guide (`2023_National_YRBS_Data_Users_Guide508.txt`)
- 2025 National YRBS Data User's Guide, September 2026 (`2025-YRBS-Data-Users-Guide-Final.txt`)
- YRBS Questionnaire Content 1991–2023 (`YRBS_Questionnaire_Content_1991-2023_508.txt`)

CDC hasn't yet published a 2025 questionnaire content document or a 2025 combined-datasets user's guide (pdt-yrbss `sources.yaml`, checked 2026-12-08). The data user's guide lists every question in order, with its wording, options and CDC's recode, so it serves.

## The outcomes

| Item | 2023 | 2025 | Wording and options | Item before it |
|---|---|---|---|---|
| Sad or hopeless | Q26 | Q26 | same | 2023: Q25, electronic bullying. 2025: **Q25, self-harm (new)** |
| Considered suicide | Q27 | Q27 | same | sadness, both years |
| Made a plan | Q28 | Q28 | same; CDC's QN28 is "A" (yes) | considered, both years |
| Attempted | Q29 | Q29 | same; CDC's QN29 is B–E (one or more times) | plan, both years |
| Poor mental health | Q84 | Q81 | same; CDC's QN81 is D–E (most of the time or always) | the dentist item, both years (Q83, Q80). A new help-seeking item (Q82) comes after it |
| Sex | Q2 | Q2 | same | |

CDC's recode definitions match this repo's hand recodes (pdt-yrbss #1).

## What changed before the mental-health block

- **Race and ethnicity**: two questions in 2023 (Q4 Hispanic or Latino, Q5 race) became one in 2025 (Q4, "race and/or ethnicity", OMB 2024 standards). Every later item moves up by one.
- **Self-harm, new**: Q25 in 2025, "During the past 12 months, how many times did you do something to purposely hurt yourself without wanting to die, such as cutting or burning yourself on purpose?" (0 times to 6 or more). It isn't in CDC's 1991–2023 content document, so this is its first year on the national questionnaire. It sits right after the two bullying items and right before the sadness item. It restores the numbering, so sadness is Q26 in both years.
- Q5–Q24 in 2025 have the same opening wording as 2023's Q6–Q25.

## What this means for the analysis

- The five outcomes compare directly from 2023 to 2025: same wording, options and recodes.
- One context change could matter: in 2025 students answered a question about self-harm just before the sadness question. Question-order effects of this kind are possible, and their direction isn't known in advance. A self-harm question first might make students more willing to report sadness, or less.
- A check from the data: poor mental health (Q81) sits in the same context in both years, far from Q25, after the dentist item. It fell by a similar amount: 28.5% to 23.3% (−5.3 points), against −6.4 for sadness. Girls: −7.5 against −9.2. So the drop isn't confined to items next to the new question.
- Decision: sadness stays in the headline, with the new preceding item named in the post as a caveat. Poor mental health is presented beside it as the measure whose context didn't change.
- The new 2025 items that the MMWR names, counseling or therapy (Q98) and help with emotions (Q82), and binge eating (Q94, "unusually large amount of food ... loss of control"), all come after the five outcomes, so they can't affect them by position.

## Sexual identity

2025 still asks it: Q62, "Which of the following best describes you?" (Q64 in 2023), and the transgender item (Q63; Q65 in 2023). Orange is checking comparability for pdt-yrbss.
