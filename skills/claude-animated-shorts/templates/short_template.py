"""
YouTube Shorts şablonu (9:16, 1080x1920, 30 fps) - Manim Community.

Render:
    python -m manim -qh --media_dir media scene.py Short

Örnek konu: "Bir kâğıdı 42 kez katlarsan Ay'a ulaşır."
Yeni bir video için Short.construct içeriğini konuya göre yeniden yaz;
config, caption() ve güvenli alan sabitlerini koru.
"""
from manim import *

# --- Dikey video ayarları (bunları değiştirme) ---
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.frame_rate = 30
config.background_color = "#0f0f1a"

# --- Stil ---
ACCENT = "#ffcc00"
SOFT = "#b8b8d0"
FONT = "Arial"

# --- Güvenli alan (Shorts arayüzü alt ve sağ kenarı kapatır) ---
SAFE_TOP = 6.2
SAFE_BOTTOM = -4.8
SAFE_WIDTH = 7.6


def caption(text, size=64, color=WHITE, max_width=SAFE_WIDTH, weight=BOLD):
    """Ortalanmış, çok satırlı ('\\n' ile), genişliği sınırlı yazı. LaTeX gerektirmez."""
    lines = VGroup(
        *[Text(line, font=FONT, font_size=size, color=color, weight=weight)
          for line in text.split("\n")]
    ).arrange(DOWN, buff=0.18 * size / 64)
    if lines.width > max_width:
        lines.scale_to_fit_width(max_width)
    return lines


class Short(Scene):
    def construct(self):
        # 1) HOOK - ilk 2 saniye
        hook = caption("Bir kâğıdı 42 kez\nkatlasan ne olur?", 100, ACCENT)
        self.play(Write(hook), run_time=1.4)
        self.wait(0.8)
        self.play(hook.animate.scale(0.6).move_to([0, SAFE_TOP - 0.6, 0]), run_time=0.7)

        # 2) Adımlar: her katlamada kalınlık iki katına çıkar (0,1 mm x 2^n)
        steps = [
            (0, "0,1 mm", "bir kâğıt", 0.3),
            (10, "10 cm", "bir telefon boyu", 1.4),
            (20, "105 m", "bir gökdelen", 3.2),
            (30, "107 km", "uzayın sınırı!", 6.0),
            (42, "440.000 km", "Ay'ı geçti!", 8.8),
        ]
        base_y = SAFE_BOTTOM + 0.4
        ground = Line([-3.8, base_y, 0], [3.8, base_y, 0], color=SOFT, stroke_width=4)

        def make_bar(h):
            bar = Rectangle(width=1.6, height=h, fill_color=ACCENT,
                            fill_opacity=1, stroke_width=0)
            return bar.move_to([-2.4, base_y, 0], aligned_edge=DOWN)

        def make_info(n, thick, compare):
            g = VGroup(
                caption(f"{n} kat", 64, WHITE, max_width=4.0),
                caption(thick, 84, ACCENT, max_width=4.0),
                caption(compare, 52, SOFT, max_width=4.0, weight=NORMAL),
            ).arrange(DOWN, buff=0.35)
            return g.move_to([1.2, 0.5, 0])

        bar = make_bar(steps[0][3])
        info = make_info(*steps[0][:3])
        self.play(Create(ground), GrowFromEdge(bar, DOWN), FadeIn(info, shift=UP * 0.4))
        self.wait(1.0)

        for n, thick, compare, h in steps[1:]:
            new_info = make_info(n, thick, compare)
            self.play(
                Transform(bar, make_bar(h)),
                FadeOut(info, shift=UP * 0.4),
                FadeIn(new_info, shift=UP * 0.4),
                run_time=1.1,
            )
            info = new_info
            self.wait(1.3)

        # Ay vurgusu
        moon = Circle(radius=0.55, color=WHITE, fill_color="#e8e8f0", fill_opacity=1)
        moon.next_to(bar, UP, buff=0.15)
        self.play(GrowFromCenter(moon), Flash(moon, color=ACCENT, line_length=0.5))
        self.wait(1.2)

        # 3) KAPANIŞ
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        outro = VGroup(
            caption("Sadece 42 katlama!", 88, ACCENT),
            caption("Daha fazlası için\ntakip et", 64, WHITE),
        ).arrange(DOWN, buff=0.8)
        self.play(FadeIn(outro, scale=0.9), run_time=0.8)
        self.wait(1.6)
