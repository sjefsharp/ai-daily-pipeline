## Summary
<!-- 1-3 short bullets: what changed, why, and what the reviewer should pay attention to.
     Describe the purpose, affected users or systems, and important changes
     so a human who has not read the code understands this PR. -->
-

## Changes
### Functional
-

### Technical
-

## Diagram
<!-- Focused before/after or decision path. Use a Mermaid flowchart for
     validation logic, component diagrams for architecture, or a text/table
     for documentation. Avoid generic placeholder diagrams; show the actual
     change. If no visual adds value, state why and use a concise table. -->
```mermaid
flowchart LR
  Before[Before] --> After[After]
```

## Impact
- Users:
- Operations:
- Data/API:

## Risk of failure
<!-- Structured risk contract. Use the qualitative risk methodology defined
     below. Keep likelihood, impact, damage and residual risk distinct.
     Do not invent percentages or claim precision without data. -->

### Risk classification
- **Classification:** <!-- Low | Medium | High -->
- **Rationale:** <!-- Why this classification, tied to the scales below -->

### Likelihood
- **Scale:** <!-- Low | Medium | High -->
- **Basis:** <!-- Evidence or reasoning, not a guess -->

### Impact severity
- **Scale:** <!-- Low | Medium | High -->
- **Basis:** <!-- Evidence or reasoning -->

### Concrete potential damage
- **If this fails:** <!-- Specific, concrete damage (not "could break things") -->

### Mitigations
- <!-- Concrete mitigations already applied or required -->

### Residual risk and uncertainty
- **Residual:** <!-- Remaining risk after mitigations -->
- **Uncertainty:** <!-- What is unknown or could change the rating -->

### Confidence and evidence
- **Confidence:** <!-- Low | Medium | High -->
- **Evidence:** <!-- Tests, logs, or analysis supporting the rating -->

### Related issues and closing references
- Issues: <!-- Related issue numbers, or "none" -->
- Closes: <!-- Issue numbers this PR closes, or "none" -->

### Validation results
- <!-- Concrete validation: commands run, results, CI checks -->

### Applicable visual evidence
- <!-- Screenshots, before/after, or "not applicable: <reason>" -->

## Possible damage
- If this fails:

## Validation
- [ ] The PR title and commits follow Conventional Commits.
- [ ] The PR title includes an allowed gitmoji.
- [ ] `pnpm install --frozen-lockfile` passes.
- [ ] `--last` and `--range` pass on valid history.
- [ ] Invalid gitmoji and non-conforming commit fail.
- [ ] `repo-hygiene`, `commitlint`, SonarCloud, CodeQL, and GitGuardian checks pass.
- [ ] The PR body has checked checkboxes and a mermaid diagram in its own section.
- [ ] The PR Review Dashboard artifact is published and associated with the verified head SHA.
- [ ] Any repository-specific cleanup is complete, if applicable.

---

## Risk methodology (reference)

This project uses a qualitative risk methodology. Start with qualitative scales
(Low / Medium / High) unless credible quantitative evidence exists. Do not
invent percentages or claim precision without data.

- **Likelihood:** probability the failure occurs (Low / Medium / High).
- **Impact severity:** consequence if the failure occurs (Low / Medium / High).
- **Risk classification:** derived from likelihood × impact (e.g. High likelihood
  + High impact = High; Low + Low = Low; mixed = Medium unless evidence says otherwise).
- **Concrete potential damage:** specific harm (data loss, downtime, security),
  not vague wording.
- **Mitigations:** concrete steps that reduce likelihood or impact.
- **Residual risk:** what remains after mitigations.
- **Uncertainty:** what is unknown and could change the rating.
- **Confidence and evidence:** how confident the rating is and what supports it.

Keep likelihood, impact, damage and residual risk distinct. Use a single source
for structured risk data and render the human summary and artifact consistently
from it where practical.