# Product Design Harness

Status: EXPERIMENTAL V1 — usable candidate; design-quality improvement unproven.

## Purpose and activation

Use when the user explicitly requests this Harness or selects it through the repository's design entry. Improve product functions, App experiences, physical concepts and their coherence. The observable outcome is a concrete, reviewable design that addresses the user's task, with unresolved claims exposed. Running a workflow is not that outcome.

Harness organizes decisions, context and quality. Agents own bounded professional outputs. Skills supply reusable methods. Tools execute actions. The main Agent is the design lead and owns the final recommendation; it does not delegate accountability.

Read the target product's current authority, actual state and latest approved visual material first. This repository owns shared methods only. Store product decisions, images, research participants and run artifacts in the product's own authorized location.

## Source and runtime boundary

Open this file, the selected workflow, Skills, role prompts and contracts from one source checkout/revision. Record that revision in the task packet. Do not silently mix this experimental branch with older installed Skills. The current installer copies Skills, not `harnesses/`; V1 is entered through the source checkout or a pinned repository link. New Skills remain independently usable after installation.

Codex and Claude Code can read these documents. Actual subagent creation, context isolation, tools and telemetry must be checked in the current client. Source readability does not certify either client's runtime. If independent dispatch is unavailable, stay in the main thread and label the result self-reviewed; never claim role rotation is independent review.

Keep [task-orchestrator](../../skills/task-orchestrator/SKILL.md) as the sole delegation authority. Use its existing resolver, spawn adapter, context packet and review/contrast mechanisms. No Harness scheduler, second registry, permission system or native-agent configuration is added.

## Design constitution

1. Recover the intended human outcome before accepting a requested feature or conventional product shape. A simpler practice, service or no new feature may win.
2. Explore function, experience and form together where their interaction matters. A visual insight can generate a functional idea; an attractive render cannot establish its value or feasibility.
3. Separate observed facts, owner decisions, preferences, assumptions and unknowns. Synthetic users generate hypotheses, not user-research evidence.
4. Use current product evidence. Record which screenshot, concept image, prototype state and owner decision a proposal follows; report contradictions instead of silently choosing a convenient version.
5. Preserve distinct alternatives when uncertainty warrants them. Independent candidates share a fact packet and remain mutually hidden until sealed. Color variants alone are not competing product concepts.
6. Delete low-value functions and unnecessary effort while preserving comprehension, character, accessibility and useful feedback. Simplicity is not an arbitrary element count.
7. Return defects to their source: value → mechanism → product structure → journey → interaction → expression. Recheck affected downstream decisions after changing an upstream premise.
8. Admit, verify or rebut critique against the artifact and evidence. Do not demand an objection quota, an artificial consensus or cosmetic compliance with every comment.
9. Keep design-generation and independent-review contexts separate. The lead resolves tradeoffs and makes a recommendation; established user decisions remain constraints. Ask only for missing consequential choices or genuinely new authority.
10. Keep the product-design boundary: functional principles, mechanisms, concept feasibility, images and bounded prototypes are allowed. Production software, databases, APIs, implementation algorithms, PCB, detailed CAD, manufacturing and deployment require a separate authorized task.

## Choose the shortest path

| Current question | Load | Smallest useful output |
| --- | --- | --- |
| Core benefit, function, mechanism or product composition | [Functional workflow](workflows/functional.md) | Mechanism and product structure that explain the actual task |
| App information architecture, journey, states or interface direction | [App workflow](workflows/app.md) | Complete requested journey and its screen/state mapping |
| Hardware form, bodily action, physical interaction or soft/hard touchpoints | [Hardware workflow](workflows/hardware.md) | Inspectable form/interaction concept with physical assumptions exposed |
| Cross-domain product | Start at the disputed decision layer; load another workflow only for a specific dependency | One coherent product model, with explicit handoffs |
| Critique only | Selected artifact plus one relevant existing reviewer contract | Evidence-based defects or a supported no-finding result |

A one-control change can remain in the main thread. Use an independent reviewer for a concrete blind spot. Use two sealed generators only when contrasting mechanisms, structures or forms is likely to change the decision. There is no minimum team size and no mandatory research → generate → council sequence.

## Minimum context packet

Use the orchestrator's existing compact packet rather than creating another schema. Put these design facts in its existing fields:

- `goal` and `acceptance_criteria`: who can do what, in which situation, and what observation will settle the question.
- `revision_basis` and `relevant_paths`: method commit; current product authority/build; images with provenance, viewport/state/time when relevant; latest owner decisions. Preserve unknowns and note inaccessible artifacts.
- `confirmed_decisions`, `known_facts`, `open_questions`: distinguish fact, assumption and preference. Identify contradictions and superseded alternatives.
- `non_goals`: product-design scope and the exact stopping artifact. For a prototype, state the design question, permitted simulation and stop point.
- `permissions` and `write_authority`: actual tools and permitted outputs; generators below are read-only even if tools can write. The main Agent saves authorized artifacts.
- `output_contract`: the unmodified canonical ID returned by the selected role resolver (author examples: `product_design` and `industrial_design`; researchers/reviewers keep their own contracts). Put `concept` / `app_experience` mode and requested depth in `goal` or `confirmed_decisions`, and acceptance in its existing field. Do not paste unrelated methods or private history.

