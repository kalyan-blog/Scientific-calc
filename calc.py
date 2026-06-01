import tkinter as tk
import math

# Reuse the mathematical functions from the previous code
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def power(x, y):
    return math.pow(x, y)

def square_root(x):
    if x < 0:
        return "Error! Invalid input for square root."
    return math.sqrt(x)

def sine(x):
    return math.sin(math.radians(x))

def cosine(x):
    return math.cos(math.radians(x))

def tangent(x):
    # Tangent is undefined at 90 + n*180 degrees
    if (x % 180 == 90) or (x % 180 == -90):
        return "Error! Tangent undefined."
    return math.tan(math.radians(x))

def factorial(x):
    if x < 0 or x != int(x):
        return "Error! Factorial of non-negative integer only."
    return math.factorial(int(x))

def log_base_e(x):
    if x <= 0:
        return "Error! Logarithm of non-positive number."
    return math.log(x)

def log_base_10(x):
    if x <= 0:
        return "Error! Logarithm of non-positive number."
    return math.log10(x)

# ============================================================================
# ADVANCED SCIENTIFIC CALCULATOR REQUIREMENTS (MATHEMATICIAN'S ROADMAP)
# ============================================================================
# As a mathematician, a truly advanced scientific calculator requires 
# the following features to be fully functional for rigorous academic work:
# 
# 1. Constants:
#    - pi (π), Euler's number (e), Golden Ratio (φ)
# 
# 2. Advanced Trigonometry & Modes:
#    - Inverse trigonometric functions (asin, acos, atan)
#    - Hyperbolic functions (sinh, cosh, tanh) and their inverses
#    - Angle mode togglist: Degrees / Radians / Gradians (DRG button)
# 
# 3. Probability & Combinatorics:
#    - Permutations (nPr) and Combinations (nCr)
#    - Random number generation (rand, randn)
# 
# 4. Roots and Powers:
#    - nth Root (y√(x))
#    - Dedicated Squares (x^2), Cubes (x^3), and Inverses (1/x)
#    - Exponential function (e^x) and Power of 10 (10^x)
# 
# 5. Base-N & Bitwise Operations for Computer Science logic:
#    - Binary, Octal, Decimal, Hexadecimal conversions
#    - Bitwise AND, OR, XOR, NOT, Logical shifts
# 
# 6. Memory Workspace:
#    - Memory Store (MS), Memory Clear (MC), Memory Recall (MR), M+, M-
# 
# 7. Advanced Syntax & Expression Parsing (Crucial):
#    - Parentheses handling '(', ')' for ensuring PEMDAS / BODMAS priority.
#    - True expression tokenization (like Shunting-yard algorithm or AST),
#      instead of relying heavily on Python's raw `eval()`.
# ============================================================================

