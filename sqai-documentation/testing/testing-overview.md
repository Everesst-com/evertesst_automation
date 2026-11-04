# Testing Documentation — Overview

This folder contains exhaustive testing documentation for the **Everesst Test Automation** project (`everesstTestAutomation`). The project is itself a test automation suite — it validates the Everesst payroll platform using Robot Framework for both API-level and browser-based UI testing.

## Context from Confluence (ID: 266535118)

The automation suite was built with two key goals:
1. **Automated reporting** — test results are generated automatically at the end of each run, giving immediate visibility into quality
2. **Human-readable tests** — tests are written in BDD (Behaviour-Driven Development) style, readable by both technical and non-technical stakeholders

The suite replaced a previous solution primarily because:
- The old solution had technical, hard-to-maintain setup
- The new solution enables Test status reporting to TestRail, centralizing result tracking

**Scope:**
- ✅ End-to-end API testing with thorough validation
- ✅ Cross-checking calculation outputs against public events where possible
- ✅ Checking Pulsar events (events that customers/system will see)
- ❌ Verifying mathematical correctness of wage calculations (explicitly out of scope)

## Documentation Structure

| File | Contents |
|------|----------|
| [testing-overview.md](./testing-overview.md) | This file — high-level orientation |
| [project-timeline.md](./project-timeline.md) | Major project milestones and the evolution of API, UI, and event testing |
| [testing-strategy.md](./testing-strategy.md) | Overall approach, testing pyramid, coverage goals |
| [test-suite-inventory.md](./test-suite-inventory.md) | Complete inventory of every test file, suite, and test case |
| [api-tests.md](./api-tests.md) | API test suites in detail — mocking, assertions, test data patterns |
| [ui-tests.md](./ui-tests.md) | Browser-based UI test suites in detail |
| [test-utilities.md](./test-utilities.md) | Shared helpers, fixtures, factories, custom assertions, Robot keywords |
| [running-tests.md](./running-tests.md) | Commands, environment setup, CI integration, debugging |
| [coverage-analysis.md](./coverage-analysis.md) | What is covered, what is not, rationale for gaps |

## Technology Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| Test framework | Robot Framework | ≥7.4.1 |
| Browser automation | `robotframework-browser` (Playwright) | ≥20.0.0 |
| HTTP client | `httpx` | ≥0.24.0 |
| Task runner | `invoke` (PyInvoke) | ≥2.2.1 |
| Language | Python | ≥3.13 |
| Test data generation | `faker` | ≥40.1.0 |
| Messaging tests | `pulsar-client` | ≥3.11.0 |
| JSON library | `robotframework-jsonlibrary` | ≥0.5 |
| Test result reporting | `junitparser`, `rich`, TestRail API | |
| Dependency management | Poetry | |

## Quick Reference

| Goal | Command |
|------|---------|
| Run all API tests | `invoke api` |
| Run all UI tests | `invoke ui` |
| Run Regression API tests | `invoke api -t Regression` |
| Run against test2 | `invoke api -e test2` |
| Collect (dry run) | `invoke collect` |
| Report to TestRail | `invoke ReportToTestRail` |
| Sync API specs | `invoke sync` |
