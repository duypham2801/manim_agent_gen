# Generated Manim code for scene: binomial_cube_negative
# Class: BinomialCubeNegative
# Generated at: 20251011_195758

from manim import *
# Manim Community v0.19 — Simple 2D Scene

class BinomialCubeNegative(Scene):
    def construct(self):
        # Write the formula (a - b)³
        cube_negative_formula = MathTex(r"(a - b)^3 = a^3 - 3a^2b + 3ab^2 - b^3", color=GREEN)
        self.play(Write(cube_negative_formula))
        self.wait(2)

        # Wait for reading the formula
        self.wait(2)

        # Display the sign pattern
        sign_pattern = Text("Quy tắc dấu: + - + -", color=RED, font_size=36)
        sign_pattern.next_to(cube_negative_formula, DOWN, buff=1)
        self.play(Write(sign_pattern))
        self.wait(2)

        # Apply with a=3, b=2 example
        cube_negative_example = MathTex(r"1^3 = 3^3 - 3 \cdot 3^2 \cdot 2 + 3 \cdot 3 \cdot 2^2 - 2^3 = 27 - 54 + 36 - 8 = 1", color=RED)
        cube_negative_example.next_to(sign_pattern, DOWN, buff=1)
        self.play(Write(cube_negative_example))
        self.wait(2)

        # Wait to confirm result
        self.wait(2)