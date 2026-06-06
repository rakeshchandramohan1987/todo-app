class CalculatorUI:
    def __init__(self):
        self.display = ""

    def display_result(self, result):
        self.display = str(result)
        print(self.display)

    def handle_button_press(self, button_value):
        if button_value == "C":
            self.display = ""
        elif button_value.isdigit():
            self.display += button_value
        elif button_value in ["+", "-", "*", "/"]:
            try:
                a = float(self.display)
                b = 0.0
                op = button_value
                if self.display != "":
                    b = float(self.display[1:])
                    if op == "+":
                        result = add(a, b)
                    elif op == "-":
                        result = subtract(a, b)
                    elif op == "*":
                        result = multiply(a, b)
                    elif op == "/":
                        try:
                            result = divide(a, b)
                        except ValueError as e:
                            self.display = str(e)
                    else:
                        print("Invalid operation")
                else:
                    print("Please enter a number first")
            finally:
                self.display_result(result)

    def get_input(self):
        return self.display
