---
id: 4
title: Create Todo App Tasks
stage: tasks
date: 2026-01-02
surface: agent
model: Qwen
feature: todo-app
branch: 1-todo-app
user: Ayesha shafi
command: /sp.tasks
labels: [tasks, todo, python, implementation]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - specs/1-todo-app/tasks.md
 - history/prompts/todo/4-create-todo-app-tasks.tasks.prompt.md
tests:
 - none
---

## Prompt

Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts.

## Response snapshot

# The Evolution of Todo – Phase I: Tasks

## Feature Overview

In-memory Python console todo application implementing five core operations: Add, View, Update, Delete, and Mark tasks as complete/incomplete. The application follows a modular design with clean code, type hints, and comprehensive error handling.

## Implementation Strategy

- MVP approach: Implement core functionality first, then enhance
- TDD approach: Write tests alongside implementation
- Modular design: Separate concerns across different modules
- Follow PEP 8 guidelines and project constitution

## Dependencies

- Python 3.13+
- UV for virtual environment and dependencies
- Python standard library only

## Parallel Execution Examples

- [P] tasks can be executed in parallel as they work on different modules
- Data model implementation can proceed while CLI design is being finalized
- Unit tests can be written in parallel with feature implementation

---

## Phase 1: Setup

- [ ] T001 Create project directory structure with /src folder
- [ ] T002 Set up UV virtual environment
- [ ] T003 Create initial README.md with project overview
- [ ] T004 Initialize Git repository and .gitignore file

---

## Phase 2: Foundational

- [ ] T005 [P] Create Task dataclass in src/tasks.py with id, title, description, completed fields
- [ ] T006 [P] Implement in-memory storage mechanism in src/tasks.py using list of Task objects
- [ ] T007 [P] Create utility functions for ID generation in src/utils.py
- [ ] T008 [P] Create utility functions for input validation in src/utils.py
- [ ] T009 [P] Set up basic application structure in src/main.py

---

## Phase 3: [US1] Add Task Feature

**Story Goal**: Enable users to add tasks with title and optional description

**Independent Test Criteria**: 
- User can add a task with title and description
- System assigns unique ID and sets completion status to false
- System confirms task creation with assigned ID
- Error handling for empty title

**Implementation Tasks**:
- [ ] T010 [US1] Implement add_task function in src/tasks.py
- [ ] T011 [US1] Create CLI function to get task details from user in src/cli.py
- [ ] T012 [US1] Add 'Add Task' option to main menu in src/cli.py
- [ ] T013 [US1] Implement error handling for empty title in src/utils.py
- [ ] T014 [US1] Write unit tests for add_task functionality in tests/test_tasks.py
- [ ] T015 [US1] Write integration test for adding task via CLI in tests/test_cli.py

---

## Phase 4: [US2] View Tasks Feature

**Story Goal**: Enable users to view all tasks with clear status indicators

**Independent Test Criteria**:
- User can view all tasks with ID, title, description, and completion status
- Tasks displayed with [ ] for incomplete and [x] for complete indicators
- Proper message when no tasks exist

**Implementation Tasks**:
- [ ] T016 [US2] Implement get_all_tasks function in src/tasks.py
- [ ] T017 [US2] Create display_tasks function in src/cli.py for formatted output
- [ ] T018 [US2] Add 'View Tasks' option to main menu in src/cli.py
- [ ] T019 [US2] Implement handling for empty task list in src/cli.py
- [ ] T020 [US2] Write unit tests for get_all_tasks functionality in tests/test_tasks.py
- [ ] T021 [US2] Write integration test for viewing tasks via CLI in tests/test_cli.py

---

## Phase 5: [US3] Update Task Feature

**Story Goal**: Enable users to update task details by ID while preserving completion status

**Independent Test Criteria**:
- User can update title/description of a task by ID
- Completion status is preserved during update
- Error handling for invalid/non-existent IDs and empty title

