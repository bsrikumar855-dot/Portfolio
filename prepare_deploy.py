import os
import subprocess
import sys

def main():
    print("=" * 50)
    print("PREPARING FOR NETLIFY DEPLOYMENT")
    print("=" * 50)
    
    # 1. Rename Shree.html to index.html if it exists
    if os.path.exists("Shree.html"):
        try:
            os.rename("Shree.html", "index.html")
            print("Successfully renamed Shree.html to index.html (standard entrypoint).")
        except Exception as e:
            print(f"Error renaming file: {e}")
            sys.exit(1)
    elif os.path.exists("index.html"):
        print("index.html already exists. Ready.")
    else:
        print("Error: Neither Shree.html nor index.html found in the directory.")
        sys.exit(1)
        
    # 2. Push the changes to GitHub
    print("\nPushing rename changes to GitHub...")
    subprocess.run(["git", "rm", "--cached", "Shree.html"], capture_output=True) # remove old tracking if git cached
    subprocess.run(["git", "add", "index.html"])
    subprocess.run(["git", "add", "."])
    subprocess.run(["git", "commit", "-m", "Rename main entry file to index.html for Netlify deploy"])
    result = subprocess.run(["git", "push"], capture_output=True, text=True)
    
    if result.returncode == 0:
        print("\n" + "=" * 50)
        print("SUCCESS: Changes pushed successfully!")
        print("=" * 50)
    else:
        print(f"Git push failed: {result.stderr}")
        
if __name__ == "__main__":
    main()
