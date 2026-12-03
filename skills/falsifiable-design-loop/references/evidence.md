# Empirical Evidence

## Cross-Model Adversarial Visual + Source + Telemetry Audit Loop (2026-12-02, X28 Mastercraft)

Across 6 independently audited interactive builds (`D01`, `D07`, `D10`, `D14`, `D08/D13`, `D05`), **100% of Round 1 candidates passed 100% of builder-authored unit/physics suites** (`28/28`, `20/20`, `59,865+`, `88,689+`, `7/7`, `18/18` assertions) and builder self-screenshots — yet **100% (`6/6`) were rejected `VERDICT: REVISE`** on Round 1 by an independent read-only cross-model reviewer inspecting 3-panel same-viewport comparisons (`Original | Previous Build | New Candidate`), secondary states, source files, and headless Chrome 4× CPU telemetry.

### Representative Self-Grading Blind Spots Caught Only by Cross-Model Visual + Source Critique

| Build & Round | What Builder Tests Passed | Real Defect Caught by Cross-Model Audit | Closure Verified |
| --- | --- | --- | --- |
| `D07` R1 / R2 | `28/28` logic tests, `concealed=true`, `horizontalOverflow=false` | Far bird silhouette still obvious despite `baseDeg < 12`; mid-unfold `46.8°` collapsed edge-on into a thin stick; R2 portrait clipped lighthouse off left edge; `angle25` file actually captured `4.61°` | R3 `VERDICT: PASS` (desktop `60.0 fps`, mobile 4× `58.7 fps`, `>= 21 px` 3D landmark margins) |
| `D14` R1 / R2 / R3 | `88,689` physics assertions, `"unmistakable"` diff check, `>= 44 px` controls | R1 mirrored wallpaper fill & `29 fps` CPU decision textures (`58%` main thread); R2 `cover` cropped to `26%` width & `Space` hijacked focused buttons; R3 outer portrait matte bypassed horizontal-drag guard | Full clean `PASS` (`0` residuals; isolated 4× mobile `57.5 fps`, `p95/p99 16.8 ms`) |
| `D01` R1 / R2 | `59,865` → `60,684` assertions, `.quiet` class present | R1 mobile puddle collapsed to `1.66:1` raised dome & dry-click hid onboarding hint; R2 `1.8 s` fade transition left ghosted prompt in frozen underwater capture masked by `.quiet` assertion | R3 `VERDICT: PASS` (`3.24:1` portrait puddle, dry-click preserves whisper, `t=0 ms` hard-hide, isolated 4× mobile locked `60.0 fps`, `p99 16.8 ms`, `0` dropped) |
| `D10` R1 / R2 | `20/20` exhaustive solver PASS, `>= 44 px` controls | R1 microscopic `26%`-height mobile battlefield (`4.3 px` text), phantom 4th-tower preview (`+41` road segments), obstructing popover; R2 defeat heuristic recommended a losing swap (`0/5`) despite winning 1-swap existing, and contribution bar used unexplained `marks × 32` multiplier | R3 `VERDICT: PASS` (`24/24` solver PASS: `170/170` verified 1-swap wins, exact `3,900.8` conserved damage `diff = 0.0000`, `60.0 fps` desktop & 4× mobile) |
| `D08/D13` R1 / R2 | `7/7` logic tests, nominal `>= 44 px` controls | Short landscape `844×390` title hit lighthouse & panel sliced caption; negative margin caused `7 px` overlap between chapter buttons and slider; `#still` toggle only called `setStill(true)` | R3 `VERDICT: PASS` across 5 viewports (`@media (max-height: 520px)`, `0 px` overlap, reversible `aria-pressed` toggle, `60.0 fps` desktop & 4× mobile) |
| `D05` R1 / R3 | `18/18` logic tests, `60.0 fps` desktop & 4× mobile | Short landscape `844×390` bottom lantern buried under `.control-pill` (`76×50.2 px` overlap); arrow keys unmapped; hover-only inactive labels; GLSL `smoothstep` reversed-edge UB & Canvas2D fallback mismatch | R4 `VERDICT: PASS` (portable GLSL ES 3.00 `smoothstep`, verified forced-Canvas2D parity, `0 px` landscape overlap, `60.0 fps` desktop & 4× mobile) |

All **11/11** playable Wave 1 + Wave 2 builds (`D01`, `D02`, `D03`, `D04/D06/D15`, `D05`, `D07`, `D08/D13`, `D09`, `D10`, `D12`, `D14`) converged to 0-residual `VERDICT: PASS` via this loop.

### Honest Unproven Boundaries

- Cross-model visual and source review catches structural, geometric, framing, and causal bugs far earlier than unit tests alone, but **never substitutes for unprimed human blind testing**, real physical-device sustained thermal performance, subjective audio listening, or manual assistive-technology (VoiceOver / OS Reduce Motion) verification.

Full dated trial records live in `docs/research/2026-12-02-x28-mastercraft-distillation.md` (not installed with the Skill).
