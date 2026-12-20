# Conventions — AI Daily Intelligence strategic model

## Property-keys

- document
- owner
- status
- approved
- version
- effective_date
- review_date
- derived_from
- related
- rationale

- `document`: repository-relative canonical Markdown path for the element or relationship.
- `owner`: accountable person or role.
- `status`: proposed | approved | deprecated.
- `approved`: yes | no.
- `version`: semantic version of the canonical document.
- `effective_date`: YYYY-MM-DD.
- `review_date`: YYYY-MM-DD.
- `derived_from`: one or more repository-relative canonical document paths that govern this element (Mission/Vision, Goal, Driver, Principle).
- `related`: one or more repository-relative canonical document paths of related elements or relationships.
- `rationale`: relationship rationale (stored in the relationship document; not duplicated in element properties).

Element types are native ArchiMate 3.2 Motivation types only: Stakeholder, Driver, Assessment, Goal, Outcome, Principle, Requirement, Constraint, Meaning, Value. Strategy elements are added only where justified. Mission and Vision are Markdown-only strategic documents and are not element types.

Generated views under `views/` are derived artifacts; they are never independent sources of truth.
