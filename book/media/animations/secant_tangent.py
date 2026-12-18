"""Original Manim scene (optional production source, not built by Jupyter Book).
Run from repository root: manim -qm --media_dir manim_media book/media/animations/secant_tangent.py SecantTangent
"""
from manim import *

class SecantTangent(Scene):
    def construct(self):
        axes = Axes(x_range=[-1, 3, 1], y_range=[0, 7, 1], x_length=7, y_length=5,
                    axis_config={"include_numbers": True}).shift(DOWN * 0.3)
        graph = axes.plot(lambda x: x*x, x_range=[-1, 2.64], color=TEAL)
        title = MathTex(r"f(x)=x^2,\quad a=1").to_edge(UP)
        h = ValueTracker(1.0)
        base = Dot(axes.c2p(1,1), color=WHITE)
        other = always_redraw(lambda: Dot(axes.c2p(1+h.get_value(), (1+h.get_value())**2), color=GOLD))
        def secant():
            m = 2+h.get_value()
            x0, x1 = max(-1, 1-1/m), min(3, 1+6/m)
            return Line(axes.c2p(x0,1+m*(x0-1)), axes.c2p(x1,1+m*(x1-1)), color=GOLD)
        sec = always_redraw(secant)
        tangent = DashedLine(axes.c2p(0.5,0), axes.c2p(3,5), color=BLUE)
        equation = MathTex(r"m_{\rm sec}=2+h\longrightarrow 2").to_edge(DOWN)
        self.play(Create(axes), Create(graph), Write(title), FadeIn(base, other), Create(sec))
        self.play(Write(equation))
        self.play(h.animate.set_value(0.02), run_time=3)
        self.play(FadeOut(sec, other), Create(tangent))
        self.wait(1)
