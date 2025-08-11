"""
Enhanced 8th Grade Calculator for TI-84 Plus CE Python
A comprehensive tool with calculators, formulas, conversions, and definitions
Includes additional features: statistics, physics, chemistry, and more conversions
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

class EnhancedEighthGradeCalculator:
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
        draw.text(10, 10, "Enhanced 8th Grade Calculator", 2)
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
            ("Statistics", 50, 180, 220, 25),
            ("History", 50, 210, 220, 25),
            ("Exit", 50, 240, 220, 25)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, GREEN if text == "Exit" else BLUE)
            
        return self.wait_for_selection(7)
    
    def statistics_menu(self):
        """Display statistics menu"""
        self.current_menu = "statistics"
        self.draw_title("Statistics Tools")
        
        buttons = [
            ("Mean Calculator", 50, 60, 220, 20),
            ("Median Calculator", 50, 85, 220, 20),
            ("Mode Calculator", 50, 110, 220, 20),
            ("Range Calculator", 50, 135, 220, 20),
            ("Standard Deviation", 50, 160, 220, 20),
            ("Back", 50, 210, 220, 20)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, RED if text == "Back" else BLUE)
            
        return self.wait_for_selection(6)
    
    def physics_menu(self):
        """Display physics formulas menu"""
        self.current_menu = "physics"
        self.draw_title("Physics Formulas")
        
        buttons = [
            ("Motion Formulas", 50, 60, 220, 20),
            ("Energy Formulas", 50, 85, 220, 20),
            ("Force Formulas", 50, 110, 220, 20),
            ("Density Calculator", 50, 135, 220, 20),
            ("Back", 50, 210, 220, 20)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, RED if text == "Back" else BLUE)
            
        return self.wait_for_selection(5)
    
    def chemistry_menu(self):
        """Display chemistry formulas menu"""
        self.current_menu = "chemistry"
        self.draw_title("Chemistry Formulas")
        
        buttons = [
            ("Molarity Calculator", 50, 60, 220, 20),
            ("Density Calculator", 50, 85, 220, 20),
            ("Gas Law Calculator", 50, 110, 220, 20),
            ("pH Calculator", 50, 135, 220, 20),
            ("Back", 50, 210, 220, 20)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, RED if text == "Back" else BLUE)
            
        return self.wait_for_selection(5)
    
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
    
    def get_list_input(self, prompt):
        """Get a list of numbers from user"""
        self.clear_screen(BLACK)
        draw.set_color(WHITE)
        draw.text(10, 50, prompt, 1)
        draw.text(10, 70, "Enter numbers separated by commas:", 1)
        draw.text(10, 90, "Example: 1,2,3,4,5", 1)
        
        input_str = input()
        try:
            numbers = [float(x.strip()) for x in input_str.split(',')]
            return numbers
        except:
            return []
    
    def mean_calculator(self):
        """Calculate mean of a list of numbers"""
        self.clear_screen(BLACK)
        draw.set_color(CYAN)
        draw.text(10, 20, "Mean Calculator", 2)
        
        numbers = self.get_list_input("Enter numbers to find mean:")
        
        if numbers:
            mean = sum(numbers) / len(numbers)
            
            self.clear_screen(BLACK)
            draw.set_color(GREEN)
            draw.text(10, 40, f"Numbers: {numbers}", 1)
            draw.text(10, 60, f"Count: {len(numbers)}", 1)
            draw.text(10, 80, f"Sum: {sum(numbers):.2f}", 1)
            draw.text(10, 100, f"Mean: {mean:.2f}", 1)
            
            self.add_to_history(f"Mean: {numbers} = {mean:.2f}")
        else:
            draw.set_color(RED)
            draw.text(10, 100, "Invalid input", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def median_calculator(self):
        """Calculate median of a list of numbers"""
        self.clear_screen(BLACK)
        draw.set_color(MAGENTA)
        draw.text(10, 20, "Median Calculator", 2)
        
        numbers = self.get_list_input("Enter numbers to find median:")
        
        if numbers:
            sorted_numbers = sorted(numbers)
            n = len(sorted_numbers)
            
            if n % 2 == 0:
                median = (sorted_numbers[n//2 - 1] + sorted_numbers[n//2]) / 2
            else:
                median = sorted_numbers[n//2]
            
            self.clear_screen(BLACK)
            draw.set_color(GREEN)
            draw.text(10, 40, f"Original: {numbers}", 1)
            draw.text(10, 60, f"Sorted: {sorted_numbers}", 1)
            draw.text(10, 80, f"Count: {n}", 1)
            draw.text(10, 100, f"Median: {median:.2f}", 1)
            
            self.add_to_history(f"Median: {numbers} = {median:.2f}")
        else:
            draw.set_color(RED)
            draw.text(10, 100, "Invalid input", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def mode_calculator(self):
        """Calculate mode of a list of numbers"""
        self.clear_screen(BLACK)
        draw.set_color(ORANGE)
        draw.text(10, 20, "Mode Calculator", 2)
        
        numbers = self.get_list_input("Enter numbers to find mode:")
        
        if numbers:
            # Count frequency of each number
            frequency = {}
            for num in numbers:
                frequency[num] = frequency.get(num, 0) + 1
            
            # Find the most frequent number(s)
            max_freq = max(frequency.values())
            modes = [num for num, freq in frequency.items() if freq == max_freq]
            
            self.clear_screen(BLACK)
            draw.set_color(GREEN)
            draw.text(10, 40, f"Numbers: {numbers}", 1)
            draw.text(10, 60, f"Frequency: {frequency}", 1)
            draw.text(10, 80, f"Max Frequency: {max_freq}", 1)
            draw.text(10, 100, f"Mode(s): {modes}", 1)
            
            self.add_to_history(f"Mode: {numbers} = {modes}")
        else:
            draw.set_color(RED)
            draw.text(10, 100, "Invalid input", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def range_calculator(self):
        """Calculate range of a list of numbers"""
        self.clear_screen(BLACK)
        draw.set_color(PURPLE)
        draw.text(10, 20, "Range Calculator", 2)
        
        numbers = self.get_list_input("Enter numbers to find range:")
        
        if numbers:
            min_val = min(numbers)
            max_val = max(numbers)
            range_val = max_val - min_val
            
            self.clear_screen(BLACK)
            draw.set_color(GREEN)
            draw.text(10, 40, f"Numbers: {numbers}", 1)
            draw.text(10, 60, f"Minimum: {min_val}", 1)
            draw.text(10, 80, f"Maximum: {max_val}", 1)
            draw.text(10, 100, f"Range: {range_val:.2f}", 1)
            
            self.add_to_history(f"Range: {numbers} = {range_val:.2f}")
        else:
            draw.set_color(RED)
            draw.text(10, 100, "Invalid input", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def standard_deviation_calculator(self):
        """Calculate standard deviation of a list of numbers"""
        self.clear_screen(BLACK)
        draw.set_color(YELLOW)
        draw.text(10, 20, "Standard Deviation", 2)
        
        numbers = self.get_list_input("Enter numbers to find std dev:")
        
        if numbers:
            mean = sum(numbers) / len(numbers)
            variance = sum((x - mean) ** 2 for x in numbers) / len(numbers)
            std_dev = math.sqrt(variance)
            
            self.clear_screen(BLACK)
            draw.set_color(GREEN)
            draw.text(10, 40, f"Numbers: {numbers}", 1)
            draw.text(10, 60, f"Mean: {mean:.2f}", 1)
            draw.text(10, 80, f"Variance: {variance:.2f}", 1)
            draw.text(10, 100, f"Std Dev: {std_dev:.2f}", 1)
            
            self.add_to_history(f"Std Dev: {numbers} = {std_dev:.2f}")
        else:
            draw.set_color(RED)
            draw.text(10, 100, "Invalid input", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def motion_formulas(self):
        """Show motion formulas"""
        self.clear_screen(BLACK)
        draw.set_color(CYAN)
        draw.text(10, 10, "Motion Formulas", 2)
        
        formulas = [
            "Speed = Distance ÷ Time",
            "Velocity = Displacement ÷ Time",
            "Acceleration = ΔVelocity ÷ Time",
            "Distance = Speed × Time",
            "v = v₀ + at",
            "d = v₀t + ½at²",
            "v² = v₀² + 2ad"
        ]
        
        y = 40
        for formula in formulas:
            draw.set_color(WHITE)
            draw.text(10, y, formula, 1)
            y += 20
        
        draw.text(10, 220, "Press any key to continue", 1)
        ti.get_key()
    
    def energy_formulas(self):
        """Show energy formulas"""
        self.clear_screen(BLACK)
        draw.set_color(GREEN)
        draw.text(10, 10, "Energy Formulas", 2)
        
        formulas = [
            "Kinetic Energy: KE = ½mv²",
            "Potential Energy: PE = mgh",
            "Mechanical Energy: ME = KE + PE",
            "Work: W = F × d",
            "Power: P = W ÷ t",
            "Efficiency = (Output ÷ Input) × 100%"
        ]
        
        y = 40
        for formula in formulas:
            draw.set_color(WHITE)
            draw.text(10, y, formula, 1)
            y += 20
        
        draw.text(10, 220, "Press any key to continue", 1)
        ti.get_key()
    
    def force_formulas(self):
        """Show force formulas"""
        self.clear_screen(BLACK)
        draw.set_color(RED)
        draw.text(10, 10, "Force Formulas", 2)
        
        formulas = [
            "Force = Mass × Acceleration",
            "Weight = Mass × Gravity",
            "Friction = μ × Normal Force",
            "Net Force = Σ Forces",
            "Pressure = Force ÷ Area",
            "Momentum = Mass × Velocity"
        ]
        
        y = 40
        for formula in formulas:
            draw.set_color(WHITE)
            draw.text(10, y, formula, 1)
            y += 20
        
        draw.text(10, 220, "Press any key to continue", 1)
        ti.get_key()
    
    def density_calculator(self):
        """Calculate density"""
        self.clear_screen(BLACK)
        draw.set_color(ORANGE)
        draw.text(10, 20, "Density Calculator", 2)
        draw.set_color(WHITE)
        draw.text(10, 50, "Density = Mass ÷ Volume", 1)
        
        mass = self.get_number_input("Enter mass (g):")
        volume = self.get_number_input("Enter volume (cm³):")
        
        if volume != 0:
            density = mass / volume
            
            self.clear_screen(BLACK)
            draw.set_color(GREEN)
            draw.text(10, 50, f"Mass: {mass} g", 1)
            draw.text(10, 70, f"Volume: {volume} cm³", 1)
            draw.text(10, 90, f"Density: {density:.2f} g/cm³", 1)
            
            self.add_to_history(f"Density: {mass}g/{volume}cm³ = {density:.2f}g/cm³")
        else:
            draw.set_color(RED)
            draw.text(10, 100, "Volume cannot be zero", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def molarity_calculator(self):
        """Calculate molarity"""
        self.clear_screen(BLACK)
        draw.set_color(MAGENTA)
        draw.text(10, 20, "Molarity Calculator", 2)
        draw.set_color(WHITE)
        draw.text(10, 50, "Molarity = Moles ÷ Liters", 1)
        
        moles = self.get_number_input("Enter moles of solute:")
        liters = self.get_number_input("Enter liters of solution:")
        
        if liters != 0:
            molarity = moles / liters
            
            self.clear_screen(BLACK)
            draw.set_color(GREEN)
            draw.text(10, 50, f"Moles: {moles} mol", 1)
            draw.text(10, 70, f"Liters: {liters} L", 1)
            draw.text(10, 90, f"Molarity: {molarity:.3f} M", 1)
            
            self.add_to_history(f"Molarity: {moles}mol/{liters}L = {molarity:.3f}M")
        else:
            draw.set_color(RED)
            draw.text(10, 100, "Volume cannot be zero", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def gas_law_calculator(self):
        """Calculate using ideal gas law"""
        self.clear_screen(BLACK)
        draw.set_color(CYAN)
        draw.text(10, 20, "Ideal Gas Law Calculator", 2)
        draw.set_color(WHITE)
        draw.text(10, 50, "PV = nRT", 1)
        
        buttons = [
            ("Find Pressure (P)", 50, 80, 220, 20),
            ("Find Volume (V)", 50, 105, 220, 20),
            ("Find Temperature (T)", 50, 130, 220, 20),
            ("Back", 50, 210, 220, 20)
        ]
        
        for text, x, y, w, h in buttons:
            self.draw_button(x, y, w, h, text, RED if text == "Back" else BLUE)
        
        choice = self.wait_for_selection(4)
        
        if choice == 1:  # Find Pressure
            volume = self.get_number_input("Enter volume (L):")
            moles = self.get_number_input("Enter moles:")
            temp = self.get_number_input("Enter temperature (K):")
            
            if volume != 0:
                R = 0.0821  # L·atm/(mol·K)
                pressure = (moles * R * temp) / volume
                
                self.clear_screen(BLACK)
                draw.set_color(GREEN)
                draw.text(10, 50, f"Volume: {volume} L", 1)
                draw.text(10, 70, f"Moles: {moles} mol", 1)
                draw.text(10, 90, f"Temperature: {temp} K", 1)
                draw.text(10, 110, f"Pressure: {pressure:.3f} atm", 1)
                
                self.add_to_history(f"Gas Law P: {pressure:.3f} atm")
        
        elif choice == 2:  # Find Volume
            pressure = self.get_number_input("Enter pressure (atm):")
            moles = self.get_number_input("Enter moles:")
            temp = self.get_number_input("Enter temperature (K):")
            
            if pressure != 0:
                R = 0.0821  # L·atm/(mol·K)
                volume = (moles * R * temp) / pressure
                
                self.clear_screen(BLACK)
                draw.set_color(GREEN)
                draw.text(10, 50, f"Pressure: {pressure} atm", 1)
                draw.text(10, 70, f"Moles: {moles} mol", 1)
                draw.text(10, 90, f"Temperature: {temp} K", 1)
                draw.text(10, 110, f"Volume: {volume:.3f} L", 1)
                
                self.add_to_history(f"Gas Law V: {volume:.3f} L")
        
        elif choice == 3:  # Find Temperature
            pressure = self.get_number_input("Enter pressure (atm):")
            volume = self.get_number_input("Enter volume (L):")
            moles = self.get_number_input("Enter moles:")
            
            if moles != 0:
                R = 0.0821  # L·atm/(mol·K)
                temp = (pressure * volume) / (moles * R)
                
                self.clear_screen(BLACK)
                draw.set_color(GREEN)
                draw.text(10, 50, f"Pressure: {pressure} atm", 1)
                draw.text(10, 70, f"Volume: {volume} L", 1)
                draw.text(10, 90, f"Moles: {moles} mol", 1)
                draw.text(10, 110, f"Temperature: {temp:.2f} K", 1)
                
                self.add_to_history(f"Gas Law T: {temp:.2f} K")
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def ph_calculator(self):
        """Calculate pH from H+ concentration"""
        self.clear_screen(BLACK)
        draw.set_color(PURPLE)
        draw.text(10, 20, "pH Calculator", 2)
        draw.set_color(WHITE)
        draw.text(10, 50, "pH = -log[H+]", 1)
        
        h_concentration = self.get_number_input("Enter H+ concentration (M):")
        
        if h_concentration > 0:
            ph = -math.log10(h_concentration)
            
            self.clear_screen(BLACK)
            draw.set_color(GREEN)
            draw.text(10, 50, f"H+ Concentration: {h_concentration} M", 1)
            draw.text(10, 70, f"pH: {ph:.2f}", 1)
            
            if ph < 7:
                draw.text(10, 90, "Solution is ACIDIC", 1)
            elif ph > 7:
                draw.text(10, 90, "Solution is BASIC", 1)
            else:
                draw.text(10, 90, "Solution is NEUTRAL", 1)
            
            self.add_to_history(f"pH: {h_concentration}M = {ph:.2f}")
        else:
            draw.set_color(RED)
            draw.text(10, 100, "Concentration must be positive", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def show_statistics_formulas(self):
        """Show statistics formulas"""
        self.clear_screen(BLACK)
        draw.set_color(CYAN)
        draw.text(10, 10, "Statistics Formulas", 2)
        
        formulas = [
            "Mean = Σx ÷ n",
            "Median = middle value",
            "Mode = most frequent value",
            "Range = max - min",
            "Variance = Σ(x-μ)² ÷ n",
            "Std Dev = √Variance",
            "Z-Score = (x-μ) ÷ σ"
        ]
        
        y = 40
        for formula in formulas:
            draw.set_color(WHITE)
            draw.text(10, y, formula, 1)
            y += 20
        
        draw.text(10, 220, "Press any key to continue", 1)
        ti.get_key()
    
    def show_statistics_definitions(self):
        """Show statistics definitions"""
        self.clear_screen(BLACK)
        draw.set_color(MAGENTA)
        draw.text(10, 10, "Statistics Definitions", 2)
        
        definitions = [
            "Mean: average of all values",
            "Median: middle value when ordered",
            "Mode: most frequent value",
            "Range: difference of max and min",
            "Variance: average squared deviation",
            "Standard Deviation: square root of variance",
            "Outlier: value far from others"
        ]
        
        y = 40
        for definition in definitions:
            draw.set_color(WHITE)
            draw.text(10, y, definition, 1)
            y += 20
        
        draw.text(10, 220, "Press any key to continue", 1)
        ti.get_key()
    
    def show_number_theory_definitions(self):
        """Show number theory definitions"""
        self.clear_screen(BLACK)
        draw.set_color(YELLOW)
        draw.text(10, 10, "Number Theory Definitions", 2)
        
        definitions = [
            "Prime: divisible only by 1 and itself",
            "Composite: has factors other than 1 and itself",
            "Factor: number that divides evenly",
            "Multiple: product of a number and integer",
            "GCF: greatest common factor",
            "LCM: least common multiple",
            "Perfect Square: square of integer"
        ]
        
        y = 40
        for definition in definitions:
            draw.set_color(WHITE)
            draw.text(10, y, definition, 1)
            y += 20
        
        draw.text(10, 220, "Press any key to continue", 1)
        ti.get_key()
    
    def show_function_definitions(self):
        """Show function definitions"""
        self.clear_screen(BLACK)
        draw.set_color(ORANGE)
        draw.text(10, 10, "Function Definitions", 2)
        
        definitions = [
            "Function: input → output relation",
            "Domain: set of input values",
            "Range: set of output values",
            "Linear: y = mx + b",
            "Quadratic: y = ax² + bx + c",
            "Slope: rate of change",
            "Y-intercept: where x = 0"
        ]
        
        y = 40
        for definition in definitions:
            draw.set_color(WHITE)
            draw.text(10, y, definition, 1)
            y += 20
        
        draw.text(10, 220, "Press any key to continue", 1)
        ti.get_key()
    
    def area_conversions(self):
        """Area unit conversions"""
        self.clear_screen(BLACK)
        draw.set_color(GREEN)
        draw.text(10, 20, "Area Conversions", 2)
        
        value = self.get_number_input("Enter area in square meters:")
        
        # Common area conversions
        sq_meters = value
        sq_feet = sq_meters * 10.7639
        sq_inches = sq_meters * 1550.0031
        sq_yards = sq_meters * 1.19599
        acres = sq_meters * 0.000247105
        
        self.clear_screen(BLACK)
        draw.set_color(WHITE)
        draw.text(10, 40, f"{value} m² equals:", 1)
        draw.text(10, 60, f"{sq_feet:.2f} ft²", 1)
        draw.text(10, 80, f"{sq_inches:.2f} in²", 1)
        draw.text(10, 100, f"{sq_yards:.2f} yd²", 1)
        draw.text(10, 120, f"{acres:.4f} acres", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def volume_conversions(self):
        """Volume unit conversions"""
        self.clear_screen(BLACK)
        draw.set_color(PURPLE)
        draw.text(10, 20, "Volume Conversions", 2)
        
        value = self.get_number_input("Enter volume in cubic meters:")
        
        # Common volume conversions
        cu_meters = value
        cu_feet = cu_meters * 35.3147
        cu_inches = cu_meters * 61023.7
        liters = cu_meters * 1000
        gallons = cu_meters * 264.172
        
        self.clear_screen(BLACK)
        draw.set_color(WHITE)
        draw.text(10, 40, f"{value} m³ equals:", 1)
        draw.text(10, 60, f"{cu_feet:.2f} ft³", 1)
        draw.text(10, 80, f"{cu_inches:.2f} in³", 1)
        draw.text(10, 100, f"{liters:.2f} L", 1)
        draw.text(10, 120, f"{gallons:.2f} gal", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def weight_conversions(self):
        """Weight unit conversions"""
        self.clear_screen(BLACK)
        draw.set_color(ORANGE)
        draw.text(10, 20, "Weight Conversions", 2)
        
        value = self.get_number_input("Enter weight in kilograms:")
        
        # Common weight conversions
        kg = value
        grams = kg * 1000
        pounds = kg * 2.20462
        ounces = kg * 35.274
        tons = kg * 0.00110231
        
        self.clear_screen(BLACK)
        draw.set_color(WHITE)
        draw.text(10, 40, f"{value} kg equals:", 1)
        draw.text(10, 60, f"{grams:.2f} g", 1)
        draw.text(10, 80, f"{pounds:.2f} lbs", 1)
        draw.text(10, 100, f"{ounces:.2f} oz", 1)
        draw.text(10, 120, f"{tons:.4f} tons", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def time_conversions(self):
        """Time unit conversions"""
        self.clear_screen(BLACK)
        draw.set_color(CYAN)
        draw.text(10, 20, "Time Conversions", 2)
        
        value = self.get_number_input("Enter time in seconds:")
        
        # Common time conversions
        seconds = value
        minutes = seconds / 60
        hours = seconds / 3600
        days = seconds / 86400
        weeks = seconds / 604800
        
        self.clear_screen(BLACK)
        draw.set_color(WHITE)
        draw.text(10, 40, f"{value} seconds equals:", 1)
        draw.text(10, 60, f"{minutes:.2f} minutes", 1)
        draw.text(10, 80, f"{hours:.2f} hours", 1)
        draw.text(10, 100, f"{days:.2f} days", 1)
        draw.text(10, 120, f"{weeks:.2f} weeks", 1)
        
        draw.text(10, 160, "Press any key to continue", 1)
        ti.get_key()
    
    def add_to_history(self, entry):
        """Add calculation to history"""
        self.history.append(entry)
        if len(self.history) > 20:  # Keep only last 20 entries
            self.history.pop(0)
    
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
                    self.current_menu = "statistics"
                elif choice == 6:
                    self.show_history()
                elif choice == 7:
                    break
                    
            elif self.current_menu == "statistics":
                choice = self.statistics_menu()
                if choice == 1:
                    self.mean_calculator()
                elif choice == 2:
                    self.median_calculator()
                elif choice == 3:
                    self.mode_calculator()
                elif choice == 4:
                    self.range_calculator()
                elif choice == 5:
                    self.standard_deviation_calculator()
                elif choice == 6:
                    self.current_menu = "main"
                    
            elif self.current_menu == "physics":
                choice = self.physics_menu()
                if choice == 1:
                    self.motion_formulas()
                elif choice == 2:
                    self.energy_formulas()
                elif choice == 3:
                    self.force_formulas()
                elif choice == 4:
                    self.density_calculator()
                elif choice == 5:
                    self.current_menu = "formulas"
                    
            elif self.current_menu == "chemistry":
                choice = self.chemistry_menu()
                if choice == 1:
                    self.molarity_calculator()
                elif choice == 2:
                    self.density_calculator()
                elif choice == 3:
                    self.gas_law_calculator()
                elif choice == 4:
                    self.ph_calculator()
                elif choice == 5:
                    self.current_menu = "formulas"

# Start the enhanced calculator
if __name__ == "__main__":
    calc = EnhancedEighthGradeCalculator()
    calc.run()
