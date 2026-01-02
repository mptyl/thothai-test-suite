import sys
import os
import subprocess

def main():
    """
    Wrapper to run the tests using uv and pytest.
    """
    print("Starting Test Execution Wrapper...")
    
    # Ensure we are in the right directory
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)

    # Command to run pytest via uv
    # we use 'uv run pytest' 
    cmd = [
        "uv", "run", "pytest", 
        "tests/", 
        "-v", 
        "--html=report.html", 
        "--self-contained-html"
    ]
    
    print(f"Executing: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd)
        print(f"\nTests finished with exit code: {result.returncode}")
        print(f"Report available at: {os.path.join(project_dir, 'report.html')}")
        sys.exit(result.returncode)
    except FileNotFoundError:
        print("Error: 'uv' not found. Please ensure uv is installed.")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nExecution interrupted.")
        sys.exit(130)

if __name__ == "__main__":
    main()
