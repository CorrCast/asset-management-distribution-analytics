# Where should the next 1,000 emails go?

**Asset management distribution · Sales analytics · Joseph McDonald**

Follow-ups used **40.7% of sends** and generated **27.6% of replies**. Moving 1,000 sends to first touches would produce about two additional replies if historical rates held. A single qualified follow-up could easily change that decision.

**Recommendation — audit the 29 replies before changing the cadence.** Apollo recorded zero interested emails. That leaves two questions for sales leadership. Did the outreach reach the right buyers? Did the team capture positive conversations in the CRM?

[Run the Python model](model.py) with `python model.py` • Standard library only • Fixed seed • Aggregate inputs included

## What the campaigns show

| Sequence step | Emails sent | Opens¹ | Replies | Replies / 1,000 sent | Interested |
|:--|--:|--:|--:|--:|--:|
| 1 | 4,488 | 1,547 | 21 | 4.68 | 0 |
| 2 | 1,927 | 710 | 5 | 2.59 | 0 |
| 3 | 864 | 299 | 2 | 2.31 | 0 |
| 4 | 244 | 116 | 1 | 4.10 | 0 |
| 5 | 45 | 24 | 0 | 0.00 | 0 |
| **Total** | **7,568** | **2,696** | **29** | **3.83** | **0** |

¹ Apollo Sequences → Analytics → Sequence Step Success Rates, all-time snapshot, December 2026. Opens include bots. Step 5 illustrates the risk of optimizing opens — 24 of 45 emails registered an open and none received a reply. Campaign objectives vary, including financing outreach. The aggregate cannot establish an investor conversion rate. Counts represent email events and may include repeated contacts.

## How much confidence should sales put in the gap?

| Group | Replies / sends | Replies per 1,000 | 95% Wilson interval per 1,000 |
|:--|--:|--:|--:|
| First touch | 21 / 4,488 | 4.68 | 3.06–7.14 |
| Follow-ups | 8 / 3,080 | 2.60 | 1.32–5.12 |

The model pools counts before dividing. For each group it updates a Beta(0.5, 0.5) prior with replies and non-replies. In 50,000 paired draws, the first-touch rate exceeds the follow-up rate **92.9%** of the time. The central 95% range for the difference spans **−0.73 to +4.78 replies per 1,000**. Two alternate priors give 92.0% and 92.8%.

These are descriptive estimates under independent email trials. Repeated contacts can make the intervals too narrow. Later steps disproportionately reach earlier nonresponders, and sequences differ in length. A higher first-touch rate cannot establish what would happen if follow-ups stopped.

## From email activity to allocator meetings

**Proposed extension.** Only Apollo aggregates are observed here. The following design specifies the joins and decisions for a production implementation.

| Source | Join and quality control | Sales decision |
|:--|:--|:--|
| Apollo events | Deduplicate message IDs, map contacts to CRM accounts, separate investor and financing mandates | Which replies need review? |
| CRM | Link held meetings and opportunities by account and strategy. Count each firm once per trial | Which outreach generated a qualified meeting? |
| External allocator research | Match approved provider IDs or reviewed legal names. Use mandate, ticket range and strategy appetite as of send date | Which firms fit the product? |

**AI pilot.** Have a salesperson label all 29 replies as qualified interest, referral, objection, opt-out, automatic response or unclear. Compare a classifier against those labels, review every disagreement and route opt-outs immediately to suppression. Keep raw messages private. Validate on a fresh batch before automation. Track missed positives and precision by class.

**Field test.** Within eligible investor accounts, stratify by channel and mandate fit. Randomize firms to the existing cadence or a first email plus one personalized follow-up. Keep all contacts at a firm together. Define qualification in advance as a held meeting with an investment decision-maker whose mandate and ticket range fit the fund.

Measure qualified meetings within 30 days per 100 assigned firms, including nonresponders. Track staff hours, opt-outs and bounces. Establish the baseline and minimum worthwhile lift before sizing the test. Adopt the shorter cadence only if meeting yield meets a prespecified noninferiority margin and staff time falls. Follow opportunities through diligence and funded assets separately.
