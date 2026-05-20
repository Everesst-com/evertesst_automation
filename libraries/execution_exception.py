class ExecutionException(Exception):
    """
    Custom exception for execution errors in the test automation framework.
    """
    def __init__(self, message: str):
        super().__init__(message)
