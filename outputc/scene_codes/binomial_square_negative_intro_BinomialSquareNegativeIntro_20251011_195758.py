# Generated Manim code for scene: binomial_square_negative_intro
# Class: BinomialSquareNegativeIntro
# Generated at: 20251011_195758

from manim import *
# Manim Community v0.19 — Simple 2D Scene

class BinomialSquareNegativeIntro(Scene):
    def construct(self):
        # Write the formula (a - b)² = a² - 2ab + b²
        negative_square_formula = MathTex(r"(a - b)^2 = a^2 - 2ab + b^2", color=GREEN)
        self.play(Write(negative_square_formula))
        self.wait(2)  # Pause to read the formula
        
        # Wait for narration pause
        self.wait(2)
        
        # Draw a square with side a = 3
        # Using scale instead of size for Square
        square_a = Square(side_length=3, color=BLUE)
        square_a_label = Text("a = 3", font_size=36).next_to(square_a, RIGHT)
        square_a_group = VGroup(square_a, square_a_label)
        square_a_group.shift(DOWN * 1.5)
        
        self.play(Create(square_a_group))
        self.wait(2)  # Pause to explain the square
        
        # Final wait
        self.wait(2)