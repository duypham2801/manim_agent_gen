# Generated Manim code for scene: binomial_square_positive_visual
# Class: BinomialSquarePositiveVisual
# Generated at: 20251011_195829

from manim import *

class BinomialSquarePositiveVisual(Scene):
    def construct(self):
        # Draw large square with side (a + b) = 5
        large_square = Square(side_length=5, color=BLUE)
        large_square_label = Text("(a + b) = 5", font_size=36).next_to(large_square, UP)
        
        self.play(Create(large_square), Write(large_square_label))
        self.wait(2)
        
        # Create the 4 parts with proper positioning
        # a² part (3×3) - bottom left
        a_squared = Rectangle(width=3, height=3, color=GREEN, fill_opacity=0.5)
        a_squared.align_to(large_square, DOWN + LEFT)
        a_squared_label = Text("a²", font_size=24).move_to(a_squared.get_center())
        
        # b² part (2×2) - top right  
        b_squared = Rectangle(width=2, height=2, color=GREEN, fill_opacity=0.5)
        b_squared.align_to(large_square, UP + RIGHT)
        b_squared_label = Text("b²", font_size=24).move_to(b_squared.get_center())
        
        # First ab part (3×2) - top left
        ab1 = Rectangle(width=3, height=2, color=GREEN, fill_opacity=0.5)
        ab1.align_to(large_square, UP + LEFT)
        ab1_label = Text("ab", font_size=24).move_to(ab1.get_center())
        
        # Second ab part (2×3) - bottom right
        ab2 = Rectangle(width=2, height=3, color=GREEN, fill_opacity=0.5)
        ab2.align_to(large_square, DOWN + RIGHT)
        ab2_label = Text("ab", font_size=24).move_to(ab2.get_center())
        
        # Animate the division
        self.play(
            Create(a_squared), Write(a_squared_label),
            Create(b_squared), Write(b_squared_label),
            Create(ab1), Write(ab1_label),
            Create(ab2), Write(ab2_label)
        )
        self.wait(3)
        
        # Show area calculation
        area_equation = MathTex(r"3^2 + 3\times2 + 3\times2 + 2^2 = 9 + 6 + 6 + 4 = 25", color=RED, font_size=36)
        area_equation.next_to(large_square, DOWN, buff=1)
        
        self.play(Write(area_equation))
        self.wait(2)