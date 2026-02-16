# Python Calculator

A command-line interface (CLI) calculator with memory storage and calculation history tracking.

## Description

This is an interactive Python calculator that runs in your terminal. It supports basic arithmetic operations, advanced functions like square root and power operations, memory storage for values, and maintains a history of all calculations performed during the session.

## Features

### Operations
- **Addition** (`+`): Add two numbers
- **Subtraction** (`-`): Subtract two numbers
- **Multiplication** (`*`): Multiply two numbers
- **Division** (`/`): Divide two numbers (with zero division protection)
- **Power** (`**`): Raise a number to a power
- **Square Root** (`sqrt`): Calculate the square root of a number

### Memory Functions
- **Memory Store** (`ms`): Store a value in memory
- **Memory Recall** (`mr`): Retrieve the stored value from memory
- **Memory Clear** (`mc`): Clear the memory (reset to 0)

### History Tracking
- Automatically tracks all calculation results
- View complete calculation history with the `history` command
- History persists throughout the session

## Installation

1. Clone the repository:
```bash
git clone https://github.com/FredyVlad/Test2
cd Test2
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Start the calculator:
```bash
python main.py
```

### Example Expressions

Once the calculator is running, you can enter expressions:

```
calc> 2 + 3
Result: 5.0

calc> 10 / 5
Result: 2.0

calc> sqrt 16
Result: 4.0

calc> 3 ** 2
Result: 9.0

calc> 15 - 7
Result: 8.0

calc> 6 * 4
Result: 24.0
```

## Commands Reference

| Command | Description | Example |
|---------|-------------|---------|
| `help` | Display available commands and usage information | `help` |
| `history` | Show all calculation results from the current session | `history` |
| `ms <value>` | Store a value in memory | `ms 42` |
| `mr` | Recall the value stored in memory | `mr` |
| `mc` | Clear the memory | `mc` |
| `quit` or `exit` | Exit the calculator | `quit` |

## Testing

Run the test suite using pytest:
```bash
pytest
```

The test suite covers:
- Basic arithmetic operations (addition, subtraction, multiplication, division)
- Advanced functions (power, square root)
- Memory operations (store, recall, clear)
- History tracking
- Edge cases (division by zero, negative square roots)

## Project Structure

```
.
├── README.md                 # Project documentation
├── requirements.txt          # Python dependencies
├── main.py                   # CLI interface and REPL loop
├── calculator.py             # Calculator class with core logic
└── tests/
    ├── __init__.py
    └── test_calculator.py    # Test suite
```

## License

This project is available for educational and personal use.
