# Operating Model (Reference)

## Ownership model

### ML Platform Team owns

- Shared platform services and tooling
- Deployment/release standards
- Runtime templates and environment baselines
- Platform observability and incident coordination

### Product / Applied ML Teams own

- Model logic and feature logic
- Business KPI definitions and acceptance criteria
- Service-level behavior within agreed runtime constraints
- On-call participation for model-specific incidents (where applicable)

## RFC workflow (lightweight)

Use an RFC for changes that impact one or more teams:

- New shared service or platform dependency
- Breaking change to environment/feature/release contract
- Changes to deployment topology or runtime classes
- SLO changes or operational ownership changes

Recommended sections:

- Context / problem
- Constraints
- Proposed change
- Rollout plan
- Risks and rollback plan
- Owner and review group

## Release governance

Every model/pipeline release should have:

- Versioned artifact identifier
- Versioned config / deployment manifest
- Policy evaluation result (pass/fail by gate)
- Owner and timestamp
- Rollback reference

## Incident handling expectations

- Platform incidents are triaged by platform on-call
- Impacted teams are notified via a defined escalation path
- First update within a target response window (e.g. 15 minutes)
- Post-incident review captures root cause, contributing factors, and prevention actions

## Metrics the platform team should track

- Lead time to production for ML releases
- Change failure rate for platform and pipeline releases
- Mean time to recovery (MTTR)
- Pipeline success rate / schedule adherence
- Compute cost efficiency and quota saturation
- Release-gate failure distribution (quality / latency / cost / drift)
