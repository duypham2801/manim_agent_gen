# Generated Manim code for scene: binomial_square_negative_visual
# Class: BinomialSquareNegativeVisual
# Generated at: 20251011_195806

from manim import *
# Manim Community v0.19 — Simple 2D Scene

class BinomialSquareNegativeVisual(Scene):
    def construct(self):
        # Create the main square representing a = 3
        main_square = Square(side_length=3, color=WHITE, fill_opacity=0.1)
        main_square.to_edge(LEFT)
        
        # Add label for a = 3
        label_a = Text("a = 3", font_size=36, color=WHITE)
        label_a.next_to(main_square, LEFT, buff=0.5)
        
        self.play(Create(main_square), Write(label_a))
        self.wait(2)
        
        # Mark the small square b = 2 in the top right corner
        square_b_corner = Square(side_length=2, color=RED, fill_opacity=0.3)
        square_b_corner.align_to(main_square, UP + RIGHT)
        
        # Add label for b = 2
        label_b = Text("b = 2", font_size=28, color=RED)
        label_b.next_to(square_b_corner, UP, buff=0.2)
        
        self.play(Create(square_b_corner), Write(label_b))
        self.wait(2)
        
        # Wait to explain the position of square b
        self.wait(2)
        
        # Show the remaining area after cutting (highlight with green)
        remaining_area = SurroundingRectangle(main_square, color=GREEN, buff=0)
        remaining_area.set_fill(GREEN, opacity=0.2)
        
        # Create a shape representing the remaining area (L-shape)
        # This will be the main square minus the corner square
        remaining_shape = VGroup()
        # Bottom rectangle
        bottom_rect = Rectangle(width=3, height=1, color=GREEN, fill_opacity=0.3)
        bottom_rect.align_to(main_square, DOWN + LEFT)
        # Left rectangle  
        left_rect = Rectangle(width=1, height=2, color=GREEN, fill_opacity=0.3)
        left_rect.align_to(main_square, LEFT + UP)
        left_rect.shift(DOWN * 1)
        
        remaining_shape.add(bottom_rect, left_rect)
        
        label_remaining = Text("Diện tích còn lại", font_size=32, color=GREEN)
        label_remaining.to_edge(RIGHT).shift(UP * 2)
        
        self.play(FadeOut(square_b_corner), FadeOut(label_b))
        self.play(Create(remaining_shape), Write(label_remaining))
        self.wait(2)
        
        # Calculate the remaining area
        remaining_calculation = MathTex(r"3^2 - 2\times3\times2 + 2^2 = 9 - 12 + 4 = 1", 
                                       color=RED, font_size=42)
        remaining_calculation.to_edge(DOWN)
        
        self.play(Write(remaining_calculation))
        self.wait(2)
        
        # Wait to confirm the result
        self.wait(2)
        
        # Final pause
        self.wait(2)