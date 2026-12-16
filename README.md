# LangBridge Test

An early-stage, offline-first, provider-independent toolkit for **recorded-output** regression checks in multilingual AI applications.

**Project status:** Prototype v0.1. No independently verified adoption or language-accuracy benchmark is claimed.

## Requirements and quick start

Python 3.11 or newer. No paid AI API or account required.

```bash
python -m langbridge.cli fixtures/synthetic_examples.json --report report.json
python -m unittest discover -s tests -v
```

Optional editable installation: `pip install -e .`, then use the `langbridge` command.

## Supported assertions

- `contains`: exact substring exists in recorded output.
- `not_contains`: exact substring is absent.
- `exact`: recorded output matches an expected string.
- `nfc`: recorded output is Unicode NFC normalized.
- `json_keys`: recorded output is a JSON object with specified keys.

Fixtures are JSON arrays containing `id`, `language`, `input`, `output`, and `checks`. The tool checks **provided recorded outputs**, not live model responses.

## Important limitations

The 25 included fixtures are synthetic and **unreviewed**. Their successful execution validates only the deterministic test runner, **not** multilingual model understanding, translation quality, language identification, or cultural accuracy. Review by proficient speakers is needed before publishing language-specific benchmarks.

Do not commit personal data, access tokens, or private conversations in fixtures.

## Roadmap

1. Gather independent developer feedback.
2. Add stronger fixture-schema validation and diagnostics.
3. Recruit qualified language reviewers for original, consented examples.
4. Build optional provider-neutral model adapters and CI integrations.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## License

Apache License 2.0; see [LICENSE](LICENSE).
