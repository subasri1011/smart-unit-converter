# Smart Unit Converter (Command Line)

A Python command-line program for converting length, weight, and temperature. It validates user input and displays friendly errors instead of crashing.

## Features

- **Length:** km, m, cm, inch
- **Weight:** kg, g, lb
- **Temperature:** C, F, K
- Handles non-numeric values, unknown units, and temperatures below absolute zero.
- Allows repeated conversions or quitting.
- Includes automated tests using `pytest`.

## Requirements

- Python 3.8+
- pytest (for running tests)

## Run the converter

Open a terminal in this project folder and run:

```bash
python converter.py
```

## Run the tests

Install pytest if needed:

```bash
python -m pip install pytest
```

Then run:

```bash
python -m pytest
```

## Sample session

```text
=== Smart Unit Converter ===

Choose a category:
1. Length
2. Weight
3. Temperature
4. Quit
Your choice: 3
Temperature units: C, F, K
Enter value: abc
Please enter a valid number (for example, 12 or 3.5).
Enter value: 100
Convert from: C
Convert to: F
100 C = 212 F
Convert again? (y/n): y

Choose a category:
1. Length
2. Weight
3. Temperature
4. Quit
Your choice: 4
Goodbye!
```

## Project structure

```text
smart_unit_converter/
├── converter.py
├── README.md
└── tests/
    └── test_converter.py
```

## Publish to GitHub

1. Create a **public** repository on GitHub, for example `smart-unit-converter`.
2. Open a terminal in this project folder.
3. Run the following commands (replace the URL with your repository URL):

```bash
git init
git add converter.py tests/test_converter.py README.md
git commit -m "Add smart unit converter"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/smart-unit-converter.git
git push -u origin main
```
