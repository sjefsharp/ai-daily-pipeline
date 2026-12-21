# MADR/ADR template

Copy this template into a new `ADR-{number}: {short title}` file. Replace every placeholder. Keep the MADR sections and do not delete rejected options or consequences.

```markdown
# ADR-{number}: {short title}

- Status: proposed | accepted | rejected | deprecated | superseded by ADR-{number}
- Date: YYYY-MM-DD
- Decision-makers: {names/roles}
- Consulted: {names/roles}
- Informed: {names/roles}
- Type: {pattern/tactic vs technology; viewpoint}
- Tags: {tags}

## Context and Problem Statement

Describe the context and problem. Make the scope explicit, including the Business/Application model elements, requirements, constraints, hardware, and boundary.

## Decision Drivers

- {driver 1, e.g. a requirement, constraint, quality, or force}
- {driver 2}

## Considered Options

- {option 1}
- {option 2}
- {option 3}

## Decision Outcome

Chosen option: "{option}", because {justification tied to the decision drivers and evidence}. Rejected options: "{option}" because {reason}; "{option}" because {reason}.

### Consequences

- Good, because {positive consequence}
- Bad or risky, because {negative consequence or cost}
- Neutral, because {non-obvious consequence}

### Confirmation

Describe how compliance is confirmed: automated checks, benchmarks, review, live checks, or a fitness function.

## Pros and Cons of the Options

### {option 1}

| Pros | Cons |
|---|---|
| {advantage} | {disadvantage} |

### {option 2}

| Pros | Cons |
|---|---|
| {advantage} | {disadvantage} |

## More Information

Links, source versions, benchmarks, and follow-up actions.
```