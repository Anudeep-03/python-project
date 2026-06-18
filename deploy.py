import subprocess
import os
from datetime import datetime

def run_command(cmd: list[str], capture: bool = True):
    """
    Helper to execute shell commands via subprocess.
    """
    try:
        result = subprocess.run(
            cmd,
            check=True,
            text=True,
            capture_output=capture,
            shell=False
        )
        return result.stdout.strip() if capture else None
    except subprocess.CalledProcessError as e:
        print(f"Error executing {' '.join(cmd)}: {e.stderr if e.stderr else e}")
        return None

def deploy():
    """
    Automates the Git workflow: init -> add -> commit -> push.
    """
    print("Starting deployment process...")

    # 1. Initialize Git Repository
    if not os.path.exists(".git"):
        print("Initializing git repository...")
        run_command(["git", "init"])
    else:
        print("Git repository already initialized.")

    # 2. Stage all changes
    print("Staging changes...")
    run_command(["git", "add", "."])

    # 3. Commit changes
    commit_msg = input("Enter commit message (leave blank for timestamp): ").strip()
    if not commit_msg:
        commit_msg = f"deploy: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

    print(f"Committing with message: {commit_msg}")
    run_command(["git", "commit", "-m", commit_msg])

    # 4. Handle Remote and Push
    remotes = run_command(["git", "remote"])
    if not remotes:
        print("No remote repository found.")
        remote_url = input("Please enter the GitHub repository URL: ").strip()
        if remote_url:
            run_command(["git", "remote", "add", "origin", remote_url])
        else:
            print("Remote URL not provided. Skipping push.")
            return

    # 5. Push to current branch
    current_branch = run_command(["git", "rev-parse", "--abbrev-ref", "HEAD"]) or "main"
    print(f"Pushing to origin {current_branch}...")
    run_command(["git", "push", "-u", "origin", current_branch], capture=False)
    print("\nDeployment completed successfully!")

if __name__ == "__main__":
    deploy()
