# Functional Documentation — Overview

This folder contains exhaustive functional documentation for the **Everesst Test Automation** system (`everesstTestAutomation`). The system is a Robot Framework-based end-to-end test suite that exercises the Everesst payroll platform's public and internal APIs, and also drives a browser-based **Business Configuration UI**.

## What Everesst Is

Everesst is a Belgian payroll platform that handles the full employment lifecycle:

- Company onboarding and contract management
- Employee (person) registration and agreement management
- Wage calculation and finalization
- Social risk declarations (ASR)
- Fiscal declarations (DMFA, Finprof, Belcotax)
- Document generation (payslips, remuneration slips, vacation certificates)
- Financial allocation and settlement
- Business configuration (wage concepts, reference tables, wage code cards)

The automation suite targets the **test environments** (`test`, `test2`, `test3`, `test4`) of Everesst.

## Documentation Structure

| File | Contents |
|------|----------|
| [functional-overview.md](./functional-overview.md) | This file — high-level orientation |
| [feature-inventory.md](./feature-inventory.md) | Every user-facing screen, component, and API-driven feature |
| [user-workflows.md](./user-workflows.md) | Step-by-step walkthroughs of all major test journeys |
| [input-output-specifications.md](./input-output-specifications.md) | What the system accepts, what it produces, and how data flows |
| [business-rules.md](./business-rules.md) | Validation logic, conditional rules, and payroll computation constraints |
| [permissions-and-roles.md](./permissions-and-roles.md) | Role-based access control for the UI and API layers |
| [integrations.md](./integrations.md) | External services, API contracts, Pulsar event catalog |
| [edge-cases-and-limitations.md](./edge-cases-and-limitations.md) | Error states, boundary conditions, known gaps |
| [glossary.md](./glossary.md) | Domain-specific and system-specific terminology |

## Technology Stack

| Component | Technology |
|-----------|-----------|
| Test framework | Robot Framework 7.4.1+ |
| Browser automation | `robotframework-browser` (Playwright-based) |
| HTTP client | `httpx` (async) |
| Messaging | Apache Pulsar (`pulsar-client`) |
| Task runner | PyInvoke (`tasks.py`) |
| Dependency management | Poetry |
| Language | Python ≥ 3.13 |
| Reporting | Robot Framework HTML + JUnit XML + TestRail integration |

## Environments

| Environment | Variable | Purpose |
|-------------|----------|---------|
| `test` | `TEST_URL` | Primary test environment (default) |
| `test2` | `TEST2_URL` | Secondary test environment |
| `test3` | `TEST3_URL` | Tertiary test environment |
| `test4` | `TEST4_URL` | Quaternary test environment (current default in config.yaml) |

All environments share the same OAuth2 credentials and TestRail configuration, with only the `base_url` differing.
