from pathlib import Path
from typing import List, Dict
from datetime import datetime
from robot.api import ExecutionResult, ResultVisitor
from resources.api.testrailAPI import TestRailAPI
from resources.config.loader import ConfigLoader

class MyResultVisitor(ResultVisitor):
    def __init__(self):
        super().__init__()
        self.test_cases = []

    def visit_test(self, test):
        self.test_cases.append({
            'name': test.name,
            'status': test.status,
            'message': test.message,
            'tags': test.tags
        })

    def get_all_test_cases(self) -> List[Dict]:
        return self.test_cases

report_date = datetime.now().strftime("%Y%m%d")

if __name__ == '__main__':
    report_dir = Path("results")
    match = next(report_dir.glob(f'output-{report_date}-*.xml'), None)
    if match is None:
        raise Exception(f"Report file not found for date: {report_date}")
    
    output_file = match
    print(f"Reading Robot Framework output from: {output_file}")
    result = ExecutionResult(output_file)
    visitor = MyResultVisitor()
    result.visit(visitor)
    case_ids: List[int] = []
    case_info_list = visitor.get_all_test_cases()
    for case in case_info_list:
        case_id = next((tag for tag in case['tags'] if tag.startswith('C_')), None)
        if case_id:
            case_ids.append(int(case_id[2:]))  # Remove "C_" prefix to get the numeric ID
            case['case_id'] = int(case_id[2:])
    
    #print(f"Extracted case IDs from Robot Framework output: {case_ids}")
    config = ConfigLoader().load('test')
    testrail = TestRailAPI(
        base_url=config["testrail_url"],
        username=config["testrail_user"],
        api_key=config["testrail_api"]
    )
    run = testrail.create_test_run(project_id=1, suite_id=31, name=f"Automated Run_{report_date}", include_all=False, case_ids=case_ids)
    print(f"Created test run in TestRail with ID: {run}")
    # Will report results to the created run, mapping test cases by their case_id
    test_reported = testrail.add_result_for_case(run_id=run['id'], TestCaseInfo=case_info_list)
    print(f"Reported test results to TestRail: {test_reported}")