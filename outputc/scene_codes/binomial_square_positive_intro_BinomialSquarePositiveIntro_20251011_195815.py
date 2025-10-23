# Generated Manim code for scene: binomial_square_positive_intro
# Class: BinomialSquarePositiveIntro
# Generated at: 20251011_195815

from manim import *
# Manim Community v0.19 — Simple 2D Scene

class BinomialSquarePositiveIntro(Scene):
    def construct(self):
        # Action 1: Fade in title text
        title_text = Text("Bình phương (a + b)²", color=WHITE, font_size=48)
        title_text.to_edge(UP)
        self.play(FadeIn(title_text))
        self.wait(2)
        
        # Action 2: Wait for narration pause
        self.wait(2)
        
        # Action 3: Write example text
        example_text = Text("Ví dụ: a = 3, b = 2", color=BLUE, font_size=36)
        example_text.next_to(title_text, DOWN, buff=1.5)
        self.play(Write(example_text))
        self.wait(2)
        
        # Action 4: Wait for narration pause
        self.wait(2)
        
        # Action 5: Write general formula
        general_formula = MathTex(r"(a + b)^2 = a^2 + 2ab + b^2", color=GREEN, font_size=40)
        general_formula.next_to(example_text, DOWN, buff=1.5)
        self.play(Write(general_formula))
        self.wait(2)
        
        # Action 6: Wait for narration pause
        self.wait(3)
        
        # Final hold
        self.wait(2)