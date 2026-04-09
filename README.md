# credit-card-transactions-lake

**Profile:** DATA_ACCELERATOR

## Description

A structured data lake system that processes daily credit card transaction and account extract files using a Medallion architecture (Bronze → Silver → Gold). It enforces data quality rules, ensures idempotent pipeline execution, and produces reliable, auditable aggregations for analysts and risk teams to query via DuckDB, eliminating inconsistencies from direct raw file access.

## Repository Structure

```
brief/          — Requirements brief and scope documents
docs/           — Documentation
docs/prompts/   — Saved prompts and prompt templates
sessions/       — Session logs and working notes
verification/   — Verification artefacts and test evidence
discovery/      — Discovery outputs and component analysis
enhancements/   — Enhancement proposals and backlog
tools/          — Supporting tools and utilities
```

## PBVI Workflow

This project follows the PBVI (Prompt-Based Verified Implementation) methodology.

1. Load `pbvi_core.md` and your requirements brief in context
2. Use `Let's start Phase 1` to begin
