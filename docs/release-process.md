# ML Release Process (Reference)

## Stages

1. Build
- Package code and dependencies
- Produce versioned artifacts
- Generate metadata (commit SHA, config hash, training dataset reference)

2. Validate
- Unit/integration checks
- Offline evaluation
- Data/feature contract validation
- Security and dependency checks (where applicable)

3. Evaluate release gates
- Apply policy to candidate metrics
- Compare candidate metrics against thresholds and/or baseline
- Record full decision report (including failures)

4. Approve
- Auto-approve for low-risk paths if policy allows
- Manual approval for high-impact changes or policy exceptions

5. Deploy
- Use a versioned deployment manifest
- Prefer staged rollout (shadow/canary/batch subset)
- Monitor service and model quality during rollout window

6. Observe and close
- Confirm health and quality SLOs
- Attach observability links and decision report to release record
- Close rollout with success or rollback decision

## Rollback expectations

- Previous known-good artifact and manifest must be discoverable
- Rollback path is scripted and documented
- Rollback criteria are explicit (latency, error rate, quality degradation, etc.)
