# ADR-010: Audio newsletter and multi-surface delivery

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / delivery
- Tags: audio newsletter, TTS, Pocket TTS, Piper, Dutch, podcast RSS, accessibility, transcript, multi-surface, deferred

## Context and Problem Statement

The newsletter is primarily a readable text/HTML edition, but the owner wants a deferred audio newsletter to be possible in the end. The audio must not be a verbatim read-aloud of the readable text; it needs its own editorial structure, a Dutch voice, a transcript, a distributable audio file, and an RSS/podcast feed. The old CPU must remain usable for development, so any TTS runtime must be small and CPU-friendly, and the pipeline must support a hosted/offline fallback. Audio is a separate surface with separate accessibility, storage, distribution, and rollback paths. The first slice does not generate audio; the architecture must not make it impossible. Audio publication, if enabled, is a separate approved/manual release step, not part of the scheduled task.

## Decision Drivers

- ADIQ-FUNC-009: accessible, standalone, readable plain Dutch, ADHD-friendly.
- ADIQ-FUNC-006: three UTF-8 Markdown products and daily index; audio is an additional product/surface, not a replacement.
- ADIQ-NFR-001: self-contained runnable output; audio generation must be optional and not block text/HTML validation.
- ADIQ-CON-001: no autonomous schedule/system changes; publishing/verification still requires review/change control.
- Open source or free to use; small CPU fit; keep the machine usable for development.
- Audio needs a Dutch voice, transcript, RSS/podcast distribution, and a fallback.

## Considered Options

- Pocket TTS 1.0 with Dutch voice, local/offline; Piper 1.9.1 `nl_NL-alex-medium` fallback; MP3/WAV output; RSS/podcast host.
- A cloud TTS provider with an audio API.
- A voice-cloned/offline neural TTS service with proprietary terms.
- Read the readable text aloud with a simple TTS without a separate editorial script/transcript.
- No audio, only a future note.

## Decision Outcome

Chosen option: "A separate audio newsletter generated from an audio-specific script/fact dossier, using Pocket TTS 1.0 as the Dutch TTS default with Piper 1.9.1 `nl_NL-alex-medium` as the local fallback, MP3/WAV output, a transcript, and an RSS/podcast feed through a free podcast host (RSS.com/AudioRSS/Spotify for Creators as applicable)," because it keeps audio optional and CPU-friendly, supports Dutch, gives a distributable feed, and preserves a local fallback without making cloud TTS or a read-aloud copy the default. Audio is deferred/future and is not delivered in the first slice; publication is a separate approved/manual step, not scheduled-task autonomous.

Rejected options: a cloud-only TTS because it adds a dependency/terms path and availability risk when a local option exists; proprietary voice cloning/service because of license/terms/lock-in; a simple verbatim read-aloud because audio needs its own editorial structure and transcript; no audio because the owner explicitly wants the deferred path to remain possible; a large GPU TTS model because it does not fit the machine and competes with development.

### Audio pipeline

- Input: an audio-specific script/fact dossier derived from the approved edition, with citations and a transcript; do not simply concatenate the readable article.
- TTS: Pocket TTS 1.0 default (100M, CC BY 4.0, Dutch support, small) with Piper 1.9.1 `nl_NL-alex-medium` fallback (GPL-3.0 engine; voice licenses vary). Check the exact voice/model license and runtime version.
- Render: WAV/MP3; normalize loudness/length; validate duration, bitrate, and audio integrity; include a transcript and a player-ready file.
- Distribution: static/object storage or podcast host; RSS feed; submit/subscribe where required; embed a player on the website; record feed/audio URLs and checksums.
- Accessibility: transcript, metadata, playback controls, and a text fallback; do not hide the readable edition behind audio.
- Fallback: if TTS/feed generation fails, text/HTML delivery remains valid; audio status is `UNVERIFIED`/`NOT_ASSESSABLE` until the audio artifact/feed is verified.

### Consequences

