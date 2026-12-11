# App experience workflow

Read [HARNESS.md](../HARNESS.md) once. Use [product-concept-design](../../../skills/product-concept-design/SKILL.md) in `app_experience` mode for the missing whole-journey author responsibility. A delegated author uses `product_designer` / `product_design`; `experience_architect` remains an independent reviewer.

## Entry and source state

Read current product decisions, the actual App or Web journey when accessible, and the latest approved screenshots/concepts. Identify build or revision, viewport, state and visual provenance. If live access is unavailable, distinguish document intent from observed behavior; do not claim to have inspected the current App. Limit work to the requested journey and its consequential exceptions.

## Whole-journey output

Apply the Skill's [App experience method](../../../skills/product-concept-design/references/app-experience.md). Produce information architecture, core journey, relevant error/interruption/resumption paths, state-to-screen mapping, representative content, and visual direction. Make product structure and navigation serve the task. Three attractive home screens are not an end-to-end design.

## Reuse existing methods at explicit stopping points

Existing explicit-only triggers remain authoritative. Selecting this Harness is not permission to activate every workflow. When the user has requested the relevant work, use these existing design stages; otherwise finish the scoped journey with the product-concept method.

| Need and eligible method | Reused stage | Stop in a design-only task |
| --- | --- | --- |
| Existing-screen redesign: [app-design-pipeline](../../../skills/app-design-pipeline/SKILL.md) | Steps 1–5: brief, current journey, visual alternatives, selection, target | Deliver selected targets and interaction notes before step 6 client implementation |
| New-interface drafting: [ui-draft-pipeline](../../../skills/ui-draft-pipeline/SKILL.md) | Steps 1–3: brief, semantic design, critique | Deliver design specification and requested visual artifacts before step 4 implementation |
| Compare existing render or prototype with approved target: [screen-motion-qa](../../../skills/screen-motion-qa/SKILL.md) | Relevant state/viewport evidence review | Report observed defects and missing states; do not open a development task |
| Operationalize an aesthetic/behavioral claim: [falsifiable-design-loop](../../../skills/falsifiable-design-loop/SKILL.md) | Relevant acceptance/counterexample work | Deliver falsifiers and evidence limits for this design question |

Respect narrower user instructions even when a source Skill's full workflow includes building. Do not copy its detailed styling recipes into this Harness. A small interactive prototype may be created when it is within the requested design scope, has an explicit learning question and uses only simulated local state. Record what it cannot establish. Production integration, service connections and deployment are separate work.

## Acceptance and review

The intended user can understand the entry, complete the core task and recover from each material interrupted/failed state in the design or prototype. Screens have a purpose, dominant action, truthful content and a clear relationship to their state. Navigation, visual hierarchy, emotional character and relevant accessible alternatives remain coherent across the journey.

Use `experience_architect` for journey/recovery defects and `creative_director` for actual visual coherence when these independent views are worth their cost. If no visual artifacts have been inspected, aesthetic quality is unassessed. `design_auditor` is for available rendered evidence, not certification of unseen designs.

Deliver the requested journey, screen/state artifacts, decisions and remaining validation. Stop there. Return a weak core mechanism to [functional design](functional.md) rather than compensating with more screens.
