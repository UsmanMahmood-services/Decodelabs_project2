# DecodeLabs Project 2 — Version Control with Git

A small Python task tracker used to demonstrate a clean Git workflow: working tree changes, staging, commits, branches, merges, and pushing to GitHub.

## Features

- Add tasks from the command line
- List saved tasks
- Mark a task as complete
- Store tasks in a local JSON file
- Automated tests using Python's standard library

## Requirements

- Python 3.10 or newer
- Git

## Installation

```bash
git clone https://github.com/YOUR-USERNAME/decodelabs_project2.git
cd decodelabs_project2
```

No third-party Python packages are required.

## Usage

```bash
python -m src.task_tracker add "Learn Git"
python -m src.task_tracker list
python -m src.task_tracker complete 1
```

Tasks are stored in `tasks.json` in the current working directory. The file is intentionally ignored by Git so personal task data is not committed.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Git workflow demonstrated

1. Initialize a repository with `git init`.
2. Inspect changes with `git status` and `git diff`.
3. Stage selected files with `git add`.
4. Create descriptive commits with `git commit`.
5. Create and work on a short-lived feature branch.
6. Merge the feature branch into `main`.
7. Connect a GitHub remote and publish with `git push`.

This repository contains multiple meaningful commits rather than a single upload dump.

## License

MIT License. See [LICENSE](LICENSE).

## Example session

```text
$ python -m src.task_tracker add "Learn Git"
Added task 1: Learn Git
$ python -m src.task_tracker list
1. [ ] Learn Git
$ python -m src.task_tracker complete 1
Completed task 1
```
