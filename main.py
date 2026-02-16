"""Interactive CLI calculator interface."""

import re
from calculator import Calculator


def main():
    """Main function with REPL loop for interactive calculator."""
    calc = Calculator()

    # Print welcome banner
    print("=" * 50)
    print("  Welcome to the Interactive Calculator!")
    print("=" * 50)
    print("Type 'help' for available commands or 'quit' to exit.\n")

    while True:
        try:
            user_input = input("calc> ").strip()

            if not user_input:
                continue

            # Handle quit/exit commands
            if user_input.lower() in ['quit', 'exit']:
                print("Goodbye!")
                break

            # Handle help command
            if user_input.lower() == 'help':
                print("\nAvailable commands:")
                print("  - Expression: 2 + 3, 10 / 5, 3 ** 2")
                print("  - Operators: + (add), - (subtract), * (multiply), / (divide), ** (power)")
                print("  - sqrt <number>: Calculate square root (e.g., sqrt 16)")
                print("  - history: Show calculation history")
                print("  - ms <value>: Store value in memory")
                print("  - mr: Recall value from memory")
                print("  - mc: Clear memory")
                print("  - help: Show this help message")
                print("  - quit/exit: Exit the calculator\n")
                continue

            # Handle history command
            if user_input.lower() == 'history':
                if calc.history:
                    print("\nCalculation History:")
                    for idx, result in enumerate(calc.history, 1):
                        print(f"  {idx}. {result}")
                    print()
                else:
                    print("No history available.\n")
                continue

            # Handle memory recall
            if user_input.lower() == 'mr':
                value = calc.memory_recall()
                print(f"Memory: {value}\n")
                continue

            # Handle memory clear
            if user_input.lower() == 'mc':
                calc.memory_clear()
                print("Memory cleared.\n")
                continue

            # Handle memory store
            if user_input.lower().startswith('ms '):
                try:
                    value = float(user_input[3:].strip())
                    calc.memory_store(value)
                    print(f"Stored {value} in memory.\n")
                except ValueError:
                    print("Error: Invalid value for memory store.\n")
                continue

            # Handle sqrt command
            if user_input.lower().startswith('sqrt '):
                try:
                    value = float(user_input[5:].strip())
                    result = calc.sqrt(value)
                    print(f"Result: {result}\n")
                except ValueError as e:
                    print(f"Error: {e}\n")
                except Exception as e:
                    print(f"Error: Invalid input for sqrt.\n")
                continue

            # Handle mathematical expressions
            # Match patterns like: number operator number
            # Support operators: +, -, *, /, **
            expr_pattern = r'^(-?\d+\.?\d*)\s*([\+\-\*/]|\*\*)\s*(-?\d+\.?\d*)$'
            match = re.match(expr_pattern, user_input)

            if match:
                num1 = float(match.group(1))
                operator = match.group(2)
                num2 = float(match.group(3))

                try:
                    if operator == '+':
                        result = calc.add(num1, num2)
                    elif operator == '-':
                        result = calc.subtract(num1, num2)
                    elif operator == '*':
                        result = calc.multiply(num1, num2)
                    elif operator == '/':
                        result = calc.divide(num1, num2)
                    elif operator == '**':
                        result = calc.power(num1, num2)

                    print(f"Result: {result}\n")
                except ZeroDivisionError as e:
                    print(f"Error: {e}\n")
                except Exception as e:
                    print(f"Error: {e}\n")
            else:
                print("Error: Invalid expression. Type 'help' for usage information.\n")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except EOFError:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()
