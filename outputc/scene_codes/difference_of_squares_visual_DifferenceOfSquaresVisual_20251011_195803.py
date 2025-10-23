# Generated Manim code for scene: difference_of_squares_visual
# Class: DifferenceOfSquaresVisual
# Generated at: 20251011_195803

from manim import *

class DifferenceOfSquaresVisual(Scene):
    def construct(self):
        # Title
        title = Text("Hiệu hai bình phương - Hình học", font_size=42).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Action 1: Draw two squares (a=3, b=2)
        # Blue square (a²)
        square_a = Square(side_length=3, color=BLUE, fill_opacity=0.3).move_to(LEFT * 2)
        label_a = MathTex(r"a^2 = 3^2", color=BLUE).next_to(square_a, DOWN)
        
        # Red square (b²) 
        square_b = Square(side_length=2, color=RED, fill_opacity=0.3).move_to(RIGHT * 2)
        label_b = MathTex(r"b^2 = 2^2", color=RED).next_to(square_b, DOWN)
        
        self.play(Create(square_a), Create(square_b))
        self.play(Write(label_a), Write(label_b))
        self.wait(2)  # Duration from action 1

        # Action 2: Wait to explain
        self.wait(2)  # Duration from action 2

        # Action 3: Cut a² - b² into two pieces
        # Create the L-shaped difference area as two rectangles
        # Piece 1: vertical strip (1x3)
        piece1 = Rectangle(width=1, height=3, color=GREEN, fill_opacity=0.5).move_to(LEFT * 2.5)
        # Piece 2: horizontal strip (3x1)  
        piece2 = Rectangle(width=3, height=1, color=GREEN, fill_opacity=0.5).move_to(LEFT * 0.5 + UP * 1.5)
        
        # Fade out original squares and show the pieces
        self.play(FadeOut(square_a), FadeOut(square_b), FadeOut(label_a), FadeOut(label_b))
        self.play(Create(piece1), Create(piece2))
        self.wait(2)  # Duration from action 3

        # Action 4: Rearrange into rectangle (a-b) × (a+b) = 1 × 5
        # Create the final rectangle
        final_rect = Rectangle(width=5, height=1, color=GREEN, fill_opacity=0.5).move_to(ORIGIN)
        label_rect = MathTex(r"(a-b) \times (a+b) = 1 \times 5", color=GREEN).next_to(final_rect, DOWN)
        
        # Transform pieces into final rectangle
        self.play(Transform(piece1, final_rect), FadeOut(piece2))
        self.play(Write(label_rect))
        self.wait(2)  # Duration from action 4

        # Action 5: Wait to confirm arrangement
        self.wait(2)  # Duration from action 5

        # Final wait
        self.wait(2)