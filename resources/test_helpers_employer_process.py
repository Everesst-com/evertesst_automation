from resources.services.contributions_deductions_component import service as ContributionsDeductionsService

test_support = ContributionsDeductionsService.test_support


async def get_latest_employer_process(client, employer_id: str) -> dict:
    """Latest EmployerProcess of the employer, or {} when the employer has none yet."""
    response = await test_support.employer_process.latest_process.employer.by_employer_id.get(client, employer_id)
    return response.body if response.status == 200 and response.body else {}


async def change_employer_target_group_deduction_rights(client, company_ess_reference: str, start_date: str):
    """Adds a target group deduction right to the employer: an EmployerTargetGroupDeductionsRightsChanged trigger (PYP-6718)."""
    quarter = f"{start_date[:4]}{(int(start_date[5:7]) - 1) // 3 + 1}"
    body = {
        "quarter": quarter,
        "essReference": company_ess_reference,
        "editedRights": [{
            "rightType": 2,
            "actionRight": "APPLY",
            "startDate": start_date,
            "startQuarter": quarter,
            "endQuarter": "",
            "numberOfQuartersAppliedBeforeOnboarding": 0,
            "numberOfQuartersApplied": 0,
        }],
    }
    response = await ContributionsDeductionsService.v1.employer_target_group_deduction_rights.put(client, body)
    assert response.status == 204, f"Changing target group deduction rights failed: {response.status} {response.body}"


async def get_employer_process_queue(client, employer_id: str) -> list:
    """Queued ProcessData of the employer, or [] when nothing is queued."""
    response = await test_support.employer_process_queue.employer.by_employer_id.get(client, employer_id)
    if response.status != 200 or not response.body:
        return []
    return response.body.get("processData") or []
