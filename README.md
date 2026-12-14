# Python Beginning

My notes and practice code while learning Python. The goal is to build a solid
Python foundation before moving on to NumPy, pandas and machine learning.

Every lesson is a small, runnable script with comments. Every exercise is a
complete mini-program written after the matching lessons.

## Repository structure

```
python-lessons-and-exercises/
├── Lessons/       # one folder per topic, scripts with explanatory comments
├── Exercises/     # practice programs, from easy to harder
├── pyproject.toml # project metadata and dependencies
└── uv.lock        # locked dependency versions
```

## Getting started

This project uses [uv](https://docs.astral.sh/uv/) and targets Python `>=3.13`.

```bash
git clone https://github.com/Huseynov-Huseyn/python-lessons-and-exercises.git
cd python-lessons-and-exercises
uv sync
uv run python Lessons/17Functions/DefaultArguments.py
```

`uv sync` installs the project dependencies defined in `pyproject.toml`: `matplotlib` (used in
`Lessons/16RandomNumbers`) and `pygame` (used in `Exercises/28AlarmClock`).

## Lessons

| #  | Topic                                                                                                                                                                                                                                                          |
|----|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1  | Beginning (first program, `print`)                                                                                                                                                                                                                             |
| 2  | Variables and data types                                                                                                                                                                                                                                       |
| 3  | Type casting                                                                                                                                                                                                                                                   |
| 4  | User input                                                                                                                                                                                                                                                     |
| 5  | Arithmetic, math and membership operators                                                                                                                                                                                                                      |
| 6  | `if` statements                                                                                                                                                                                                                                                |
| 7  | Logical operators                                                                                                                                                                                                                                              |
| 8  | Conditional expressions (ternary operator)                                                                                                                                                                                                                     |
| 9  | String methods                                                                                                                                                                                                                                                 |
| 10 | String indexing and slicing                                                                                                                                                                                                                                    |
| 11 | Format specifiers                                                                                                                                                                                                                                              |
| 12 | Loops: `for`, `while`, nested loops                                                                                                                                                                                                                            |
| 13 | Collections: list, set, tuple, list comprehension, RAM & lookup benchmark                                                                                                                                                                                      |
| 14 | Two-dimensional collections                                                                                                                                                                                                                                    |
| 15 | Dictionaries                                                                                                                                                                                                                                                   |
| 16 | Random numbers and Gaussian distribution                                                                                                                                                                                                                       |
| 17 | Functions: default, keyword and arbitrary arguments (`*args`, `**kwargs`)                                                                                                                                                                                      |
| 18 | Iterables: comprehensions, generators, custom iterators                                                                                                                                                                                                        |
| 19 | `match` / `case` statement                                                                                                                                                                                                                                     |
| 20 | Modules                                                                                                                                                                                                                                                        |
| 21 | Variable scope and the LEGB rule                                                                                                                                                                                                                               |
| 22 | `if __name__ == "__main__"`                                                                                                                                                                                                                                    |
| 23 | Object-oriented programming: classes, class variables, inheritance, composition, dataclasses, decorators, encapsulation, magic methods, `@property`, MRO, class & static methods, multiple inheritance, `super()`, polymorphism, duck typing, abstract classes |
| 24 | Exception handling: `try` / `except` / `else` / `finally`, `raise` & re-raise, EAFP vs LBYL, exception chaining, custom exception classes                                                                                                                      |
| 25 | File handling: file detection, reading & writing (TXT, CSV, JSON), `pathlib`, `shutil`                                                                                                                                                                         |
| 26 | Dates and times: `date`, `time`, `datetime`, `timedelta`, `timezone`, `ZoneInfo`, ISO formatting                                                                                                                                                               |
| 27 | Multithreading: `Thread`, daemon threads, `ThreadPoolExecutor`, `Lock`, race conditions, producer-consumer (`Queue`, `Event`), `Semaphore`, `Timer`, `Barrier`                                                                                                 |

## Exercises

| #  | Exercise                                                                                                                                                                                |
|----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1  | Mad Libs game                                                                                                                                                                           |
| 2  | Calculator                                                                                                                                                                              |
| 3  | Temperature and weight converters                                                                                                                                                       |
| 4  | Input validation                                                                                                                                                                        |
| 5  | Compound interest calculator                                                                                                                                                            |
| 6  | Countdown timer and stopwatch                                                                                                                                                           |
| 7  | Hollow rectangle                                                                                                                                                                        |
| 8  | Pyramid and diamond                                                                                                                                                                     |
| 9  | Shopping cart                                                                                                                                                                           |
| 10 | Quiz game                                                                                                                                                                               |
| 11 | Concession stand                                                                                                                                                                        |
| 12 | Collections and dictionaries: favorite fruits, student grades, unique numbers, word counter *(tasks 5–8: phone book, group by length, inventory manager, anagram groups — prompt only)* |
| 13 | Random: dice roller, number guessing, rock paper scissors                                                                                                                               |
| 14 | Banking program (ATM)                                                                                                                                                                   |
| 15 | Slot machine                                                                                                                                                                            |
| 16 | Encryption                                                                                                                                                                              |
| 17 | Hangman                                                                                                                                                                                 |
| 18 | Tic-Tac-Toe (player vs. computer)                                                                                                                                                       |
| 19 | Blackjack *(prompt only)*                                                                                                                                                               |
| 20 | Book class (OOP basics, class variables, `__str__`)                                                                                                                                     |
| 21 | Exception handling basics (age & phone number validation)                                                                                                                               |
| 22 | Student grade management (`@property`, `@classmethod`, custom exception)                                                                                                                |
| 23 | Animals hierarchy (`ABC`, inheritance, polymorphism, magic methods)                                                                                                                     |
| 24 | Banking system (OOP, custom exceptions, checking & savings accounts, interactive CLI)                                                                                                   |
| 25 | Student records processor (CSV, TXT, JSON, append-only log)                                                                                                                             |
| 26 | Contact book (JSON, TXT, CSV parsing, deduplication & city summary)                                                                                                                     |
| 27 | Expense tracker (CSV validation, monthly budgets, atomic JSON, formatted text report)                                                                                                   |
| 28 | Alarm clock (`datetime` + `pygame` audio playback)                                                                                                                                      |
| 29 | Parallel job runner & benchmark (`ThreadPoolExecutor`, `as_completed`, `future.result`, UTC timestamps)                                                                                 |
| 30 | Rate-limited worker pool & thread-safe counter (`BoundedSemaphore`, `Lock`, `ThreadPoolExecutor`) *(prompt only)*                                                                       |
| 31 | Multi-worker producer-consumer log pipeline (`Queue`, `Event`, `Lock`, `ZoneInfo`, atomic JSON) *(prompt only)*                                                                         |

## Notes

- Code is written for learning, so comments (and `Notes.md` in `Lessons/27Multithreading`) explain the idea behind each
  topic.
- Recent exercises (`Exercises/26`–`31`) build paths with `pathlib` relative to `__file__`, so they can be run from any
  directory; some earlier multi-file OOP/module scripts assume running from their own folder.

## License

See the [LICENSE](LICENSE) file.
