import sys

def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
  if b == 0:
    raise ValueError("Error: Division by zero is not allowed.")
  return a / b


def get_number(prompt):
  while True:
    try:
      return float(input(prompt))
    except ValueError:
      print("Invalid input! Please enter a valid number.")


def main():
  print("========================================")
  print("         Python CLI Calculator          ")
  print("========================================")
  
  operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
  }
  
  while True:
    print("\nAvailable Operations: + - * /")
    op = input("Choose operation (or type 'exit' to quit): ").strip().lower()
    
    if op == "exit":
      print("Exiting calculator. Goodbye!")
      sys.exit()
    
    if op not in operations:
      print("Invalid operation! Please select +, -, *, or /.")
      continue
    
    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")
    
    try:
      result = operations[op](num1, num2)
      print(f"--> Result: {num1} {op} {num2} = {result}")
    except ValueError as e:
            print(f"--> {e}")

if __name__ == "__main__":
    main()