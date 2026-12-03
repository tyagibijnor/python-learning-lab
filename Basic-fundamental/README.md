# Python Fundamentals Lab

A beginner-friendly collection of Python examples. The goal is to understand one concept at a time, run the code, experiment with values, and observe the output.

## Requirements

- Python 3.10 or newer
- Core examples use Python's standard library.
- The separate `FileHandling/file_handling.py` example imports the repository-level `config.py`, which uses `python-dotenv`.

Check your Python version:

```bash
python --version
```

## Folder structure

```text
Basic-fundamental/
├── 01_variables_and_input.py
├── 02_conditionals.py
├── 03_loops.py
├── 04_data_structures.py
├── 05_list_and_tuple_operations.py
├── 06_dictionaries.py
├── 08_lambda_map_filter.py
├── 09_file_handling.py
├── 11_tests.py
├── functions.py
├── practice_exercises.py
├── data/
│   ├── example.txt
│   ├── fruits.txt
│   ├── person.txt
│   └── README.md
├── FileHandling/
│   ├── file_handling.py
│   ├── newtest.txt
│   ├── sample.txt
│   └── test-file-handling.py
├── Regular_Expression/
│   ├── quantifiers.py
│   ├── regex_practice_cleaned.py
│   ├── reg_metachar.py
│   ├── regular_expression.py
│   └── regular-expression-special.py
└── README.md
```

## How to run

Open a terminal in this folder and run one file at a time:

```bash
python 01_variables_and_input.py
python 02_conditionals.py
python 03_loops.py
python 09_file_handling.py
```

The file-handling example locates its sample files relative to its own location in the `data/` folder.

## Run the tests

```bash
python -m unittest 11_tests -v
```

The tests use Python's built-in `unittest` library.

## Learning guide

| File or folder | Topic |
|---|---|
| `01_variables_and_input.py` | Variables, input, type conversion and f-strings |
| `02_conditionals.py` | Conditions, comparisons and logical decisions |
| `03_loops.py` | For loops, while loops, range, break and continue |
| `04_data_structures.py` | Lists, tuples, sets, dictionaries and strings |
| `05_list_and_tuple_operations.py` | Collection methods, slicing, unpacking and enumerate |
| `06_dictionaries.py` | Dictionary methods, updates and comprehensions |
| `functions.py` | Parameters, default arguments, `*args`, `**kwargs` and return values |
| `08_lambda_map_filter.py` | Lambda, map, filter, sorted and reduce |
| `09_file_handling.py` | File reading, writing, appending and pathlib |
| `FileHandling/` | File modes, manual file handling, context managers and exceptions |
| `Regular_Expression/` | Regex character classes, quantifiers, metacharacters and special sequences |
| `practice_exercises.py` | Cart totals, palindrome and password validation |
| `11_tests.py` | Automated testing with unittest |

## Beginner notes

- `input()` returns a string. Convert it using `int()` or `float()` before numeric calculations.
- A list can be changed after creation; a tuple cannot be changed item-by-item.
- A set stores unique values and does not support positional indexing.
- A dictionary stores key-value pairs. Use `.get()` when a key may not exist.
- `return` sends a result back to the caller; `print()` displays a value.
- `with open(...)` closes a file automatically, even if an error occurs inside the block.
- `range(start, stop)` does not include `stop`.
- A lambda is useful for a short expression. Prefer `def` when logic needs several steps or a clear name.
- The password checker is a learning exercise, not a complete production security policy.

## Suggested practice routine

1. Read the example and predict its output.
2. Run the file.
3. Change one input or value and run it again.
4. Explain the result in your own words.
5. Add one small example of your own.
6. Run the tests after changing functions.

Keep the examples small. The objective is to understand Python fundamentals, not to use advanced patterns too early.
