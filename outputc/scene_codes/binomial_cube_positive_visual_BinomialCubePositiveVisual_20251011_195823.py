# Generated Manim code for scene: binomial_cube_positive_visual
# Class: BinomialCubePositiveVisual
# Generated at: 20251011_195823

from manim import *

class BinomialCubePositiveVisual(Scene):
    def construct(self):
        # Title
        title = Text("Lập phương (a + b) - 3D", font_size=42).to_edge(UP)
        self.play(Write(title))
        self.wait(1)
        
        # Draw large cube (represented as square in 2D)
        large_cube = Square(side_length=5, color=BLUE, fill_opacity=0.3)
        large_cube_label = MathTex(r"(a + b)^3 = 125", font_size=36, color=WHITE)
        large_cube_label.next_to(large_cube, DOWN)
        
        self.play(Create(large_cube))
        self.play(Write(large_cube_label))
        self.wait(2)  # narration_pause_17
        
        # Remove the large cube to show division
        self.play(FadeOut(large_cube), FadeOut(large_cube_label))
        
        # Create the 8 smaller blocks in 2D representation
        # We'll show them as a 2x2 grid representing the cube's faces
        
        # a³ block (3x3)
        a3_block = Square(side_length=3, color=GREEN, fill_opacity=0.5)
        a3_label = MathTex(r"a^3", font_size=24, color=WHITE)
        a3_label.move_to(a3_block.get_center())
        
        # b³ block (2x2)
        b3_block = Square(side_length=2, color=GREEN, fill_opacity=0.5)
        b3_label = MathTex(r"b^3", font_size=24, color=WHITE)
        b3_label.move_to(b3_block.get_center())
        
        # a²b blocks (3x3x2, shown as 3x2 rectangles)
        a2b_blocks = VGroup()
        a2b_labels = VGroup()
        for i in range(3):
            block = Rectangle(width=3, height=2, color=GREEN, fill_opacity=0.5)
            label = MathTex(r"a^2b", font_size=20, color=WHITE)
            label.move_to(block.get_center())
            a2b_blocks.add(block)
            a2b_labels.add(label)
        
        # ab² blocks (3x2x2, shown as 3x2 rectangles)
        ab2_blocks = VGroup()
        ab2_labels = VGroup()
        for i in range(3):
            block = Rectangle(width=3, height=2, color=GREEN, fill_opacity=0.5)
            label = MathTex(r"ab^2", font_size=20, color=WHITE)
            label.move_to(block.get_center())
            ab2_blocks.add(block)
            ab2_labels.add(label)
        
        # Arrange blocks in a grid pattern
        # Top row: a³ and three a²b blocks
        a3_block.move_to(LEFT * 4 + UP * 2)
        a2b_blocks[0].move_to(LEFT * 0.5 + UP * 2)
        a2b_blocks[1].move_to(RIGHT * 3 + UP * 2)
        a2b_blocks[2].move_to(RIGHT * 6.5 + UP * 2)
        
        # Bottom row: b³ and three ab² blocks
        b3_block.move_to(LEFT * 4 + DOWN * 2)
        ab2_blocks[0].move_to(LEFT * 0.5 + DOWN * 2)
        ab2_blocks[1].move_to(RIGHT * 3 + DOWN * 2)
        ab2_blocks[2].move_to(RIGHT * 6.5 + DOWN * 2)
        
        # Position labels
        a3_label.move_to(a3_block.get_center())
        a2b_labels[0].move_to(a2b_blocks[0].get_center())
        a2b_labels[1].move_to(a2b_blocks[1].get_center())
        a2b_labels[2].move_to(a2b_blocks[2].get_center())
        b3_label.move_to(b3_block.get_center())
        ab2_labels[0].move_to(ab2_blocks[0].get_center())
        ab2_labels[1].move_to(ab2_blocks[1].get_center())
        ab2_labels[2].move_to(ab2_blocks[2].get_center())
        
        # Add quantity indicators
        a3_count = Text("1", font_size=18, color=YELLOW).next_to(a3_block, UP)
        b3_count = Text("1", font_size=18, color=YELLOW).next_to(b3_block, UP)
        a2b_count = Text("3", font_size=18, color=YELLOW).next_to(a2b_blocks[1], UP)
        ab2_count = Text("3", font_size=18, color=YELLOW).next_to(ab2_blocks[1], UP)
        
        # Animate the division
        self.play(Create(a3_block), Write(a3_label), Write(a3_count))
        self.play(Create(b3_block), Write(b3_label), Write(b3_count))
        
        for i in range(3):
            self.play(Create(a2b_blocks[i]), Write(a2b_labels[i]))
        self.play(Write(a2b_count))
        
        for i in range(3):
            self.play(Create(ab2_blocks[i]), Write(ab2_labels[i]))
        self.play(Write(ab2_count))
        
        self.wait(3)  # narration_pause_18
        
        # Final wait
        self.wait(2)