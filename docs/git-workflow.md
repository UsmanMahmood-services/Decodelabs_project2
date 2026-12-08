# Git workflow notes

## Working tree, staging area, and repository

- **Working tree:** the files currently being edited.
- **Staging area (index):** the exact changes selected for the next commit.
- **Repository / HEAD:** the committed project history.

## Daily workflow

```bash
git status
git diff
git add README.md
git diff --staged
git commit -m "Document project setup"
git log --oneline
```

## Branch workflow

```bash
git switch -c feature/improve-help
# make and test a change
git add .
git commit -m "Improve command-line help"
git switch main
git merge --no-ff feature/improve-help
git branch -d feature/improve-help
```

## Publish to GitHub

Create an empty GitHub repository first, then run:

```bash
git remote add origin https://github.com/YOUR-USERNAME/decodelabs_project2.git
git push -u origin main
```

For a collaborative workflow, push a feature branch and open a pull request for review before merging.
