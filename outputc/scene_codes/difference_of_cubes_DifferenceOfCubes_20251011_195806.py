# Generated Manim code for scene: difference_of_cubes
# Class: DifferenceOfCubes
# Generated at: 20251011_195806

from manim import *
# Manim Community v0.19 — Simple 2D Scene

class DifferenceOfCubes(Scene):
    def construct(self):
        # Title
        title = Text("Hiệu hai lập phương", font_size=48).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Write the difference of cubes formula
        diff_cubes_formula = MathTex(r"a^3 - b^3 = (a - b)(a^2 + ab + b^2)", color=GREEN).scale(1.2)
        self.play(Write(diff_cubes_formula))
        self.wait(2)  # Pause for reading formula

        # Check with a=3, b=2
        diff_cubes_check = MathTex(r"(3 - 2)(3^2 + 3 \times 2 + 2^2) = 1(9 + 6 + 4) = 19", color=RED).scale(1.1)
        diff_cubes_check.next_to(diff_cubes_formula, DOWN, buff=1.5)
        self.play(Write(diff_cubes_check))
        self.wait(2)

        # Direct verification
        diff_cubes_direct = MathTex(r"3^3 - 2^3 = 27 - 8 = 19 \checkmark", color=GREEN).scale(1.1)
        diff_cubes_direct.next_to(diff_cubes_check, DOWN, buff=1.5)
        self.play(Write(diff_cubes_direct))
        self.wait(2)  # Final pause

        self.wait(2)