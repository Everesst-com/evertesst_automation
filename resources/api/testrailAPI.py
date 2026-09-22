import base64
import json
import httpx
from typing import List, Dict
import logging
logger = logging.getLogger(__name__)

class TestRailAPI:
    def __init__(self, base_url: str, username: str, api_key: str, timeout: float = 10.0):
        self.username = username
        self.api_key = api_key
        if not base_url.endswith('/'):
            base_url += '/'
        self.__url = base_url + 'index.php?/api/v2/'
        self.client = httpx.Client(base_url=self.__url, timeout=timeout)

    def get_cases(self, project_id: int, suite_id: int) -> list:
        """Get a list of test cases for a project and suite."""
        uri = f"get_cases/{project_id}&suite_id={suite_id}"
        return self.send_get(uri)

    def get_suites(self, project_id: int) -> list:
        """Get a list of test suites for a project."""
        uri = f"get_suites/{project_id}"
        return self.send_get(uri)

    def get_sections(self, project_id: int, suite_id: int) -> list:
        """Get a list of sections for a project and suite."""
        uri = f"get_sections/{project_id}&suite_id={suite_id}"
        return self.send_get(uri)

    def get_case_types(self) -> list:
        """Get a list of available case types (used e.g. for the Type field)."""
        uri = "get_case_types"
        return self.send_get(uri)

    def create_test_case(self,
        section_id: int,
        title: str,
        template_id: int = 2,
        priority_id: int = 2,
        type_id: int = 1,
        refs: str | None = None
    ) -> dict:
        """Create a new test case in TestRail.

        Args:
            section_id: The TestRail section id to add the case to.
        """
        uri = f"add_case/{section_id}"
        payload: dict = {
            "title": title,
            "template_id": template_id,
            "type_id": type_id,
            "priority_id": priority_id,
        }
        if refs:
            payload["refs"] = refs
        return self.send_post(uri, payload)

    def create_test_run(self,
        project_id: int,
        suite_id: int,
        name: str,
        description: str | None = None,
        case_ids: list | None = None,
        include_all: bool = False
    ) -> dict:
        """Create a new Test Run in TestRail for a project.

        Either set `include_all=True` (will include all cases in the suite/project)
        or provide a list of `case_ids` to include in the run.
        """
        uri = f"add_run/{project_id}"
        payload: dict = {"name": name, "include_all": include_all}
        if description:
            payload["description"] = description
        if suite_id is not None:
            payload["suite_id"] = suite_id
        if case_ids:
            payload["case_ids"] = case_ids

        return self.send_post(uri, payload)

    @staticmethod
    def _build_result_payload(case_info: Dict) -> Dict:
        """Build the result payload for a single Robot Framework test case."""
        if case_info['status'] == 'PASS':
            status_id = 1
        elif case_info['status'] == 'FAIL':
            status_id = 5
        else:
            status_id = 7  # For other statuses, we can use 'Skipped'

        return {
            "status_id": status_id,
            "elapsed": case_info['elapsed_time'] if case_info['elapsed_time'] else "0s",
            "custom_result_automated": 1,
            "comment": case_info['message']
        }

    def add_result_for_case(
        self,
        run_id: int,
        test_case_info: List[Dict]
    ) -> Dict:
        """This will add the test result to the case"""
        uri = f"add_results_for_cases/{run_id}"
        payload: dict = {"results": []}
        for case_info in test_case_info:
            result = self._build_result_payload(case_info)
            result["case_id"] = case_info['case_id']
            payload["results"].append(result)
        return self.send_post(uri, payload)

    def add_result_for_single_case(
        self,
        run_id: int,
        case_id: int,
        case_info: Dict
    ) -> Dict:
        """Add the result for one case and return the created result.

        Unlike `add_result_for_case` (which posts the whole batch to
        `add_results_for_cases`), this posts a single result and therefore gets
        back the new result `id`. That id is required by
        `add_attachment_to_result`.
        """
        uri = f"add_result_for_case/{run_id}/{case_id}"
        return self.send_post(uri, self._build_result_payload(case_info))

    def add_attachment_to_result(self, result_id: int, filepath) -> Dict:
        """Attach a file to an existing test result.

        Args:
            result_id: The id returned by `add_result_for_single_case`.
            filepath: Path to the file to upload.
        """
        uri = f"add_attachment_to_result/{result_id}"
        return self.send_post(uri, str(filepath))

    def send_get(self, uri, filepath=None):
        """Issue a GET request (read) against the API.

        Args:
            uri: The API method to call including parameters, e.g. get_case/1.
            filepath: The path and file name for attachment download; used only
                for 'get_attachment/:attachment_id'.

        Returns:
            A dict containing the result of the request.
        """
        return self.__send_request('GET', uri, filepath)

    def send_post(self, uri, data):
        """Issue a POST request (write) against the API.

        Args:
            uri: The API method to call, including parameters, e.g. add_case/1.
            data: The data to submit as part of the request as a dict; strings
                must be UTF-8 encoded. If adding an attachment, must be the
                path to the file.

        Returns:
            A dict containing the result of the request.
        """
        return self.__send_request('POST', uri, data)

    def __send_request(self, method, uri, data):
        # Use the client's configured base_url by passing the relative URI
        auth = base64.b64encode(bytes(f"{self.username}:{self.api_key}", 'utf-8')).decode('ascii').strip()
        headers = {'Authorization': 'Basic ' + auth}

        if method == 'POST':
            if uri.startswith('add_attachment'):
                files = {'attachment': open(data, 'rb')}
                response = self.client.post(uri, headers=headers, files=files)
                files['attachment'].close()
            else:
                headers['Content-Type'] = 'application/json'
                payload = json.dumps(data)
                logger.debug(f"Sending POST request to TestRail API at {uri} with payload: {payload}")
                response = self.client.post(uri, headers=headers, json=data)
        else:
            headers['Content-Type'] = 'application/json'
            response = self.client.get(uri, headers=headers)

        if response.status_code > 201:
            try:
                error = response.json()
            except json.JSONDecodeError:
                error = response.text
            raise APIError(f'TestRail API returned HTTP {response.status_code} ({error})')

        if uri.startswith('get_attachment/'):
            try:
                open(data, 'wb').write(response.content)
                return data
            except httpx.RequestError:
                return "Error saving attachment."

        try:
            return response.json()
        except json.JSONDecodeError:
            return {}

class APIError(Exception):
    pass
