import sys
import os
import subprocess

def main():
    """
    Wrapper to run the columns management test using uv and pytest.
    This executes the first test in the general test suite.
    """
    print("Starting Test Execution Wrapper...")
    print("=" * 60)
    
    # Ensure we are in the right directory
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)

    # Command to run pytest via uv
    # Execute only the columns management test
    cmd = [
        "uv", "run", "pytest", 
        "tests/test_columns.py",  # Column management test
        "-v", 
        "--html=report.html", 
        "--self-contained-html"
    ]
    
    print(f"Executing: {' '.join(cmd)}")
    print("Running: Column Management Test (test_columns.py)")
    print("=" * 60)
    
    try:
        result = subprocess.run(cmd)
        print("\n" + "=" * 60)
        print(f"Tests finished with exit code: {result.returncode}")
        print(f"Report available at: {os.path.join(project_dir, 'report.html')}")
        print("=" * 60)
        sys.exit(result.returncode)
    except FileNotFoundError:
        print("Error: 'uv' not found. Please ensure uv is installed.")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nExecution interrupted.")
        sys.exit(130)

if __name__ == "__main__":
    main()
