# Generative AI for Software Development

Hands-on coursework, coding assignments, labs, and experiments exploring how Large Language Models (LLMs) assist across the software development lifecycle—covering data structures and algorithms, testing, debugging, performance optimization, security, database design, and software design patterns.

## Folder Structure

```text
Generative AI for Software Development/
├── README.md
├── LLM for Coding/
│   ├── AVL Tree.py
│   ├── Binary Tree.py
│   ├── Graph.py
│   ├── Hash Table and Map.py
│   ├── Linked List.py
│   ├── C1M3_Assignment.ipynb
│   └── Exercise 1/
│       ├── C1M3_Assignment.ipynb
│       ├── tour_widget_server.py
│       ├── utils.py
│       ├── unittests.py
│       ├── submission_checker.py
│       ├── data/
│       ├── static/
│       └── templates/
├── Testing and Debugging/
│   ├── python_performance_optimization_experiments.ipynb
│   ├── security_testing_demo_original.ipynb
│   ├── requirements.in
│   ├── requirements.txt
│   ├── Exercise 1/
│   │   ├── C2M1_Assignment.ipynb
│   │   └── unittests.py
│   └── Final Lab/
│       ├── instructions.md
│       ├── assignment_part_1/
│       └── assignment_part_2/
├── DB/
│   ├── main.ipynb
│   ├── ecommerce.db
│   ├── sample_data.pkl
│   ├── requirements.txt
│   └── DB Lab/
│       ├── C3M2_Assignment.ipynb
│       ├── members.csv
│       ├── unittests.py
│       ├── submission_checker.py
│       └── backup_folder/
└── Software Design Patterns/
    ├── C3M3_UGL_1.ipynb
    └── company_database.db
```

## Modules & Contents

### 1. [LLM for Coding](./LLM%20for%20Coding)
Data structures implemented in Python alongside an optimization assignment built with LLM assistance:
- **Data Structures (Python):**
  - [Linked List.py](./LLM%20for%20Coding/Linked%20List.py) — Singly linked list (`Node`, `LinkedList` with optional `max_size`)
  - [Binary Tree.py](./LLM%20for%20Coding/Binary%20Tree.py) — Binary tree insertion and inorder traversal (`TreeNode`, `BinaryTree`)
  - [AVL Tree.py](./LLM%20for%20Coding/AVL%20Tree.py) — Self-balancing AVL tree with insertion, deletion, and search (`AVLNode`, `AVLTree`)
  - [Graph.py](./LLM%20for%20Coding/Graph.py) — Directed/undirected graph representation and adjacency operations (`Graph`)
  - [Hash Table and Map.py](./LLM%20for%20Coding/Hash%20Table%20and%20Map.py) — URL text download and word-frequency counting using dictionaries/counters
- **Assignment — Travel & Flight Optimization App (TravelOptima Inc.):**
  - [C1M3_Assignment.ipynb](./LLM%20for%20Coding/C1M3_Assignment.ipynb) & [Exercise 1](./LLM%20for%20Coding/Exercise%201)
  - Includes graph/route optimization utilities ([utils.py](./LLM%20for%20Coding/Exercise%201/utils.py)), interactive tour widget server ([tour_widget_server.py](./LLM%20for%20Coding/Exercise%201/tour_widget_server.py)), CSV datasets (`data/`), frontend assets (`static/`, `templates/`), and unit tests ([unittests.py](./LLM%20for%20Coding/Exercise%201/unittests.py)).

### 2. [Testing and Debugging](./Testing%20and%20Debugging)
Performance benchmarking, security testing, debugging exercises, Python version migration, and dependency conflict resolution:
- **Performance Optimization:** [python_performance_optimization_experiments.ipynb](./Testing%20and%20Debugging/python_performance_optimization_experiments.ipynb) — Benchmarks and optimizes prime number generation, matrix multiplication, and Dijkstra's shortest-path algorithm.
- **Security & API Validation:** [security_testing_demo_original.ipynb](./Testing%20and%20Debugging/security_testing_demo_original.ipynb) — Flask + SQLAlchemy + Marshmallow user CRUD API demonstrating schema validation and password hashing (`werkzeug.security`).
- **Debugging Assignment (`Exercise 1`):** [C2M1_Assignment.ipynb](./Testing%20and%20Debugging/Exercise%201/C2M1_Assignment.ipynb) & [unittests.py](./Testing%20and%20Debugging/Exercise%201/unittests.py) — Palindrome checking, Dijkstra's algorithm, debugging a stack implementation, and fixing a buggy linked list.
- **Final Lab ([instructions.md](./Testing%20and%20Debugging/Final%20Lab/instructions.md)):**
  - **Part 1 ([assignment_part_1](./Testing%20and%20Debugging/Final%20Lab/assignment_part_1)):** Migrating `magic_summation.py` from Python 2 to Python 3 and verifying with `unittests.py`.
  - **Part 2 ([assignment_part_2](./Testing%20and%20Debugging/Final%20Lab/assignment_part_2)):** Resolving Python package dependency conflicts and debugging employee schedule processing scripts (`df_converter.py`, `gen_employee_schedule.py`, `internal_stats.py`).

### 3. [DB](./DB)
Database modeling, SQLite storage, and SQLAlchemy ORM workflows:
- **E-Commerce ORM Lab:** [main.ipynb](./DB/main.ipynb) with [ecommerce.db](./DB/ecommerce.db) and [sample_data.pkl](./DB/sample_data.pkl) — Defines `User`, `Product`, and `Order` SQLAlchemy models, seeds sample data, and queries records.
- **Social Network Database Assignment (`DB Lab`):** [C3M2_Assignment.ipynb](./DB/DB%20Lab/C3M2_Assignment.ipynb) — Relational database schema design, CSV ingestion ([members.csv](./DB/DB%20Lab/members.csv)), unit tests ([unittests.py](./DB/DB%20Lab/unittests.py)), and submission checks.

### 4. [Software Design Patterns](./Software%20Design%20Patterns)
Object-oriented Gang-of-Four design patterns applied with SQLite and financial time-series data:
- [C3M3_UGL_1.ipynb](./Software%20Design%20Patterns/C3M3_UGL_1.ipynb) & [company_database.db](./Software%20Design%20Patterns/company_database.db) — Implements the **Singleton Pattern** (`DatabaseConnection`) and **Factory Pattern** (`CompanyFactory`, `Company`, `CryptoCompany`) to query and analyze company and cryptocurrency time-series metrics.

## Getting Started

1. Create and activate a Python virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell
   .\.venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```
2. Install dependencies for the module you want to run (for example, `DB/requirements.txt` or `Testing and Debugging/requirements.txt`):
   ```bash
   pip install -r "DB/requirements.txt"
   ```
3. Open the `.ipynb` notebooks in Jupyter / VS Code or run the `.py` scripts and `unittests.py` suites directly.

> **Note:** Local virtual environments (`.venv/`, `env1/`, `env2/`) and cache directories (`__pycache__/`, `.ipynb_checkpoints/`) are excluded via the repository `.gitignore`.
