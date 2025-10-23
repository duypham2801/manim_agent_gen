# Generated Manim code for scene: sum_of_cubes
# Class: SumOfCubes
# Generated at: 20251011_195812

from manim import *
# Manim Community v0.19 — Simple 2D Scene

class SumOfCubes(Scene):
    def construct(self):
        # Write the sum of cubes formula
        sum_cubes_formula = MathTex(r"a^3 + b^3 = (a + b)(a^2 - ab + b^2)", color=GREEN)
        self.play(Write(sum_cubes_formula))
        self.wait(2)  # Pause for reading the formula
        
        # Wait action from plan
        self.wait(2)
        
        # Check by multiplying with example values
        sum_cubes_check = MathTex(r"(3 + 2)(3^2 - 3 \times 2 + 2^2) = 5(9 - 6 + 4) = 5 \times 7 = 35", color=RED)
        sum_cubes_check.next_to(sum_cubes_formula, DOWN, buff=1.5)
        self.play(Write(sum_cubes_check))
        self.wait(3)  # Pause after writing the check
        
        # Confirm by direct calculation
        sum_cubes_direct = MathTex(r"3^3 + 2^3 = 27 + 8 = 35 \checkmark", color=GREEN)
        sum_cubes_direct.next_to(sum_cubes_check, DOWN, buff=1.5)
        self.play(Write(sum_cubes_direct))
        self.wait(2)  # Pause after confirmation
        
        # Final wait from plan
        self.wait(2)