class ScientificCalculatorGUI:
    def __init__(self, master):
        self.master = master
        master.title("Scientific Calculator")
        master.configure(bg="#202020")
        master.geometry("450x650")

        self.equation = tk.StringVar()
        self.expression = ""

        # LCD Screen style display
        self.result_display = tk.Entry(master, textvariable=self.equation, justify='right', 
                                       font=('Consolas', 36, 'bold'), bg="#8f9f7f", fg="black", bd=10, relief="sunken")
        self.result_display.grid(row=0, column=0, columnspan=5, ipadx=8, ipady=20, pady=25, padx=15, sticky='nsew')
        self.equation.set("0")

        # Configure grid weights so buttons expand proportionally
        master.grid_rowconfigure(0, weight=0)
        for i in range(1, 6):
            master.grid_rowconfigure(i, weight=1)
        for i in range(5):
            master.grid_columnconfigure(i, weight=1)

        self.create_buttons()
        
        # Bind keyboard events
        self.master.bind('<Key>', self.key_press)
        # Prevent the entry widget from accepting text directly to avoid double input
        self.result_display.bind('<Key>', lambda e: 'break')

    def key_press(self, event):
        key = event.char
        keysym = event.keysym

        if key in '0123456789.+-*/!':
            self.button_click(key)
        elif key == '^':
            self.button_click('x^y')
        elif key.lower() == 'c' or keysym == 'Escape':
            self.button_click('C')
        elif keysym == 'Return' or keysym == 'KP_Enter' or key == '=':
            self.button_click('=')
        elif keysym == 'BackSpace':
            self.expression = self.expression[:-1]
            if not self.expression:
                self.equation.set("0")
            else:
                self.equation.set(self.expression)

    def create_buttons(self):
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3), ('C', 1, 4),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3), ('sqrt', 2, 4),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3), ('x^y', 3, 4),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3), ('!', 4, 4),
            ('sin', 5, 0), ('cos', 5, 1), ('tan', 5, 2), ('ln', 5, 3), ('log10', 5, 4)
        ]

        for (text, row, col) in buttons:
            btn_bg = '#333333'
            btn_fg = 'white'
            
            if text in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '.']:
                btn_bg = '#ffffff'
                btn_fg = '#000000'
            elif text in ['+', '-', '*', '/', 'x^y']:
                btn_bg = '#ff9f0a'
            elif text == '=':
                btn_bg = '#007aff'
            elif text == 'C':
                btn_bg = '#ff453a'
                
            button = tk.Button(self.master, text=text, font=('Arial', 18, 'bold'), 
                               command=lambda t=text: self.button_click(t),
                               bg=btn_bg, fg=btn_fg, bd=2, relief='raised',
                               activebackground='#aaaaaa')
            button.grid(row=row, column=col, sticky='nsew', padx=4, pady=4)

    def button_click(self, text):
        current_expression = self.expression

        if text == 'C':
            self.expression = ""
            self.equation.set("0")
        elif text == '=':
            try:
                # Evaluate simple arithmetic expressions directly
                if all(op not in current_expression for op in ['sin', 'cos', 'tan', 'sqrt', 'log', 'ln', '!']):
                    result = str(eval(current_expression))
                else:
                    # For scientific functions, we'll need a more robust parser or specific logic
                    # For simplicity, we'll try to evaluate directly if possible or indicate complex operations
                    # A full parser for arbitrary scientific expressions is complex for a simple GUI example
                    
                    # This is a simplified approach, a real calculator would use a proper expression parser
                    if 'sqrt(' in current_expression:
                        val_str = current_expression.split('sqrt(')[1].split(')')[0]
                        val = float(val_str)
                        result = str(square_root(val))
                    elif 'sin(' in current_expression:
                        val_str = current_expression.split('sin(')[1].split(')')[0]
                        val = float(val_str)
                        result = str(sine(val))
                    elif 'cos(' in current_expression:
                        val_str = current_expression.split('cos(')[1].split(')')[0]
                        val = float(val_str)
                        result = str(cosine(val))
                    elif 'tan(' in current_expression:
                        val_str = current_expression.split('tan(')[1].split(')')[0]
                        val = float(val_str)
                        result = str(tangent(val))
                    elif 'ln(' in current_expression:
                        val_str = current_expression.split('ln(')[1].split(')')[0]
                        val = float(val_str)
                        result = str(log_base_e(val))
                    elif 'log10(' in current_expression:
                        val_str = current_expression.split('log10(')[1].split(')')[0]
                        val = float(val_str)
                        result = str(log_base_10(val))
                    elif '!' in current_expression:
                        val_str = current_expression.split('!')[0]
                        val = float(val_str)
                        result = str(factorial(val))
                    elif '^' in current_expression:
                        base_str, exp_str = current_expression.split('^')
                        base = float(base_str)
                        exp = float(exp_str)
                        result = str(power(base, exp))
                    else:
                        result = str(eval(current_expression))

                self.expression = result
                self.equation.set(result)
            except Exception as e:
                self.expression = ""
                self.equation.set("Error")
                print(f"Calculation Error: {e}")
        elif text == 'sqrt':
            self.expression += "sqrt("
            self.equation.set(self.expression)
        elif text == 'sin':
            self.expression += "sin("
            self.equation.set(self.expression)
        elif text == 'cos':
            self.expression += "cos("
            self.equation.set(self.expression)
        elif text == 'tan':
            self.expression += "tan("
            self.equation.set(self.expression)
        elif text == 'ln':
            self.expression += "ln("
            self.equation.set(self.expression)
        elif text == 'log10':
            self.expression += "log10("
            self.equation.set(self.expression)
        elif text == '!': # Factorial is typically postfix
            if current_expression and current_expression[-1].isdigit(): # Ensure number before '!'
                self.expression += text
            else:
                self.equation.set("Error") # Display error if '!' is placed incorrectly
            self.equation.set(self.expression)
        elif text == 'x^y':
            self.expression += "^"
            self.equation.set(self.expression)
        else:
            if self.equation.get() == "0" and text != '.': # Clear initial '0' unless it's a decimal point
                self.expression = text
            else:
                self.expression += text
            self.equation.set(self.expression)

# Create the main window and run the GUI
root = tk.Tk()
calculator = ScientificCalculatorGUI(root)
root.mainloop()