# Generated Manim code for scene: difference_of_squares_intro
# Class: DifferenceOfSquaresIntro
# Generated at: 20251011_195813

from manim import *
# Manim Community v0.19 — Simple 2D Scene

class DifferenceOfSquaresIntro(Scene):
    def construct(self):
        # Write the difference of squares formula
        difference_formula = MathTex(r"a^2 - b^2 = (a - b)(a + b)", color=GREEN)
        self.play(Write(difference_formula))
        self.wait(2)
        
        # Wait for reading the formula
        self.wait(2)
        
        # Write the example with a=3, b=2
        difference_example = MathTex(r"3^2 - 2^2 = (3 - 2)(3 + 2) = 1 \times 5 = 5", color=RED)
        difference_example.next_to(difference_formula, DOWN, buff=1.5)
        self.play(Write(difference_example))
        self.wait(2)
        
        # Wait to confirm the example
        self.wait(2)