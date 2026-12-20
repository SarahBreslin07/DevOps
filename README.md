# DevOps To-Do List Application

## Project Overview
This project is a Python to-do list application developed for my DevOps CA.
The application allows users to add, view, complete and delete tasks using a graphical user interface.

My aim is to demonstrate good DevOps practices including GitHub version control, branching, pull requests, automated testing, GitHub Actions and security checks.

## Running the Application
The application was developed using Python and Tkinter.

To run the application:
    python app.py

## Branching Strategy
I used GitHub Flow throughout this project. Each feature was developed on a separate branch and merged into main through a pull request after the automated checks passed.

## Project Management
I used GitHub Projects to manage issues and track my progress across three sprints:

- Sprint 1: Application Development
- Sprint 2: Testing and Automation
- Sprint 3: Documentation and Review

I also used milestones, priorities, swimlanes and work-in-progress limits to organise my project.

## GitHub Actions
I implemented the following automated tools:

- Pytest - Automated unit testing.
- pytest-cov - Test coverage with a minimum threshold of 90%.
- Bandit - Static security analysis.
- pip-audit - Dependency vulnerability scanning.
- Pylint - Code quality checks.
- PyDoc - Automated documentation generation.

## Testing
All 12 unit tests passed with 100% coverage of the task management module. The graphical interface was tested manually.

## Changes to Project Plan
After further research into shift-left testing, I decided to introduce testing and automation earlier than originally planned. I retained my original milestones but adapted my development approach to identify issues earlier.

## Definition of Done
- Issue requirements completed.
- Relevant tests completed.
- Automated checks passed.
- Pull request reviewed and merged.
- Project board updated.

## Limitations
The application does not include persistent storage. I intentionally kept the application simple to focus on demonstrating DevOps practices rather than application complexity.