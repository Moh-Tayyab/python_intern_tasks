# Python Intern Tasks

Solutions for the Python Intern position test with three algorithmic challenges.

## Project Structure

```
python_intern_tasks/
├── src/
│   ├── __init__.py
│   ├── calculator.py      # Task 1: Simple Calculator
│   ├── primes.py          # Task 2: Prime Numbers Finder
│   └── longest_substring.py # Task 3: Longest Substring
├── tests/
│   ├── __init__.py
│   ├── test_calculator.py
│   ├── test_primes.py
│   └── test_longest_substring.py
├── requirements.txt
└── README.md
```

## Tasks Completed

### Task 1: Build a Simple Calculator (15 points)
- Command-line calculator with add, subtract, multiply, divide operations
- Comprehensive error handling for invalid inputs and division by zero
- Clean class-based implementation with unit tests

### Task 2: Write a Python Function to Find Prime Numbers (20 points)
- `find_primes(n)` returns all primes less than n
- Optimized using Sieve of Eratosthenes algorithm (O(n log log n))
- Additional helper functions: `is_prime()`, `count_primes()`

### Task 3: Solve a Real-World Algorithm Problem (30 points)
- `longest_substring(s)` finds length of longest substring without repeating chars
- Efficient sliding window technique (O(n) time complexity)
- Extended functionality with `longest_substring_with_result()`

## Installation

```bash
# Clone the repository
git clone https://github.com/Moh-Tayyab/python-intern-tasks.git
cd python-intern-tasks

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Calculator
```bash
python -m src.calculator
```

### Prime Numbers
```bash
python -m src.primes 100
# Output: Found 25 primes less than 100: [2, 3, 5, 7, 11, ...]
```

### Longest Substring
```bash
python -m src.longest_substring "abcabcbb"
# Output: Length: 3, Substring: 'abc'
```

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_calculator.py -v
```

## Code Quality

- Type hints for all function signatures
- Comprehensive docstrings with examples
- Clean, readable code following PEP 8 guidelines
- Unit tests with pytest covering edge cases

## Author

Python Intern Candidate

## License

MIT License