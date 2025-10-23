# Generated Manim code for scene: parallelogram_intro_definition
# Class: ParallelogramIntroDefinition
# Generated at: 20251009_100455

from manim import *
# Manim Community v0.19 — Simple 2D Scene

class ParallelogramIntroDefinition(Scene):
    def construct(self):
        # Action 1: Display title
        title_text = Text("Hình Bình Hành", color=WHITE, font_size=48).to_edge(UP)
        self.play(Write(title_text))
        self.wait(2)
        
        # Action 3: Display intro text
        intro_text = Text("Hình bình hành là một tứ giác đặc biệt", color=WHITE, font_size=36)
        intro_text.next_to(title_text, DOWN, buff=1)
        self.play(Write(intro_text))
        self.wait(2)
        
        # Action 5: Draw parallelogram ABCD
        # Define vertices
        a = np.array([-2, -1, 0])
        b = np.array([1, -1, 0])
        c = np.array([3, 2, 0])
        d = np.array([0, 2, 0])
        
        # Create parallelogram
        parallelogram_abcd = Polygon(a, b, c, d, fill_color=BLUE, fill_opacity=0.3, stroke_color=BLUE, stroke_width=2)
        
        # Add vertex labels
        label_a = Text("A", color=WHITE, font_size=24).next_to(a, DOWN+LEFT)
        label_b = Text("B", color=WHITE, font_size=24).next_to(b, DOWN+RIGHT)
        label_c = Text("C", color=WHITE, font_size=24).next_to(c, UP+RIGHT)
        label_d = Text("D", color=WHITE, font_size=24).next_to(d, UP+LEFT)
        
        parallelogram_group = VGroup(parallelogram_abcd, label_a, label_b, label_c, label_d)
        parallelogram_group.move_to(ORIGIN)
        self.play(Create(parallelogram_group))
        self.wait(2)
        
        # Action 7: Highlight opposite sides AB and CD
        # Create lines for AB and CD
        line_ab = Line(a, b, color=GREEN, stroke_width=4)
        line_cd = Line(c, d, color=GREEN, stroke_width=4)
        
        self.play(Create(line_ab), Create(line_cd))
        self.wait(2)
        
        # Action 9: Highlight opposite sides BC and AD
        # Create lines for BC and AD
        line_bc = Line(b, c, color=GREEN, stroke_width=4)
        line_ad = Line(d, a, color=GREEN, stroke_width=4)
        
        self.play(Create(line_bc), Create(line_ad))
        self.wait(2)
        
        # Action 11: Add parallel marks on AB // CD
        # Add small marks to indicate parallelism
        mark_ab1 = Line(a + 0.2*UP, a + 0.2*UP + 0.3*RIGHT, color=RED, stroke_width=2)
        mark_ab2 = Line(a + 0.4*UP, a + 0.4*UP + 0.3*RIGHT, color=RED, stroke_width=2)
        mark_cd1 = Line(d + 0.2*DOWN, d + 0.2*DOWN + 0.3*RIGHT, color=RED, stroke_width=2)
        mark_cd2 = Line(d + 0.4*DOWN, d + 0.4*DOWN + 0.3*RIGHT, color=RED, stroke_width=2)
        
        parallel_marks_ab_cd = VGroup(mark_ab1, mark_ab2, mark_cd1, mark_cd2)
        self.play(Create(parallel_marks_ab_cd))
        self.wait(2)
        
        # Action 13: Add parallel marks on BC // AD
        # Add small marks to indicate parallelism
        mark_bc1 = Line(b + 0.2*LEFT, b + 0.2*LEFT + 0.3*UP, color=RED, stroke_width=2)
        mark_bc2 = Line(b + 0.2*LEFT + 0.3*UP, b + 0.2*LEFT + 0.6*UP, color=RED, stroke_width=2)
        mark_ad1 = Line(a + 0.2*RIGHT, a + 0.2*RIGHT + 0.3*UP, color=RED, stroke_width=2)
        mark_ad2 = Line(a + 0.2*RIGHT + 0.3*UP, a + 0.2*RIGHT + 0.6*UP, color=RED, stroke_width=2)
        
        parallel_marks_bc_ad = VGroup(mark_bc1, mark_bc2, mark_ad1, mark_ad2)
        self.play(Create(parallel_marks_bc_ad))
        self.wait(2)
        
        # Action 15: Display definition text
        definition_text = Text("Định nghĩa: Tứ giác có hai cặp cạnh đối diện song song", color=RED, font_size=36)
        definition_text.next_to(parallelogram_group, DOWN, buff=1.5)
        self.play(Write(definition_text))
        self.wait(3)