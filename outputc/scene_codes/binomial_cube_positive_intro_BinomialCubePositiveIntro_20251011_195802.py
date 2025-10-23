# Generated Manim code for scene: binomial_cube_positive_intro
# Class: BinomialCubePositiveIntro
# Generated at: 20251011_195802

from manim import *
# Manim Community v0.19 — Simple 2D Scene

class BinomialCubePositiveIntro(Scene):
    def construct(self):
        # Write the binomial cube formula
        cube_positive_formula = MathTex(r"(a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3", color=GREEN)
        self.play(Write(cube_positive_formula))
        self.wait(2)
        
        # Wait for reading the formula
        self.wait(2)
        
        # Apply with a=3, b=2
        cube_positive_example = MathTex(r"5^3 = 3^3 + 3 \times 3^2 \times 2 + 3 \times 3 \times 2^2 + 2^3 = 27 + 54 + 36 + 8 = 125", color=RED)
        cube_positive_example.next_to(cube_positive_formula, DOWN, buff=1.5)
        self.play(Write(cube_positive_example))
        self.wait(2)
        
        # Wait to confirm the calculation
        self.wait(2)
        
        # Final hold
        self.wait(2)