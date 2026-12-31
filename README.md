<p align="center"><img src="assets/banner.svg" alt="Prompt Vault" width="100%"></p>

# Prompt Vault

> Version, diff, tag, and search prompts in a private local SQLite vault.

[![CI](https://github.com/zchstime/prompt-vault/actions/workflows/ci.yml/badge.svg)](https://github.com/zchstime/prompt-vault/actions/workflows/ci.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB)](pyproject.toml)
[![Zero dependencies](https://img.shields.io/badge/runtime_dependencies-0-16a34a)](pyproject.toml)
[![MIT](https://img.shields.io/badge/license-MIT-f59e0b)](LICENSE)

Prompt Vault is a focused, privacy-friendly command-line tool that solves one recurring problem without an account, API key, or opaque cloud workflow. The core is intentionally small enough to audit and useful enough to run immediately.

## Why this exists

Version, diff, tag, and search prompts in a private local SQLite vault. Most tools in this category either upload sensitive inputs or hide simple logic behind a subscription. This project keeps the workflow local, the output portable, and every decision explainable.

## Highlights

- Immutable prompt versions
- Unified diffs between revisions
- SQLite full-text search
- Tags and reusable variables
- Plain-text export with no lock-in
- Python standard library only at runtime

## Quick start

```bash
git clone https://github.com/zchstime/prompt-vault.git
cd prompt-vault
python -m pip install -e .

prompt-vault --db vault.db save summarize --file examples/prompt.txt --tags writing
```

Try the safe synthetic data under [`examples/`](examples/) or run `prompt-vault --help` for every option.

## Export prompt history

Export all versions of one prompt by its exact name, or omit the name to
export every version in the vault:

```text
prompt-vault --db vault.db export summarize > summarize.json
prompt-vault --db vault.db export > all-prompts.json
```

The command opens an existing vault read-only. It writes a JSON array to
standard output in ascending version ID order. Each record includes `id`,
`name`, `body`, `tags`, and `created`. An empty vault or an unmatched name
produces `[]`. The export contains the full prompt text, so keep it private.

## How it works

```text
local input → deterministic analysis → evidence-rich report → portable output
```

The default path performs no network requests. Rules live in ordinary Python and reports point back to the evidence that triggered them, making the tool easy to understand, fork, and improve.

## Who it is for

- People who want a useful result in under a minute
- Developers adding a lightweight quality gate to CI
- Privacy-conscious users who prefer inspectable local tools
- Contributors looking for a compact, approachable Python project

## Test

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

CI tests Python 3.11, 3.12, and 3.13. The repository includes synthetic fixtures so contributors can reproduce behavior without private data.

## Privacy and limitations

Inputs stay on your machine in the default workflow. Generated reports can still contain excerpts from source files, so review them before sharing. Heuristics favor transparent, conservative results over pretending to be infallible.

## Roadmap

- More import and export formats
- A documented rule/plugin interface
- Optional local-model enrichment behind an explicit flag
- Community fixtures for additional real-world edge cases

Have an idea that would make this part of your daily workflow? Open a feature request. If the project saves you time, **star it so you can find it again**.

## Community

Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a change. By participating, you agree to [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Security issues belong in the private process described by [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE) © 2026 zchstime
