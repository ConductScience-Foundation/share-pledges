# Contributing a Repository Pledge

## Overview

Adding your repository to the SHARE Score framework is a self-service process. You create a JSON file that maps your repository's metadata fields to universal SHARE signals, then submit a pull request.

**No approval committee. No fees. No schema changes required.**

## Step-by-Step

### 1. Understand the Signals

Read [docs/signals.md](docs/signals.md) to understand the 25 universal SHARE signals organized across 5 buckets (S, H, A, R, E).

### 2. Map Your Fields

For each SHARE signal, identify which field in your repository's API or metadata schema provides that information.

- If your repository has a matching field: map it
- If your repository doesn't have that field: set it to `null`
- If a field partially matches: note the conditions

### 3. Create Your Pledge File

Copy [examples/template.json](examples/template.json) and fill in:

```json
{
  "$schema": "https://sharescore.org/schemas/pledge-v1.json",
  "repository": "your-repo-name",
  "repository_url": "https://your-repo.org",
  "api_endpoint": "https://api.your-repo.org/v1/",
  "pledge_version": "1.0",
  "vocabulary_version": "1.0",
  "date_created": "2026-MM-DD",
  "contact": "your-email@domain.org",
  "signals": {
    "S": { ... },
    "H": { ... },
    "A": { ... },
    "R": { ... },
    "E": { ... }
  }
}
```

### 4. Submit a Pull Request

1. Fork this repository
2. Add your pledge file to `pledges/your-repo-name.json`
3. Open a pull request with:
   - Repository name and URL
   - Number of signals mapped (e.g., "16/25 signals")
   - Estimated max SHARE score
   - Brief description of your repository

### 5. Review

We review pledges for:
- Valid JSON format matching the schema
- Accurate field-to-signal mappings
- Correct API endpoint references

We do **not** review for:
- "Enough" signals mapped (any number is fine)
- Repository quality or reputation
- Approval of the repository's mission

## Questions?

Open an issue or email share@conductscience.org.
