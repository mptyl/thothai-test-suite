"""
Main Test Suite for ThothAI.
Executes tests in a specific order to ensure correct workflow.
"""

import pytest
import sys
import os

# Add project root to path to allow imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import test classes
# We import them to register them with pytest when this file is collected
from tests.test_evidence import TestEvidenceManagement
from tests.test_gold_sql import TestGoldSQLManagement
from tests.test_columns import TestColumnsManagement
from tests.test_preprocessing import TestPreprocessing

# This file serves as a container that imports other tests.
# Pytest will collect the imported classes and run them.
# To enforce order, we can rely on file structure or plugins, 
# but simply importing them here in order is often enough for basic sequential execution 
# if we run this file specifically.

if __name__ == "__main__":
    # Run this file with verbose output
    # -v: Verbose
    # -s: Capture stdout (show print statements)
    sys.exit(pytest.main(["-v", "-s", __file__]))