Load only the Skill sections needed for the question. Do not invent research or inspect unrelated product repositories to fill a packet.

## Team selection and authority

The canonical definitions are in [roles.toml](../../skills/task-orchestrator/references/roles.toml), [output contracts](../../skills/task-orchestrator/references/output-contracts.toml) and their prompts. This table maps work to them; it is not a second role definition.

| Work | Role or owner | Method selection | Authority boundary |
| --- | --- | --- | --- |
| Scope, synthesis, final recommendation and authorized saving | Main Agent | Selected workflow | Own decisions; surface owner conflicts |
| Primary product/user/context evidence | `researcher` | Targeted source inquiry | Facts/inferences, not design acceptance |
| Function, product concept structure, or complete App design | `product_designer` in `concept` or `app_experience` mode | [product-concept-design](../../skills/product-concept-design/SKILL.md) | Propose a full design; no source writes or final acceptance |
| Form, scale, physical action and soft/hard concept | `industrial_designer` | [industrial-concept-design](../../skills/industrial-concept-design/SKILL.md) | Propose physical concepts; no engineering certification |
| Core promise and subtraction | `product_visionary` | Current proposal and product evidence | Independent value judgment |
| Journey, state, recovery and continuity | `experience_architect` | Current journey and evidence | Review, not the design author |
| Visual language, emotion and expressive restraint | `creative_director` | Actual visual artifacts and product anchors | Review; unseen aesthetics remain unassessed |
| Behavior and emotional effects | `senior_psychologist` | Mechanism, scenario and evidence | Hypotheses and risks, not diagnosis or measured effect |
| Assumptions and counterexamples | `critical_thinker` | Complete candidate artifact | Independent challenge, no forced dissent |
| Experimental validity | `scientist` | Frozen evaluation protocol and raw evidence | Critique causal/quality claims |
| Implemented visual/state fidelity | `design_auditor` | Available rendered evidence; authorized QA Skill | Only claims supported by inspected states |

`principal_system_architect` remains a technical-system role. A nontechnical product structure does not route there by name similarity. Social or other existing expertise is added only for a named decision risk. Existing expert panels remain available, but this Harness adds none.

Distinguish an independent review activity from the orchestrator's specific `independent_review` execution mode. Its current role whitelist remains unchanged. A bounded `experience_architect`, `creative_director` or `design_auditor` review can use `single_sidecar` with a fresh context; do not relabel those roles to evade the existing routing contract.

Use sufficient conceptual reasoning for ambiguous product decisions, visual understanding for image-based judgments and spatial reasoning for industrial concepts. Routine bounded edits need less effort; cross-domain ambiguity or expensive decisions need more. Inspect current runtime capabilities rather than treating historical catalog model names as available models. Prefer intentional inheritance unless an authorized runtime change has a concrete benefit. Report requested settings separately from verified runtime; unknown model/effort/tokens are `null`, not zero.

## Review, revision and stopping

For consequential work, provide the independent reviewer the actual brief, complete artifact and preselected criteria. Withhold the author's preferred winner and self-score; keep the artifact's functional reasoning available. Match criticism to a cited decision or visible artifact. The lead records accepted issues, refuted issues with reasons, unresolved evidence needs and the resulting revision. One objection may expose an upstream false premise; do not keep decorating the downstream screen.

Stop at the requested design artifact once its observed acceptance is met and material unknowns are explicitly bounded. If evidence cannot support a claim, deliver the concept with a specific verification next step instead of calling it validated. A suitable output can be a supported rejection or a simpler proposal; a fixed number of rounds is not a quality gate.

Use [evaluation.md](evaluation.md) for independent assessment and the Focus/App/Dot A/B/C experiment. Functional operation, installation checks and design-quality gains are separate claims.

## V1 hypotheses and deletion rules

The two new generator roles are candidates, not proven optimal staffing. Their distinct contracts address missing author responsibilities; `product_designer` deliberately combines tightly coupled function, product structure and journey work. Keep each dispatch in one explicit mode. Split a role only after repeated evidence shows a specific missed output or conflicting judgment that separation repairs within the same budget. Merge or remove a role/method when ablation shows no useful contribution. Never preserve a role just because its fixture passes.

This Harness is ready for bounded trials, not a claim of superior design. Keep the existing installer and personal installations intact until the actual installation state has been reconciled.
