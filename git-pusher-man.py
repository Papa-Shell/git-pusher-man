import os
import sys
import subprocess

def run_command(command):
    """Utility function to run a shell command and return the output/exit code."""
    result = subprocess.run(command, shell=True, text=True, capture_output=True)
    return result

print("🚀 Starting Automated Git Push...")

# 1. Safeguard: Check if the current directory is a Git repo
if not os.path.exists(".git"):
    print("❌ Error: This directory is not a Git repository! Run 'git init' first.")
    sys.exit(1)

# 2. Check if a commit message was provided as a command-line argument
if len(sys.argv) < 2:
    print("❌ Error: Please provide a commit message.")
    print('Usage: python3 git-pusher-man.py "Your commit message here"')
    sys.exit(1)

commit_message = sys.argv[1]

# 3. Stage all changes
print("📦 Staging changes (git add .)...")
add_res = run_command("git add .")
if add_res.returncode != 0:
    print(f"❌ Failed to stage files: {add_res.stderr}")
    sys.exit(1)

# 4. Commit changes
print(f'✍️ Committing changes with message: "{commit_message}"...')
commit_res = run_command(f'git commit -m "{commit_message}"')
if commit_res.returncode != 0:
    if "nothing to commit" in commit_res.stdout or "nothing to commit" in commit_res.stderr:
        print("💡 Nothing new to commit. Working tree is clean.")
        sys.exit(0)
    print(f"❌ Commit failed: {commit_res.stderr}")
    sys.exit(1)

# 5. Push to GitHub
print("🌐 Pushing to GitHub (git push origin main)...")
push_res = run_command("git push origin main")
if push_res.returncode == 0:
    print("\n✅ Success! Project successfully updated on GitHub.")
else:
    print(f"❌ Push failed: {push_res.stderr}")
    sys.exit(1)