**Implementation Tasks**:
- [ ] T022 [US3] Implement update_task function in src/tasks.py
- [ ] T023 [US3] Create CLI function to get update details from user in src/cli.py
- [ ] T024 [US3] Add 'Update Task' option to main menu in src/cli.py
- [ ] T025 [US3] Implement validation for existing task ID in src/utils.py
- [ ] T026 [US3] Write unit tests for update_task functionality in tests/test_tasks.py
- [ ] T027 [US3] Write integration test for updating task via CLI in tests/test_cli.py

---

## Phase 6: [US4] Delete Task Feature

**Story Goal**: Enable users to delete tasks by ID

**Independent Test Criteria**:
- User can delete a task by ID
- System confirms deletion
- Error handling for invalid/non-existent IDs

**Implementation Tasks**:
- [ ] T028 [US4] Implement delete_task function in src/tasks.py
- [ ] T029 [US4] Create CLI function to get task ID for deletion in src/cli.py
- [ ] T030 [US4] Add 'Delete Task' option to main menu in src/cli.py
- [ ] T031 [US4] Implement validation for existing task ID in src/utils.py
- [ ] T032 [US4] Write unit tests for delete_task functionality in tests/test_tasks.py
- [ ] T033 [US4] Write integration test for deleting task via CLI in tests/test_cli.py

---

## Phase 7: [US5] Mark Task Complete/Incomplete Feature

**Story Goal**: Enable users to toggle or set completion status of tasks by ID

**Independent Test Criteria**:
- User can mark a task as complete/incomplete by ID
- System confirms status change
- Error handling for invalid/non-existent IDs

**Implementation Tasks**:
- [ ] T034 [US5] Implement mark_task_complete function in src/tasks.py
- [ ] T035 [US5] Create CLI function to get task ID and desired status from user in src/cli.py
- [ ] T036 [US5] Add 'Mark Task' option to main menu in src/cli.py
- [ ] T037 [US5] Implement validation for existing task ID in src/utils.py
- [ ] T038 [US5] Write unit tests for mark_task_complete functionality in tests/test_tasks.py
- [ ] T039 [US5] Write integration test for marking task via CLI in tests/test_cli.py

---

## Phase 8: [US6] CLI Menu Integration

**Story Goal**: Create a complete menu-driven interface for all features

**Independent Test Criteria**:
- User can navigate between all 5 core operations
- User can exit the application cleanly
- All features are accessible through the menu

**Implementation Tasks**:
- [ ] T040 [US6] Implement main menu loop in src/cli.py with all 5 options plus exit
- [ ] T041 [US6] Create consistent user prompts and feedback messages across all features
- [ ] T042 [US6] Implement error handling for invalid menu choices
- [ ] T043 [US6] Integrate all features into main application loop in src/main.py
- [ ] T044 [US6] Write integration tests for complete menu workflow in tests/test_cli.py

---

## Phase 9: Testing & QA

- [ ] T045 Complete unit test coverage for all functions (aim for 80%+)
- [ ] T046 Perform manual testing of all acceptance criteria
- [ ] T047 Test complete workflow: add 3 tasks → view → update one → mark complete → delete one → view again
- [ ] T048 Validate error handling with invalid inputs
- [ ] T049 Run tests with `uv run python -m unittest` to ensure they pass

---

## Phase 10: Documentation & Polish

- [ ] T050 Update README.md with detailed setup and usage instructions
- [ ] T051 Add docstrings to all modules, classes, and functions
- [ ] T052 Ensure all code follows PEP 8 guidelines
- [ ] T053 Verify compliance with project constitution
- [ ] T054 Run final validation against all acceptance criteria
- [ ] T055 Prepare final delivery package

## Outcome

- ✅ Impact: Created comprehensive task breakdown for Python console todo application
- 🧪 Tests: Included unit and integration test tasks throughout the implementation
- 📁 Files: Created specs/1-todo-app/tasks.md with complete task breakdown
- 🔁 Next prompts: Start implementation based on tasks
- 🧠 Reflection: Tasks are organized by user stories with clear dependencies and parallel execution opportunities

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A