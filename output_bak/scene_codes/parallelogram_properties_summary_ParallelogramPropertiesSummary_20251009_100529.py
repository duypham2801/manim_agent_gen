# Generated Manim code for scene: parallelogram_properties_summary
# Class: ParallelogramPropertiesSummary
# Generated at: 20251009_100529

from manim import *

class ParallelogramPropertiesSummary(Scene):
    def construct(self):
        # Create a parallelogram for demonstration
        parallelogram = Polygon(
            [-2, -1, 0], [1, -1, 0], [2.5, 1.5, 0], [-0.5, 1.5, 0],
            fill_opacity=0.2, fill_color=GRAY, stroke_color=WHITE, stroke_width=2
        )
        
        # Add vertex labels
        vertex_a = Dot([-2, -1, 0], color=WHITE)
        vertex_b = Dot([1, -1, 0], color=WHITE)
        vertex_c = Dot([2.5, 1.5, 0], color=WHITE)
        vertex_d = Dot([-0.5, 1.5, 0], color=WHITE)
        
        label_a = Text("A", font_size=24).next_to(vertex_a, DOWN+LEFT)
        label_b = Text("B", font_size=24).next_to(vertex_b, DOWN+RIGHT)
        label_c = Text("C", font_size=24).next_to(vertex_c, UP+RIGHT)
        label_d = Text("D", font_size=24).next_to(vertex_d, UP+LEFT)
        
        # Display title
        properties_title = Text("Tính chất của Hình Bình Hành", font_size=42, color=WHITE)
        properties_title.to_edge(UP)
        self.play(Write(properties_title))
        self.wait(3)
        
        # Show parallelogram
        self.play(Create(parallelogram), Create(vertex_a), Create(vertex_b), 
                 Create(vertex_c), Create(vertex_d))
        self.play(Write(label_a), Write(label_b), Write(label_c), Write(label_d))
        self.wait(2)
        
        # Property 1: Opposite sides are equal
        property1_text = Text("1. Các cặp cạnh đối diện bằng nhau: AB = CD, BC = AD", 
                             font_size=32, color=GREEN)
        property1_text.to_edge(LEFT).shift(UP*2)
        self.play(Write(property1_text))
        self.wait(4)
        
        # Highlight side lengths
        side_ab = Line([-2, -1, 0], [1, -1, 0], color=GREEN, stroke_width=4)
        side_cd = Line([-0.5, 1.5, 0], [2.5, 1.5, 0], color=GREEN, stroke_width=4)
        side_bc = Line([1, -1, 0], [2.5, 1.5, 0], color=GREEN, stroke_width=4)
        side_ad = Line([-2, -1, 0], [-0.5, 1.5, 0], color=GREEN, stroke_width=4)
        
        ab_label = Text("3.16", font_size=20, color=GREEN).next_to(side_ab, DOWN)
        cd_label = Text("3.16", font_size=20, color=GREEN).next_to(side_cd, UP)
        bc_label = Text("3.61", font_size=20, color=GREEN).next_to(side_bc, RIGHT)
        ad_label = Text("3.61", font_size=20, color=GREEN).next_to(side_ad, LEFT)
        
        self.play(Create(side_ab), Create(side_cd), Create(side_bc), Create(side_ad))
        self.play(Write(ab_label), Write(cd_label), Write(bc_label), Write(ad_label))
        self.wait(4)
        self.play(FadeOut(side_ab), FadeOut(side_cd), FadeOut(side_bc), FadeOut(side_ad),
                 FadeOut(ab_label), FadeOut(cd_label), FadeOut(bc_label), FadeOut(ad_label))
        self.wait(2)
        
        # Property 2: Opposite angles are equal
        property2_text = Text("2. Các góc đối diện bằng nhau: ∠A = ∠C, ∠B = ∠D", 
                             font_size=32, color=GREEN)
        property2_text.move_to(property1_text.get_center())
        self.play(ReplacementTransform(property1_text, property2_text))
        self.wait(4)
        
        # Highlight opposite angles A and C
        angle_a_arc = Arc(radius=0.8, start_angle=PI*0.2, angle=-PI*0.4, color=GREEN, stroke_width=3)
        angle_a_arc.move_to([-2, -1, 0])
        angle_c_arc = Arc(radius=0.8, start_angle=PI*1.2, angle=-PI*0.4, color=GREEN, stroke_width=3)
        angle_c_arc.move_to([2.5, 1.5, 0])
        
        self.play(Create(angle_a_arc), Create(angle_c_arc))
        self.wait(3)
        self.play(FadeOut(angle_a_arc), FadeOut(angle_c_arc))
        self.wait(2)
        
        # Property 3: Adjacent angles are supplementary
        property3_text = Text("3. Các góc kề bù nhau: ∠A + ∠B = 180°", 
                             font_size=32, color=GREEN)
        property3_text.move_to(property2_text.get_center())
        self.play(ReplacementTransform(property2_text, property3_text))
        self.wait(4)
        
        # Highlight adjacent angles A and B
        angle_a_adj = Arc(radius=0.8, start_angle=PI*0.2, angle=-PI*0.4, color=GREEN, stroke_width=3)
        angle_a_adj.move_to([-2, -1, 0])
        angle_b_adj = Arc(radius=0.8, start_angle=-PI*0.2, angle=-PI*0.4, color=GREEN, stroke_width=3)
        angle_b_adj.move_to([1, -1, 0])
        
        self.play(Create(angle_a_adj), Create(angle_b_adj))
        self.wait(3)
        self.play(FadeOut(angle_a_adj), FadeOut(angle_b_adj))
        self.wait(2)
        
        # Property 4: Diagonals bisect each other
        property4_text = Text("4. Đường chéo cắt nhau tại trung điểm", 
                             font_size=32, color=GREEN)
        property4_text.move_to(property3_text.get_center())
        self.play(ReplacementTransform(property3_text, property4_text))
        self.wait(4)
        
        # Draw diagonals
        diagonal_ac = Line([-2, -1, 0], [2.5, 1.5, 0], color=GREEN, stroke_width=2)
        diagonal_bd = Line([1, -1, 0], [-0.5, 1.5, 0], color=GREEN, stroke_width=2)
        
        self.play(Create(diagonal_ac), Create(diagonal_bd))
        self.wait(4)
        
        # Mark intersection point
        intersection_point = Dot([0.25, 0.25, 0], color=RED, radius=0.1)
        intersection_label = Text("O (trung điểm)", font_size=20, color=RED).next_to(intersection_point, RIGHT)
        
        self.play(Create(intersection_point), Write(intersection_label))
        self.wait(3)
        self.wait(2)
        
        # Summary
        summary_text = Text("Đặc điểm nhận biết: 2 cặp cạnh đối song song và bằng nhau", 
                           font_size=36, color=RED)
        summary_text.to_edge(DOWN)
        self.play(Write(summary_text))
        self.wait(5)
        self.wait(3)
        
        # Fade out all elements
        all_elements = VGroup(
            properties_title, property4_text, summary_text,
            parallelogram, vertex_a, vertex_b, vertex_c, vertex_d,
            label_a, label_b, label_c, label_d,
            diagonal_ac, diagonal_bd, intersection_point, intersection_label
        )
        self.play(FadeOut(all_elements))
        self.wait(2)