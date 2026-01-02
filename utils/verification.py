import subprocess
import logging

logger = logging.getLogger(__name__)

def run_command(command: str):
    """
    Executes a shell command and returns the result object.
    """
    logger.info(f"Running command: {command}")
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30  # Timeout in seconds
        )
        return result
    except subprocess.TimeoutExpired:
        logger.error(f"Command timed out: {command}")
        raise

def verify_command_result(result, expected_exit_code=0, expected_output_contains=None):
    """
    Asserts that the command result matches expectations.
    """
    # 1. Check Exit Code
    if expected_exit_code is not None:
        assert result.returncode == expected_exit_code, \
            f"Exit Code Mismatch. Expected {expected_exit_code}, got {result.returncode}. Stderr: {result.stderr}"

    # 2. Check Output Content
    if expected_output_contains:
        assert expected_output_contains in result.stdout, \
            f"Output Mismatch. Expected '{expected_output_contains}' in stdout. Got: {result.stdout}"
    
    return True
