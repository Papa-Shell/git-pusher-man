# 🎸 git-pusher-man

> *"God damn the pusher man!"*

An automated Python command-line utility that streamlines the Git workflow. With a single command, `git-pusher-man` stages all untracked files, commits changes with a custom message, checks for edge cases, and pushes directly to GitHub.

---

## 🚀 Features

* **One-Step Execution:** Replaces `git add`, `git commit`, and `git push` with a single command.
* **Safety Checks:** Verifies that the current working directory is an initialized Git repository before executing commands.
* **Error Handling:** Gracefully handles empty commits, missing arguments, and push failures.

---

## 📋 Prerequisites

* Python 3.x
* Git installed and configured locally
* A configured GitHub remote (`origin main`)

---

## ⚙️ Usage

Run the script from inside any Git repository and pass your commit message in quotes:

```bash
python3 git-pusher-man.py "Feat: Add error handling for empty commits"
