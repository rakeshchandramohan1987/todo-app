from src.calculator import add, subtract, multiply, divide
from src.ui import CalculatorUI

def main():
    ui = CalculatorUI()
    while True:
        user_input = input("Enter expression (or 'q' to quit): ")
        if user_input.lower() == "q":
            break
        try:
            result = eval(user_input)
            print(result)
        except Exception as e:
            print(str(e))
        ui.handle_button_press(user_input)

if __name__ == "__main__":
    main()
