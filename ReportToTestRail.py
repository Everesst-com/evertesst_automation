from pathlib import Path
from typing import List, Dict
from datetime import datetime,timedelta
from robot.api import ExecutionResult, ResultVisitor
from resources.api.testrailAPI import TestRailAPI
from resources.config.loader import ConfigLoader
from rich.prompt import Prompt
from rich.console import Console
from rich.theme import Theme

class MyResultVisitor(ResultVisitor):
    def __init__(self):
        super().__init__()
        self.test_cases = []

    def visit_test(self, test):
        self.test_cases.append({
            'name': test.name,
            'status': test.status,
            'message': test.message,
            'tags': test.tags,
            'elapsed_time': self.format_timedelta(test.elapsed_time),
        })

    def get_all_test_cases(self) -> List[Dict]:
        return self.test_cases

    def format_timedelta(self, td: timedelta):
        seconds = int(td.total_seconds())
        if seconds > 0:
            secs_in_a_day = 86400
            secs_in_a_hour = 3600
            secs_in_a_min = 60

            days, seconds = divmod(seconds, secs_in_a_day)
            hours, seconds = divmod(seconds, secs_in_a_hour)
            minutes, seconds = divmod(seconds, secs_in_a_min)
            time_fmt = f"{days}d {hours:02d}h {minutes:02d}m {seconds:02d}s"
            return time_fmt
        
        return "0s"



if __name__ == '__main__':
    custom_theme = Theme ( 
        {"info": "bold cyan", "warning": "magenta", "danger": "bold red"}
    )
    console = Console(width=100, theme=custom_theme)
    choice = Prompt.ask("Enter the amount of days to go back",default="0")
    report_date = (datetime.now() - timedelta(days=int(choice))).strftime("%Y%m%d")  # Use the specified number of days ago for testing
    report_dir = Path("results")
    matches = list(report_dir.glob(f'output-{report_date}-*.xml'))
    
    if not matches:
        raise Exception(f"Report file not found for date: {report_date}")
    
    if len(matches) > 1:
        raise Exception(f"Multiple report files found for date: {report_date}")
    
    output_file = matches[0]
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
    # print(f"Extracted cases {case_info_list}")
    # print(f"Extracted case IDs: {case_ids}")
    config = ConfigLoader().load('test')
    testrail = TestRailAPI(
        base_url=config["testrail_url"],
        username=config["testrail_user"],
        api_key=config["testrail_api"]
    )
    run = testrail.create_test_run(project_id=1, suite_id=31, name=f"Automated Run_{report_date}", include_all=False, case_ids=case_ids)
    print(f"Created test run in TestRail with ID: {run}")
    #Will report results to the created run, mapping test cases by their case_id
    test_reported = testrail.add_result_for_case(run_id=run['id'], TestCaseInfo=case_info_list)
    print(f"Reported test results to TestRail: {test_reported}")