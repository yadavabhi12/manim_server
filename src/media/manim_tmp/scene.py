from manim import *

class LLMSimple(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=45 * DEGREES)
        
        # Scene 1: Tokenization
        title = Text("LLM: Predicting Next Word", font_size=36, color=BLUE)
        title.to_edge(UP)
        self.add_fixed_in_frame_mobjects(title)
        self.play(Write(title))
        
        input_text = Text("The cat sat on the", font_size=32)
        self.add_fixed_in_frame_mobjects(input_text)
        self.play(FadeIn(input_text))
        self.wait(1)
        
        caption = Text("Step 1: Tokenization", font_size=24, color=YELLOW)
        caption.to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(caption)
        self.play(Write(caption))
        
        # Create token blocks
        tokens = ["The", "cat", "sat", "on", "the"]
        token_blocks = VGroup()
        colors = [BLUE, GREEN, RED, ORANGE, PURPLE]
        
        for i, (token, color) in enumerate(zip(tokens, colors)):
            cube = Cube(side_length=0.8, fill_opacity=0.7, color=color)
            label = Text(token, font_size=18, color=WHITE)
            label.rotate(PI/2, axis=RIGHT)
            label.move_to(cube)
            block = VGroup(cube, label)
            block.shift(LEFT * 4 + RIGHT * i * 2)
            token_blocks.add(block)
        
        self.play(FadeOut(input_text))
        self.play(*[FadeIn(b) for b in token_blocks], run_time=2)
        self.wait(1)
        self.play(FadeOut(caption))
        
        # Scene 2: Embedding
        caption2 = Text("Step 2: Embedding Vectors", font_size=24, color=GREEN)
        caption2.to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(caption2)
        self.play(Write(caption2))
        
        vectors = VGroup()
        for i, (block, color) in enumerate(zip(token_blocks, colors)):
            arrow = Arrow3D(block.get_center(), block.get_center() + UP * 2, color=color)
            vectors.add(arrow)
        
        self.play(*[Create(v) for v in vectors], run_time=2)
        self.wait(1)
        self.play(FadeOut(caption2))
        
        # Scene 3: Attention
        caption3 = Text("Step 3: Self-Attention", font_size=24, color=PINK)
        caption3.to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(caption3)
        self.play(Write(caption3))
        
        # Attention line from last to "cat"
        attention = Line3D(
            vectors[-1].get_end(),
            vectors[1].get_end(),
            color=YELLOW,
            thickness=0.04
        )
        self.play(Create(attention), run_time=1.5)
        self.play(Wiggle(token_blocks[1]))
        self.wait(1)
        self.play(FadeOut(caption3))
        
        # Scene 4: Output
        caption4 = Text("Step 4: Prediction", font_size=24, color=ORANGE)
        caption4.to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(caption4)
        self.play(Write(caption4))
        
        self.move_camera(phi=70 * DEGREES, theta=-90 * DEGREES, run_time=2)
        
        # Probability bars
        words = ["mat", "floor", "dog"]
        probs = [0.65, 0.20, 0.05]
        bars = VGroup()
        
        for i, (word, prob) in enumerate(zip(words, probs)):
            bar = Prism(dimensions=[0.6, 0.6, prob * 6], color=interpolate_color(RED, GREEN, prob))
            bar.move_to(LEFT * 2 + RIGHT * i * 2 + UP * prob * 3)
            
            label = Text(word, font_size=18)
            label.rotate(PI/2, axis=RIGHT)
            label.next_to(bar, DOWN)
            
            prob_text = Text(f"{prob:.2f}", font_size=16, color=YELLOW)
            prob_text.rotate(PI/2, axis=RIGHT)
            prob_text.next_to(bar, UP)
            
            bars.add(VGroup(bar, label, prob_text))
        
        self.play(*[GrowFromCenter(b[0]) for b in bars], run_time=2)
        self.play(*[Write(b[1]) for b in bars], *[Write(b[2]) for b in bars])
        self.wait(1)
        
        # Highlight winner
        self.play(bars[0][0].animate.set_color(GOLD), Flash(bars[0][0].get_top()))
        
        result = Text("The cat sat on the mat", font_size=32, color=GREEN)
        result.to_edge(UP).shift(DOWN * 0.5)
        self.add_fixed_in_frame_mobjects(result)
        self.play(Write(result))
        self.wait(2)
