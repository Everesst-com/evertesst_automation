import os
import glob
from resources.api.testrailAPI import TestRailAPI
from resources.config.loader import ConfigLoader
from pathlib import Path
from junitparser import JUnitXml, Failure, Skipped, Error

import logging
logger = logging.getLogger(__name__)

async def report_results_to_testrail(env:str, project_id:int, report_date:str,section_id:int=1, create_cases:bool=False):
    config = ConfigLoader().load(env)
    testrail = TestRailAPI(
        base_url=config["testrail_url"],
        username=config["testrail_user"],
        api_key=config["testrail_api"]
    )
    # First read the report xml file and extract test results 
    # (this part is not implemented here, just a placeholder)
    report_filter = f'results/junit-report-{report_date}-*.xml'
    logger.info(f"Looking for report files with filter: {report_filter}")
    for filename in glob.glob(report_filter):
        logger.info(f"Processing report file: {filename}")
        xml_file  = JUnitXml.fromfile(filename)
        for suite in xml_file:
            print(f"Suite: {suite.name}")
            for case in suite:
                print(f"Case: {case.name}")

                if create_cases:
                    # Example: Create a test case in section 1 with title "Test Case Title"
                    case = testrail.create_test_case(section_id=section_id, title="Test Case Title")
                    print("Created Test Case:", case)
                # Example usage: create a test case and a test run
                # case = testrail.create_test_case(section_id=1, title="Test Case Title")
                # run = testrail.create_test_run(project_id=1, name="Test Run Name", include_all=True)