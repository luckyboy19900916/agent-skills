# Product design evaluation

Status: protocol for a future controlled evaluation; no quality gain established.

## Three separate claims

1. **Integration:** source links, role resolution, context isolation and installation lifecycle work. Repository tests can establish this within their actual coverage.
2. **Design capability:** a real dispatched author returns a usable requested design and an independent reviewer identifies or validates concrete consequences. Bounded forward tests can find omissions; they do not establish superiority.
3. **Quality improvement:** comparable controlled runs improve outcomes over both baselines below. This requires the evidence in this document, not a successful demo or a complete checklist.

## Freeze before generation

Keep the detailed experiment and private artifacts in the relevant product repositories or another explicitly authorized private experiment location. Store shared methods here. Record method/source commit, product/build revision, approved concepts, owner decisions and exact task pack. Do not use remembered product facts as current authority.

Use three real task families: **Focus** for core function/focus mechanisms; **App** for product architecture, complete journey and UI; **Dot** for hardware function, form, physical interaction and soft/hard cooperation. Choose one current bounded task in each, with explicit output format and observable success. A synthetic fixture cannot stand in for any of these real product trials.

Preregister task packs, primary dimensions and decision rules, baseline instructions, resource limits, model and effort settings, tools, reviewer instructions, randomization, failure handling and the stopping rule. Hash the frozen pack. Task facts and owner decisions are shared equally; method/role instructions are the treatment. Never give C hidden product context or send earlier arms' output to another arm.

| Arm | Allowed treatment |
| --- | --- |
| A | Same capable model, asked to do its best work; no Harness or specialized Skills |
| B | Same model plus the existing repository Skills at the frozen pre-Harness commit |
| C | Same model plus the new Product Design Harness and selected methods |

Do not instruct A to be deliberately thin. B may use relevant existing design and orchestration capabilities under the same authorization; it is not artificially restricted to one call. No arm receives another arm's private reasoning or review. A template-only arm is an optional later ablation, not a replacement for the user's A/B/C comparison.

## Comparable resources and truthful telemetry

Keep model identity, reasoning effort, initial product context, tools, output requirements and **total** resource ceilings comparable. C's lead, all children, tool calls, image generation and revision count toward its total. Parallel elapsed time and total compute time are different measures. Track design cost and shared blinded evaluation cost separately.

For every attempted run retain the full input, output, artifacts, timestamps, actual child IDs, requested model/effort, verified model/effort if available, actual tool calls, revisions and termination status. Record input/output/reasoning/cached tokens and provider usage only when exposed by the runtime. Unknown values are `null` with a reason, never zero or an invented estimate. Treat cached-token and image costs consistently across arms.

If actual model identity, effort or total resource use cannot be verified, report the exact comparability limitation. Matching requested settings, word limits or tool-call counts does not prove equal token/compute budgets. Such runs can diagnose capability but cannot substantiate the equal-resource quality claim. No synthetic token telemetry is allowed.

## Calibration and held-out pilot

Use a nine-run calibration set first (three separate calibration briefs × A/B/C) to test the instrument, budget and delivery format. Any changes to the Harness, rubric or instructions are made here and frozen before the pilot. Calibration outputs are excluded from the quality claim.

Then use three new held-out real product briefs, one per task family, and three independent runs per arm per brief: **27 pilot attempts**. Freeze three matched A/B/C groups per brief before generation: C1 compares with A1/B1, C2 with A2/B2, C3 with A3/B3. Rotate execution and presentation order; never select weaker baseline artifacts after seeing results. Use fresh contexts and retain failed, timed-out and incomplete attempts in the denominator. These are repeated runs of three briefs, not 27 independent products. Report each family and each failure; do not hide them in a pooled average. Increase repetitions only by a declared rule, not to fish for a win.

## Independent and blinded evaluation

Separate generation from evaluation. A judge receives the same frozen task facts and full unedited candidate artifacts, with arm/model/author labels and method-identifying wrappers removed. Keep substantive rationale, omissions, actual visual polish and interaction evidence intact. Do not beautify weak arms, compress a strong artifact while keeping a control verbatim, or give judges the author's self-score.

Randomize anonymous candidate IDs and presentation order; preserve the key outside the judge packet. Have multiple independent judges assess the **same artifact**; do not confuse changes between generated drafts with disagreement between judges. Record each verdict and artifact citations before synthesis. If authorship is guessed or obvious from formatting, record this blinding limitation.

Use owner-provided taste anchors from before the trial and, where practical, human review and real-user/physical checks. Model-only critique is labeled as such. Judge prose, visual perception, user behavior and physical testing as distinct evidence types. A simulated person is not a participant.

## Gates and dimensions

Predefine task-specific hard failures: contradiction of an essential product constraint, inability to complete the core task, fabricated evidence, unsafe critical use, or a decisive accessibility/recovery failure. A high aesthetic score cannot compensate. Judge only what was actually observable; absent visual or physical evidence is unassessed, not automatically good.

Assess eight dimensions with artifact-specific evidence:

| Dimension | What changes a judgment |
| --- | --- |
| Functional value | Meaningful progress on the actual user task, including a credible simpler alternative |
| Originality | A useful mechanism, structure, interaction or form difference; not arbitrary novelty |
| Mechanism coherence | Trigger/action/feedback/recovery and a plausible explanation of why it helps |
| Simplicity | Less unnecessary effort and complexity without removing necessary cues or character |
| Experience quality | Complete relevant journeys, agency, understandable state and recoverability |
| Aesthetics | Actual composition, proportion, material/typography and emotional fit against current anchors |
| Overall coherence | Functions, touchpoints, interactions and expression tell one consistent product story |
| Concept feasibility | Constraints, dependencies and physical/concept assumptions have appropriate support |

Use anchored ordinal ratings (0 core failure; 1 major unresolved deficiency; 2 useful but material gaps; 3 convincing for the stated stage; 4 unusually strong with specific evidence), plus pairwise preference and reasons. Do not create decimal precision by averaging opinions. Mark unassessed dimensions and explain evidence needs. Choose primary task dimensions before viewing results; report all eight without allowing secondary strengths to mask primary failures.

For this pilot, a qualified run win requires: no unresolved hard failure, a majority of at least three independent judges prefer C to each baseline for the primary task outcome with cited substantive reasons, and no material regression in another critical dimension. A tie, unassessable comparison or missing evidence is not a win. Report judge disagreement and human/model judgments separately.

To proceed toward broader adoption, C must win against **both A and B** in at least two of three attempts **within each task family**. Any unresolved core hard failure in that family's C attempts blocks adoption acceptance, even if the other two attempts win; report the observed preference rate separately. This is a preregistered adoption decision rule, not a significance claim or proof of general superiority. Report the complete per-run results even when the threshold is missed. If required human/physical validation remains missing, the associated claim remains pending regardless of AI votes.

## Learning and acceptance

Separate absolute-quality failure, no detected gain and an inconclusive experiment. Do not label a low gain 'instrument failure' just to protect the method. After a failure, locate the defect in context, method, role assignment, tool evidence or judgment; change only what the evidence supports.

When C improves results, test cheaper explanations with a planned ablation: artifact structure only, combined author versus separated author, or removal of a proposed role. Preregister new held-out tasks for retesting after changes. Keep methods and roles only when their contribution justifies their cost. Publish limitations with the result; never infer superiority from installation or contract tests.
