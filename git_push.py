import os
import subprocess
import sys

def run_command(cmd):
    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        return False, result.stderr.strip()
    print(result.stdout.strip())
    return True, result.stdout.strip()

def main():
    print("=" * 50)
    print("INITIALIZING AND PUSHING TO GITHUB")
    print("=" * 50)
    
    # Check if .git folder exists, if not initialize it
    if not os.path.exists(".git"):
        print("Git repository not initialized here. Initializing Git...")
        success, _ = run_command(["git", "init"])
        if not success:
            print("Failed to initialize git repository.")
            sys.exit(1)
            
    # Configure remote origin URL
    remote_url = "https://github.com/bsrikumar855-dot/Portfolio"
    success, remotes = run_command(["git", "remote"])
    if success and "origin" in remotes:
        print("Origin already exists. Setting remote URL...")
        run_command(["git", "remote", "set-url", "origin", remote_url])
    else:
        print("Adding remote origin...")
        run_command(["git", "remote", "add", "origin", remote_url])
        
    # Standardize primary branch name to main
    run_command(["git", "branch", "-M", "main"])
    
    # Stage all files
    success, err = run_command(["git", "add", "."])
    if not success:
        print(f"Failed to stage changes: {err}")
        sys.exit(1)
        
    # Commit changes
    msg = "Update portfolio: symmetrical about layout, custom 3D gold cursor, and Resend API contact integration"
    run_command(["git", "commit", "-m", msg])
    
    # Push to origin main
    print("Pushing repository to GitHub...")
    success, err_msg = run_command(["git", "push", "-u", "origin", "main"])
    if not success:
        print("\n" + "!" * 50)
        print("PUSH FAILED!")
        print("!" * 50)
        print(f"Error details: {err_msg}")
        print("\nNote: If GitHub requires authentication, a popup should appear, or you might need to run git login/configure your SSH keys.")
        sys.exit(1)
        
    print("=" * 50)
    print("SUCCESS: Changes pushed successfully to GitHub!")
    print("=" * 50)

if __name__ == "__main__":
    main()
