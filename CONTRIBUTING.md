# Contributing

Thanks for your interest in improving **ml-platform-reference**. This repository
is a sanitized, framework-agnostic reference for ML platform patterns. The goal
is clarity and reusability, not completeness or vendor specificity.

## What belongs here

- Architecture and operating-model documentation that generalizes across stacks.
- Example artifacts (contracts, topologies, checklists) that make a pattern concrete.
- Improvements to clarity, accuracy, and structure of existing material.

## What does not belong here

- Vendor- or employer-specific configuration, names, or secrets.
- Heavy framework code — keep examples small and illustrative.

## Validating examples

Every JSON and YAML example must parse. Before opening a PR:

```bash
python -m pip install pyyaml
python scripts/validate_examples.py
```

CI runs this same check on every push and pull request.

## Pull requests

1. Fork and create a feature branch.
2. Keep changes focused and self-contained.
3. Ensure all example artifacts validate locally.
4. Update `CHANGELOG.md` under the `Unreleased` heading.
