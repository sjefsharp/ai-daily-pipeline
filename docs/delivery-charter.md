# AI Daily Intelligence Delivery Charter

## Purpose

This charter defines a small, repeatable path from an editorial brief to a published newsletter edition. It uses agentic stages, but only where judgment is needed; the order and the gates do the rest. You should be able to inspect the path as you go: the brief, the decisions, the build, the checks, the review, the packaging, the publication, and the live result.

The edition is the product. A website, an audio feed, or another channel is how it reaches people, not what it is. The larger goal is to reuse the path for a different publication or product. A different idea is a new project, not another edition of the same content. The core pipeline has to work across products. Domain rules, source policies, style, and audience go in a workflow profile.

## Scope

This slice covers:

- A short editorial brief and its acceptance criteria.
- Requirements, an editorial plan, a publication architecture note, an edition design note, and a work breakdown.
- A minimal readable newsletter edition.
- An internal technical audit for the edition.
- Deterministic checks and a separate review.
- Preview publication, live release, live verification, and rollback.
- A run record with stage results and gate outcomes.

This slice does not cover:

- Integrating with an existing control plane or another organization's system, unless you ask for it.
- The full AI Daily Intelligence operational contract beyond the first slice.
- The spoken narrative on the first pass.
- A native iOS or Android app on the first pass.
- Autonomous changes to schedules, credentials, or other systems.
- Claiming publication without a live check.

A thin runner is enough for the first slice. Connecting to an existing control plane is a separate step later. The goal is to prove the stage and gate contract with the smallest runner that can do the job.

## First product

The first product is one AI Daily Intelligence edition, limited to the readable publication and the internal audit. The spoken narrative can come next. If you pick a different first publication, replace this section before you start.

The newsletter's source rings, language rules, and editorial gates are a workflow profile, not the core pipeline. Later, the core pipeline should take a mobile app brief using the same stage structure and a different profile.

## Pipeline stages

1. Intake. Turn the idea into a brief: audience, purpose, channel, constraints, success criteria, risks, and non-goals. Output: a brief and acceptance criteria for the project.
2. Specification. Turn the brief into requirements. Separate product requirements from delivery requirements. Output: testable requirements and a definition of done.
3. Architecture and design. Describe the structure, the delivery target, the data or content model, the build path, and the user experience. Output: an architecture note and a design note with trade-offs.
4. Work breakdown. Split the work into scoped deliverables that can be estimated, assigned, and verified. Output: work packages with inputs, outputs, dependencies, and checks.
5. Implementation. Build the minimum viable product in an isolated workspace. Output: working software and a build report.
6. Verification and validation. Run deterministic checks for build, tests, links, structure, and accessibility basics. Then run a separate review for meaning, correctness, and risk. Output: gate results with pass, fail, unverified, or not assessable.
7. Release. Deploy to a preview, verify the preview, then deploy to the live target. Output: a deployment record and a live check.
8. Operate. Monitor the live result, record issues, and feed lessons back into the brief, checks, and agent customizations. Output: an operations note and next actions.

## Agent customizations

Use versioned role cards, not one giant prompt. A role card states the goal, inputs, tools, constraints, output schema, done condition, escalation rule, and version.

Suggested roles:

- Intake editor: turns the idea into a brief and acceptance criteria.
- Requirements editor: turns the brief into testable requirements.
- Architect: proposes the delivery structure and trade-offs.
- Designer: proposes the information architecture and user experience.
- Implementer: builds in an isolated workspace.
- Reviewer: checks the result against the spec and the brief, independently of the implementer.
- Release operator: runs the deterministic release checks and records the deployment result.

Not every stage needs a separate agent. Use deterministic code for scheduling, file writes, checks, deployments, and indexing. Use agents where judgment is genuinely ambiguous. A separate reviewer is useful; the same model reviewing its own draft is not independent validation.

The pipeline should support multiple agent runtimes. Hermes is one runtime adapter. The control plane should not hardcode one model or one agent product.

## Delivery targets

Website publication: the readable edition is built as a static or server-rendered page, previewed, published, checked live, and rolled back if needed. A static site or a CMS is a profile setting, not a separate pipeline.

Audio publication: the spoken narrative is a separate output with its own packaging and check. It is not a read-out of the written edition.

Other products: a mobile app is a separate product and project. Start with a progressive web app if the goal is to prove the pipeline on a phone without native store and toolchain overhead. Add native iOS or Android later only when the product needs it. Native delivery adds store accounts, signing, device testing, and platform-specific release rules.

## Gates and evidence

Every stage writes an artifact and a short result. A gate result is one of pass, fail, unverified, or not assessable. Do not infer pass from the absence of an error.

### Publication states

- Preview: a non-live publication target used before release. It is not a published or verified release.
- Generated: the artifact exists. No check or publication claim is implied.
- Validated: the applicable checks passed. Publication is not implied.
- Published: the artifact is available at the live target.
- Verified: a live check confirmed the published result.

Use the strongest term the evidence supports. Do not use a later term as a substitute for an earlier one.

Required evidence for the first milestone:

- The brief and acceptance criteria.
- The requirements, architecture note, design note, and work packages.
- The build log and test results.
- The separate review note.
- The preview and live deployment records.
- The live URL check.
- The run record with stage and gate outcomes.

A known critical defect, or a live URL you could not verify, blocks the claim that the release is complete. Noncritical limitations get disclosed, not hidden.

## First milestone acceptance criteria

- A public or preview publication URL loads one AI Daily Intelligence edition.
- The edition contains at least two items, each with a traceable source or a clear reason why no source applies.
- Deterministic checks pass for build, edition structure, links, and accessibility basics.
- A separate review records no known factual or requirement defect.
- The pipeline run record shows every stage and gate result.
- A previous version can be restored, or the rollback path is documented and tested.
- The result is described accurately as preview, published, or verified, without upgrading one claim into another.

## Operating rules

- Keep the pipeline agent-agnostic and the delivery target adapters separate.
- Keep production credentials out of the repository and out of prompts.
- Keep public content and internal audit separate.
- Make runs idempotent for a fixed project and revision.
- Use a new branch or worktree for changes. Do not alter another branch's state without authorization.
- Work only in this project unless I explicitly tell you to read or use another folder. Do not infer architecture, conventions, or requirements from unrelated projects.
- Record decisions and failures. A failed run is evidence, not a reason to invent a result.
- Ask before changing the pipeline, the schedule, the hosting account, or the product scope.