# Project Timeline

This management overview highlights major milestones in the Everesst test automation project, based on repository history through **3 November 2026**. Dates refer to the commits that introduced the work; this is a milestone summary, not a complete change log.

```mermaid
timeline
    title Everesst test automation milestones
    2026-01-06 : Project started
    2026-01-14 : Robot Framework adopted
                : Functional tags introduced
    2026-01-30 : Robot test structure established
    2026-02-17 : TestRail integration started
    2026-02-20 : TestRail case-ID tags added
    2026-02-25 : Public-event tests added
    2026-04-28 : Pulsar client groundwork
    2026-05-04 : Pulsar event verification added
    2026-06-24 : UI automation started
    2026-06-29 : First UI download test
    2026-07-03 : UI tests tagged for targeted runs
    2026-07-14 : Business Configuration UI regression coverage
    2026-07-22 : UI results included in TestRail
    2026-09-16 : UI screenshots added to reporting
    2026-09-18 : API tests run in parallel
    2026-10-21 : Financial and fiscal coverage expanded
    2026-10-28 : ISAE and LTDS coverage added
    2026-11-03 : Public-event checks and SFTP helper enhanced
```

| Date | Milestone | What changed |
|---|---|---|
| 6 January 2026 | Project started | Initial repository created for the automation work. |
| **14 January 2026** | **Robot Framework and tags introduced** | The project moved from pytest to Robot Framework with two working tests. The initial Robot tests already used functional tags such as `WhiteCollar`, enabling selection of relevant test groups. |
| 30 January 2026 | Test structure established | Old tests were removed from this repository, project documentation was expanded, and the Robot-based suite became the main structure. |
| 17–20 February 2026 | TestRail reporting enabled | TestRail reporting was introduced. Test cases received `C_<id>` tags to link automated results to TestRail cases. |
| 25 February 2026 | Public-event coverage added | Tests began checking public events in addition to API results. |
| March–April 2026 | API and domain coverage expanded | Coverage grew across ASR, payment slips, social security, debt, remuneration, work bonuses, and other payroll scenarios; test listeners and endpoint tracking were also added. |
| 28 April–4 May 2026 | Pulsar event testing added | A Pulsar client and event mappings were introduced, followed by tests that read and verify Pulsar events. |
| 2 June 2026 | Vacation certificate coverage added | A new payroll-document scenario expanded the API test coverage. |
| **24 June 2026** | **UI automation started** | The first browser-based UI automation suite was added for Business Configuration. |
| 29 June–14 July 2026 | UI suite expanded and organized | Download, wage-code-card, reference-table, wage-concept, and business-analyst UI coverage was added, along with shared setup and regression suites. |
| 3 July 2026 | UI tests made selectable by tag | A dedicated `UI` tag was applied across UI-related tests, separating them from API tests for targeted runs. |
| 22 July 2026 | UI results connected to TestRail | TestRail reporting was updated to include UI automation results. |
| 28 July–18 September 2026 | Execution and reporting scaled | Parallel test execution was introduced, API tests were configured to run in parallel, and UI screenshots became available for reporting. |
| September–October 2026 | Coverage broadened | New and expanded scenarios included onboarding, wage scales, reimbursements, sales representatives, financial and fiscal workflows, ISAE checkpoints, and LTDS. Public-event payload checks also became more detailed. |
| 3 November 2026 | Latest recorded enhancements | Public-event verification was strengthened, and a reusable keyword was added to check for files arriving in SFTP folders. |

## Key points

- **Tags started with the Robot Framework tests on 14 January 2026**, initially as functional categories. TestRail case-ID tags were added later, on 20 February.
- **UI testing started on 24 June 2026** and grew from an initial Business Configuration suite into a broader tagged regression suite with TestRail reporting.
- The project has evolved from a small API-focused suite into a combined API, browser UI, and event-driven automation framework.
