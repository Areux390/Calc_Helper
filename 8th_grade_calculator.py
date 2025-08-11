"""
8th Grade Calculator for TI-84 Plus CE Python
A comprehensive tool with calculators, formulas, conversions, and definitions
"""

import ti_system as ti
import ti_draw as draw
import math
import time

# Color definitions for TI-84 Plus CE
BLACK = 0
WHITE = 1
RED = 2
GREEN = 3
BLUE = 4
YELLOW = 5
MAGENTA = 6
CYAN = 7
ORANGE = 8
PURPLE = 9

class EighthGradeCalculator:
    def __init__(self):
        self.screen_width = 320
        self.screen_height = 240
        self.current_menu = "main"
        self.history = []
        
    def clear_screen(self, color=BLACK):
        """Clear the screen with specified color"""
        draw.set_color(color)
        draw.fill_rect(0, 0, self.screen_width, self.screen_height)
        
    def draw_text_centered(self, text, y, color=WHITE, size=1):
        """Draw centered text"""
        draw.set_color(color)
        text_width = len(text) * 6 * size
        x = (self.screen_width - text_width) // 2
        draw.text(x, y, text, size)
        
    def draw_button(self, x, y, width, height, text, color=BLUE, text_color=WHITE):
        """Draw a button with text"""
        draw.set_color(color)
        draw.fill_rect(x, y, width, height)
        draw.set_color(BLACK)
        draw.rect(x, y, width, height)
        
        # Center text in button
        text_width = len(text) * 6
        text_x = x + (width - text_width) // 2
        text_y = y + (height - 8) // 2
        draw.set_color(text_color)
        draw.text(text_x, text_y, text)
        
    def draw_title(self, title):
        """Draw the main title"""
        self.clear_screen(BLUE)
        draw.set_color(YELLOW)
        draw.text(10, 10, "8th Grade Calculator", 2)
        draw.set_color(WHITE)
        draw.text(10, 35, title, 1)
        
    def main_menu(self):
        """Display the main menu"""
        self.current_menu = "main"
        self.draw_title("Main Menu")
        
        buttons = [
            ("Math Tools", 50, 60, 220, 25),
            ("Formulas", 50, 90, 220, 25),
            ("Conversions", 50, 120, 220, 25),
            ("Definitions", 50, 150, 220, 25),
            ("History", 50, 180, 220, 25),
            ("Exit", 50, 210, 220, 25)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, GREEN if text == "Exit" else BLUE)
            
        return self.wait_for_selection(6)
    
    def math_tools_menu(self):
        """Display math tools menu"""
        self.current_menu = "math_tools"
        self.draw_title("Math Tools")
        
        buttons = [
            ("Pythagorean Theorem", 50, 60, 220, 20),
            ("Slope Calculator", 50, 85, 220, 20),
            ("Area Calculator", 50, 110, 220, 20),
            ("Volume Calculator", 50, 135, 220, 20),
            ("Percent Calculator", 50, 160, 220, 20),
            ("Scientific Calculator", 50, 185, 220, 20),
            ("Back", 50, 210, 220, 20)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, RED if text == "Back" else BLUE)
            
        return self.wait_for_selection(7)
    
    def formulas_menu(self):
        """Display formulas menu"""
        self.current_menu = "formulas"
        self.draw_title("Formulas Reference")
        
        buttons = [
            ("Geometry Formulas", 50, 60, 220, 20),
            ("Algebra Formulas", 50, 85, 220, 20),
            ("Statistics Formulas", 50, 110, 220, 20),
            ("Physics Formulas", 50, 135, 220, 20),
            ("Chemistry Formulas", 50, 160, 220, 20),
            ("Back", 50, 210, 220, 20)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, RED if text == "Back" else BLUE)
            
        return self.wait_for_selection(6)
    
    def conversions_menu(self):
        """Display conversions menu"""
        self.current_menu = "conversions"
        self.draw_title("Unit Conversions")
        
        buttons = [
            ("Length Conversions", 50, 60, 220, 20),
            ("Area Conversions", 50, 85, 220, 20),
            ("Volume Conversions", 50, 110, 220, 20),
            ("Weight Conversions", 50, 135, 220, 20),
            ("Temperature Conversions", 50, 160, 220, 20),
            ("Time Conversions", 50, 185, 220, 20),
            ("Back", 50, 210, 220, 20)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, RED if text == "Back" else BLUE)
            
        return self.wait_for_selection(7)
    
    def definitions_menu(self):
        """Display definitions menu"""
        self.current_menu = "definitions"
        self.draw_title("Math Definitions")
        
        buttons = [
            ("Geometry Terms", 50, 60, 220, 20),
            ("Algebra Terms", 50, 85, 220, 20),
            ("Statistics Terms", 50, 110, 220, 20),
            ("Number Theory", 50, 135, 220, 20),
            ("Functions", 50, 160, 220, 20),
            ("Back", 50, 210, 220, 20)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, RED if text == "Back" else BLUE)
            
        return self.wait_for_selection(6)
    
    def wait_for_selection(self, num_options):
        """Wait for user to select an option"""
        while True:
            if ti.get_key() == "up":
                return 1
            elif ti.get_key() == "down":
                return 2
            elif ti.get_key() == "enter":
                return 3
            elif ti.get_key() == "clear":
                return 0
            time.sleep(0.1)
    
    def get_number_input(self, prompt):
        """Get numeric input from user"""
        self.clear_screen(BLACK)
        draw.set_color(WHITE)
        draw.text(10, 100, prompt, 1)
        draw.text(10, 120, "Enter number:", 1)
        
        # Simple input simulation for TI-84
        # In real implementation, you'd use ti.get_input()
        return float(input())
    
    def pythagorean_theorem(self):
        """Calculate using Pythagorean theorem"""
        self.clear_screen(BLACK)
        draw.set_color(CYAN)
        draw.text(10, 20, "Pythagorean Theorem", 2)
        draw.set_color(WHITE)
        draw.text(10, 50, "a² + b² = c²", 1)
        
        a = self.get_number_input("Enter side a:")
        b = self.get_number_input("Enter side b:")
        
        c = math.sqrt(a**2 + b**2)
        
        self.clear_screen(BLACK)
        draw.set_color(GREEN)
        draw.text(10, 50, f"a = {a}", 1)
        draw.text(10, 70, f"b = {b}", 1)
        draw.text(10, 90, f"c = {c:.2f}", 1)
        draw.text(10, 120, "Press any key to continue", 1)
        
        self.add_to_history(f"Pythagorean: a={a}, b={b}, c={c:.2f}")
        ti.get_key()
    
    def slope_calculator(self):
        """Calculate slope between two points"""
        self.clear_screen(BLACK)
        draw.set_color(MAGENTA)
        draw.text(10, 20, "Slope Calculator", 2)
        draw.set_color(WHITE)
        draw.text(10, 50, "m = (y₂ - y₁) / (x₂ - x₁)", 1)
        
        x1 = self.get_number_input("Enter x₁:")
        y1 = self.get_number_input("Enter y₁:")
        x2 = self.get_number_input("Enter x₂:")
        y2 = self.get_number_input("Enter y₂:")
        
        if x2 - x1 == 0:
            slope = "undefined (vertical line)"
        else:
            slope = (y2 - y1) / (x2 - x1)
        
        self.clear_screen(BLACK)
        draw.set_color(GREEN)
        draw.text(10, 50, f"Point 1: ({x1}, {y1})", 1)
        draw.text(10, 70, f"Point 2: ({x2}, {y2})", 1)
        draw.text(10, 90, f"Slope = {slope}", 1)
        draw.text(10, 120, "Press any key to continue", 1)
        
        self.add_to_history(f"Slope: ({x1},{y1}) to ({x2},{y2}) = {slope}")
        ti.get_key()
    
    def area_calculator(self):
        """Calculate areas of different shapes"""
        self.clear_screen(BLACK)
        draw.set_color(ORANGE)
        draw.text(10, 20, "Area Calculator", 2)
        
        buttons = [
            ("Rectangle", 50, 60, 220, 20),
            ("Triangle", 50, 85, 220, 20),
            ("Circle", 50, 110, 220, 20),
            ("Trapezoid", 50, 135, 220, 20),
            ("Back", 50, 210, 220, 20)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, RED if text == "Back" else BLUE)
        
        choice = self.wait_for_selection(5)
        
        if choice == 1:  # Rectangle
            length = self.get_number_input("Enter length:")
            width = self.get_number_input("Enter width:")
            area = length * width
            shape = "Rectangle"
        elif choice == 2:  # Triangle
            base = self.get_number_input("Enter base:")
            height = self.get_number_input("Enter height:")
            area = 0.5 * base * height
            shape = "Triangle"
        elif choice == 3:  # Circle
            radius = self.get_number_input("Enter radius:")
            area = math.pi * radius**2
            shape = "Circle"
        elif choice == 4:  # Trapezoid
            a = self.get_number_input("Enter base 1:")
            b = self.get_number_input("Enter base 2:")
            height = self.get_number_input("Enter height:")
            area = 0.5 * (a + b) * height
            shape = "Trapezoid"
        else:
            return
        
        self.clear_screen(BLACK)
        draw.set_color(GREEN)
        draw.text(10, 50, f"Shape: {shape}", 1)
        draw.text(10, 70, f"Area = {area:.2f}", 1)
        draw.text(10, 120, "Press any key to continue", 1)
        
        self.add_to_history(f"Area {shape}: {area:.2f}")
        ti.get_key()
    
    def volume_calculator(self):
        """Calculate volumes of different shapes"""
        self.clear_screen(BLACK)
        draw.set_color(PURPLE)
        draw.text(10, 20, "Volume Calculator", 2)
        
        buttons = [
            ("Rectangular Prism", 50, 60, 220, 20),
            ("Cylinder", 50, 85, 220, 20),
            ("Sphere", 50, 110, 220, 20),
            ("Cone", 50, 135, 220, 20),
            ("Back", 50, 210, 220, 20)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, RED if text == "Back" else BLUE)
        
        choice = self.wait_for_selection(5)
        
        if choice == 1:  # Rectangular Prism
            length = self.get_number_input("Enter length:")
            width = self.get_number_input("Enter width:")
            height = self.get_number_input("Enter height:")
            volume = length * width * height
            shape = "Rectangular Prism"
        elif choice == 2:  # Cylinder
            radius = self.get_number_input("Enter radius:")
            height = self.get_number_input("Enter height:")
            volume = math.pi * radius**2 * height
            shape = "Cylinder"
        elif choice == 3:  # Sphere
            radius = self.get_number_input("Enter radius:")
            volume = (4/3) * math.pi * radius**3
            shape = "Sphere"
        elif choice == 4:  # Cone
            radius = self.get_number_input("Enter radius:")
            height = self.get_number_input("Enter height:")
            volume = (1/3) * math.pi * radius**2 * height
            shape = "Cone"
        else:
            return
        
        self.clear_screen(BLACK)
        draw.set_color(GREEN)
        draw.text(10, 50, f"Shape: {shape}", 1)
        draw.text(10, 70, f"Volume = {volume:.2f}", 1)
        draw.text(10, 120, "Press any key to continue", 1)
        
        self.add_to_history(f"Volume {shape}: {volume:.2f}")
        ti.get_key()
    
    def percent_calculator(self):
        """Calculate percentages"""
        self.clear_screen(BLACK)
        draw.set_color(YELLOW)
        draw.text(10, 20, "Percent Calculator", 2)
        
        buttons = [
            ("What is X% of Y?", 50, 60, 220, 20),
            ("X is what % of Y?", 50, 85, 220, 20),
            ("Increase/Decrease", 50, 110, 220, 20),
            ("Back", 50, 210, 220, 20)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, RED if text == "Back" else BLUE)
        
        choice = self.wait_for_selection(4)
        
        if choice == 1:  # What is X% of Y?
            percent = self.get_number_input("Enter percentage:")
            number = self.get_number_input("Enter number:")
            result = (percent / 100) * number
            self.clear_screen(BLACK)
            draw.set_color(GREEN)
            draw.text(10, 50, f"{percent}% of {number} = {result:.2f}", 1)
            
        elif choice == 2:  # X is what % of Y?
            part = self.get_number_input("Enter part:")
            whole = self.get_number_input("Enter whole:")
            result = (part / whole) * 100
            self.clear_screen(BLACK)
            draw.set_color(GREEN)
            draw.text(10, 50, f"{part} is {result:.1f}% of {whole}", 1)
            
        elif choice == 3:  # Increase/Decrease
            original = self.get_number_input("Enter original value:")
            new = self.get_number_input("Enter new value:")
            change = ((new - original) / original) * 100
            self.clear_screen(BLACK)
            draw.set_color(GREEN)
            if change > 0:
                draw.text(10, 50, f"Increase of {change:.1f}%", 1)
            else:
                draw.text(10, 50, f"Decrease of {abs(change):.1f}%", 1)
            draw.text(10, 70, f"Original: {original}", 1)
            draw.text(10, 90, f"New: {new}", 1)
        else:
            return
        
        draw.text(10, 120, "Press any key to continue", 1)
        ti.get_key()
    
    def scientific_calculator(self):
        """Basic scientific calculator"""
        self.clear_screen(BLACK)
        draw.set_color(CYAN)
        draw.text(10, 20, "Scientific Calculator", 2)
        
        expression = input("Enter expression: ")
        try:
            result = eval(expression)
            self.clear_screen(BLACK)
            draw.set_color(GREEN)
            draw.text(10, 50, f"Expression: {expression}", 1)
            draw.text(10, 70, f"Result: {result}", 1)
        except:
            draw.set_color(RED)
            draw.text(10, 50, "Invalid expression", 1)
        
        draw.text(10, 120, "Press any key to continue", 1)
        ti.get_key()
    
    def show_geometry_formulas(self):
        """Show geometry formulas"""
        self.clear_screen(BLACK)
        draw.set_color(ORANGE)
        draw.text(10, 10, "Geometry Formulas", 2)
        
        formulas = [
            "Rectangle Area: A = l × w",
            "Triangle Area: A = ½bh",
            "Circle Area: A = πr²",
            "Circle Circumference: C = 2πr",
            "Pythagorean Theorem: a² + b² = c²",
            "Volume of Cube: V = s³",
            "Volume of Cylinder: V = πr²h",
            "Volume of Sphere: V = 4/3πr³"
        ]
        
        y = 40
        for formula in formulas:
            draw.set_color(WHITE)
            draw.text(10, y, formula, 1)
            y += 20
        
        draw.text(10, 220, "Press any key to continue", 1)
        ti.get_key()
    
    def show_algebra_formulas(self):
        """Show algebra formulas"""
        self.clear_screen(BLACK)
        draw.set_color(MAGENTA)
        draw.text(10, 10, "Algebra Formulas", 2)
        
        formulas = [
            "Slope: m = (y₂-y₁)/(x₂-x₁)",
            "Point-Slope: y-y₁ = m(x-x₁)",
            "Slope-Intercept: y = mx + b",
            "Quadratic Formula: x = (-b±√(b²-4ac))/2a",
            "Distance Formula: d = √((x₂-x₁)²+(y₂-y₁)²)",
            "Midpoint Formula: M = ((x₁+x₂)/2, (y₁+y₂)/2)",
            "FOIL: (a+b)(c+d) = ac+ad+bc+bd"
        ]
        
        y = 40
        for formula in formulas:
            draw.set_color(WHITE)
            draw.text(10, y, formula, 1)
            y += 20
        
        draw.text(10, 220, "Press any key to continue", 1)
        ti.get_key()
    
    def length_conversions(self):
        """Length unit conversions"""
        self.clear_screen(BLACK)
        draw.set_color(GREEN)
        draw.text(10, 20, "Length Conversions", 2)
        
        value = self.get_number_input("Enter length value:")
        
        # Common length conversions
        meters = value
        feet = meters * 3.28084
        inches = meters * 39.3701
        yards = meters * 1.09361
        miles = meters * 0.000621371
        
        self.clear_screen(BLACK)
        draw.set_color(WHITE)
        draw.text(10, 40, f"{value} meters equals:", 1)
        draw.text(10, 60, f"{feet:.2f} feet", 1)
        draw.text(10, 80, f"{inches:.2f} inches", 1)
        draw.text(10, 100, f"{yards:.2f} yards", 1)
        draw.text(10, 120, f"{miles:.4f} miles", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def temperature_conversions(self):
        """Temperature unit conversions"""
        self.clear_screen(BLACK)
        draw.set_color(RED)
        draw.text(10, 20, "Temperature Conversions", 2)
        
        celsius = self.get_number_input("Enter temperature in Celsius:")
        
        fahrenheit = (celsius * 9/5) + 32
        kelvin = celsius + 273.15
        
        self.clear_screen(BLACK)
        draw.set_color(WHITE)
        draw.text(10, 40, f"{celsius}°C equals:", 1)
        draw.text(10, 60, f"{fahrenheit:.1f}°F", 1)
        draw.text(10, 80, f"{kelvin:.1f}K", 1)
        
        draw.text(10, 120, "Press any key to continue", 1)
        ti.get_key()
    
    def show_geometry_definitions(self):
        """Show geometry definitions"""
        self.clear_screen(BLACK)
        draw.set_color(ORANGE)
        draw.text(10, 10, "Geometry Definitions", 2)
        
        definitions = [
            "Acute Angle: < 90°",
            "Right Angle: = 90°",
            "Obtuse Angle: > 90°",
            "Complementary: sum = 90°",
            "Supplementary: sum = 180°",
            "Vertical Angles: equal",
            "Parallel Lines: never meet",
            "Perpendicular: meet at 90°"
        ]
        
        y = 40
        for definition in definitions:
            draw.set_color(WHITE)
            draw.text(10, y, definition, 1)
            y += 20
        
        draw.text(10, 220, "Press any key to continue", 1)
        ti.get_key()
    
    def show_algebra_definitions(self):
        """Show algebra definitions"""
        self.clear_screen(BLACK)
        draw.set_color(MAGENTA)
        draw.text(10, 10, "Algebra Definitions", 2)
        
        definitions = [
            "Variable: unknown value",
            "Coefficient: number × variable",
            "Constant: fixed number",
            "Term: part of expression",
            "Expression: math phrase",
            "Equation: math sentence",
            "Function: input → output",
            "Domain: input values",
            "Range: output values"
        ]
        
        y = 40
        for definition in definitions:
            draw.set_color(WHITE)
            draw.text(10, y, definition, 1)
            y += 20
        
        draw.text(10, 220, "Press any key to continue", 1)
        ti.get_key()
    
    def show_history(self):
        """Show calculation history"""
        self.clear_screen(BLACK)
        draw.set_color(YELLOW)
        draw.text(10, 10, "Calculation History", 2)
        
        if not self.history:
            draw.set_color(WHITE)
            draw.text(10, 100, "No calculations yet", 1)
        else:
            y = 40
            for i, entry in enumerate(self.history[-10:]):  # Show last 10
                draw.set_color(WHITE)
                draw.text(10, y, entry, 1)
                y += 15
        
        draw.text(10, 220, "Press any key to continue", 1)
        ti.get_key()
    
    def add_to_history(self, entry):
        """Add calculation to history"""
        self.history.append(entry)
        if len(self.history) > 20:  # Keep only last 20 entries
            self.history.pop(0)
    
    def run(self):
        """Main program loop"""
        while True:
            if self.current_menu == "main":
                choice = self.main_menu()
                if choice == 1:
                    self.current_menu = "math_tools"
                elif choice == 2:
                    self.current_menu = "formulas"
                elif choice == 3:
                    self.current_menu = "conversions"
                elif choice == 4:
                    self.current_menu = "definitions"
                elif choice == 5:
                    self.show_history()
                elif choice == 6:
                    break
                    
            elif self.current_menu == "math_tools":
                choice = self.math_tools_menu()
                if choice == 1:
                    self.pythagorean_theorem()
                elif choice == 2:
                    self.slope_calculator()
                elif choice == 3:
                    self.area_calculator()
                elif choice == 4:
                    self.volume_calculator()
                elif choice == 5:
                    self.percent_calculator()
                elif choice == 6:
                    self.scientific_calculator()
                elif choice == 7:
                    self.current_menu = "main"
                    
            elif self.current_menu == "formulas":
                choice = self.formulas_menu()
                if choice == 1:
                    self.show_geometry_formulas()
                elif choice == 2:
                    self.show_algebra_formulas()
                elif choice == 3:
                    # Statistics formulas
                    pass
                elif choice == 4:
                    # Physics formulas
                    pass
                elif choice == 5:
                    # Chemistry formulas
                    pass
                elif choice == 6:
                    self.current_menu = "main"
                    
            elif self.current_menu == "conversions":
                choice = self.conversions_menu()
                if choice == 1:
                    self.length_conversions()
                elif choice == 2:
                    # Area conversions
                    pass
                elif choice == 3:
                    # Volume conversions
                    pass
                elif choice == 4:
                    # Weight conversions
                    pass
                elif choice == 5:
                    self.temperature_conversions()
                elif choice == 6:
                    # Time conversions
                    pass
                elif choice == 7:
                    self.current_menu = "main"
                    
            elif self.current_menu == "definitions":
                choice = self.definitions_menu()
                if choice == 1:
                    self.show_geometry_definitions()
                elif choice == 2:
                    self.show_algebra_definitions()
                elif choice == 3:
                    # Statistics terms
                    pass
                elif choice == 4:
                    # Number theory
                    pass
                elif choice == 5:
                    # Functions
                    pass
                elif choice == 6:
                    self.current_menu = "main"

# Start the calculator
if __name__ == "__main__":
    calc = EighthGradeCalculator()
    calc.run()