- Good: audio remains possible; Dutch support; local/offline options; separate editorial/transcript path; RSS/podcast distribution; text/HTML remains the fallback; CPU-friendly models.
- Bad/risky: TTS quality/pronunciation/license variation; voice/engine licenses; storage/bandwidth/feed terms; audio generation cost/CPU; transcript/accessibility work; podcast platform limits; added build/verification steps. Audio is not first-slice and publication is manual/approved.
- Neutral: audio is deferred but designed; it does not block the first text/HTML edition; website/content may embed the audio feed only after a separate release; GitHub-hosted runners are primary, with self-hosted only as an approved fallback.

### Confirmation

Run a Dutch TTS evaluation (pronunciation, naturalness, length, license), generate a sample audio file, validate the transcript and RSS feed, check playback/player embedding, and test the fallback. Record runtime/model/revision/license and audio checksum. Confirm the scheduled task generates no audio and performs no external publish; any audio generation/publication is a separate approved/manual step. A pass means the audio artifact/feed/player/transcript meet the recorded thresholds and text/HTML delivery remains valid when audio is unavailable. Do not claim audio publication until a live/feed check passes.

## Boundary and traceability

- Scope status: `deferred` for audio delivery/generation; `optional/future` for the audio architecture and RSS path.
- Requirement refs: ADIQ-FUNC-011 (deferred), ADIQ-FUNC-006 (first-slice product set), ADIQ-FUNC-009, ADIQ-NFR-001, ADIQ-CON-001, ADIQ-CON-002.
- Model refs: `Readable and spoken independence` goal, `Readers need accessibility and standalone clarity` driver, `Compose and Gate Edition`, `Daily Edition`, `Reader`, `Technical Audit`, `Audit Service`; the spoken edition is not modeled in the first slice. Full IDs are in the traceability matrix.
- Strategic refs: Goal “Deliver readable and spoken editions independently”; Driver “Readers need accessibility and standalone clarity”; Principle “Evidence before claims”; Principle “Accessible and honest statuses”; Constraint “No scheduled task or system changes”; Constraint “No fabrication or unverified pass”.
- Delivery boundary: first slice text/HTML only; audio architecture/future surface; no audio generation or external publish by the scheduled task.
- Publish boundary: `none for the scheduled task`; any audio generation/publication is a separate approved/manual step.
- Data boundary: no new canonical data; audio artifacts remain separate from Git/SQLite canonical content; optional managed/object storage only when configured.
- Runner boundary: GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception for optional audio jobs.
- Key handling: GitHub Actions secrets/Hermes/`.env` only; no key values in repository, logs, prompts, or generated artifacts.
- Vendor-neutrality: TTS/provider/runner choice is operational, not editorial; story selection remains vendor-neutral.
- Confirmation: Dutch TTS/pronunciation/license check; sample audio/transcript/RSS/player checks; scheduled-task audio/publish negative test; optional runner fallback/failback; separate review.

## Pros and Cons of the Options

### Pocket TTS + Piper fallback + podcast RSS

| Pros | Cons |
|---|---|
| Dutch support; local/offline; small CPU-friendly; RSS/podcast path; fallback | TTS quality/license evaluation; voice/engine license variation; storage/feed terms; transcript/accessibility work |

### Cloud TTS only

| Pros | Cons |
|---|---|
| Quality/availability possible | Dependency/terms/cost; availability/lock-in; less local fallback |

### Proprietary voice cloning/service

| Pros | Cons |
|---|---|
| Natural/voice fit | License/terms/lock-in; data/privacy risk; cost |

### Verbatim read-aloud

| Pros | Cons |
|---|---|
| Simple from existing text | No editorial audio structure; transcript/accessibility still needed; less effective |

### No audio

| Pros | Cons |
|---|---|
| Simpler first slice | Blocks the owner's deferred audio requirement; architecture would need a later redesign |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `docs/delivery-charter.md` for publication/verification rules and the edition/audio surface boundary, and the Business/Application to ADR contract. Related ADRs: ADR-001 (language/runtime), ADR-004 (static delivery/hosting), ADR-005 (inference/model pinning), ADR-008 (GitHub-hosted primary/self-hosted fallback), and ADR-009 (managed data).