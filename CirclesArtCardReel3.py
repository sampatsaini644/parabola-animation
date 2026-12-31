from manim import *
import numpy as np

# ============================================================
# CONFIGURATION
# ============================================================

config.pixel_width = 1080
config.pixel_height = 1920

config.frame_width = 9
config.frame_height = 16

config.frame_rate = 30
config.renderer = "cairo"


# ============================================================
# BACKGROUND COLORS
# ============================================================

BG_DARK = "#020817"
BG_CENTER = "#123D75"
BG_GLOW = "#1B5BA0"

PINK = "#FF69B4"
WHITE_COLOR = "#FFFFFF"


# ============================================================
# 24 CARD COLORS
# ============================================================

CARD_COLORS = [
    "#B25384",
    "#056AB3",
    "#043C96",
    "#1E9D5B",
    "#D79804",
    "#D625B6",
    "#2892EE",
    "#E72D49",
    "#A3E428",
    "#19CADE",
    "#C5247A",
    "#8DC91E",
    "#C05B13",
    "#7B61FF",
    "#00A896",
    "#FF6B6B",
    "#6C63FF",
    "#E09F3E",
    "#3A86FF",
    "#8338EC",
    "#FB5607",
    "#2A9D8F",
    "#E76F51",
    "#4361EE",
]


# ============================================================
# 24 BEAUTIFUL CIRCLE ART TOPICS — SET 3
# ============================================================

CARDS = [

    ("DIAMOND MANDALA", r"x^2+y^2=R^2", "diamond_mandala"),

    ("TWISTED FLOWER", r"\theta=\frac{2\pi}{10}", "twisted_flower"),

    ("DOUBLE STAR CIRCLES", r"N=12", "double_star"),

    ("SPIRAL ROSETTE", r"r=a+b\theta", "spiral_rosette"),

    ("HEXAGONAL BLOOM", r"\theta=\frac{2\pi}{6}", "hexagonal_bloom"),

    ("MOONLIGHT MANDALA", r"r=R", "moonlight_mandala"),

    ("RADIANT SUNBURST", r"\theta=\frac{2\pi}{48}", "sunburst"),

    ("TRIANGLE FLOWER", r"\theta=\frac{2\pi}{3}", "triangle_flower"),

    ("ORBITAL MANDALA", r"x=R\cos\theta", "orbital_mandala"),

    ("EIGHT POINT STAR", r"\theta=\frac{2\pi}{8}", "eight_point_star"),

    ("RAIN DROP FLOWER", r"r=R\sin\theta", "raindrop_flower"),

    ("CIRCLE MOSAIC", r"(x-h)^2+(y-k)^2=r^2", "circle_mosaic"),

    ("WAVE MANDALA", r"r=1+a\sin(n\theta)", "wave_mandala"),

    ("CRYSTAL WHEEL", r"\theta=\frac{2\pi}{12}", "crystal_wheel"),

    ("PETAL GALAXY", r"N=8+4n", "petal_galaxy"),

    ("CIRCLE CONSTELLATION", r"\theta=\frac{2\pi}{20}", "circle_constellation"),

    ("LOTUS STAR", r"\theta=\frac{2\pi}{12}", "lotus_star"),

    ("INTERLOCKING WHEEL", r"d=2r", "interlocking_wheel"),

    ("HEXAGONAL WEB", r"\theta=\frac{2\pi}{6}", "hexagonal_web"),

    ("INFINITE STAR FLOWER", r"N=16", "infinite_star_flower"),

    ("CELESTIAL BLOSSOM", r"\theta=\frac{2\pi}{14}", "celestial_blossom"),

    ("FRACTAL CIRCLES", r"N=6+6n", "fractal_circles"),

    ("ROYAL MANDALA", r"N=32", "royal_mandala"),

    ("INFINITY UNIVERSE", r"x^2+y^2=R^2", "infinity_universe"),

]

# ============================================================
# BACKGROUND
# ============================================================

def create_background():

    bg = Rectangle(
        width=config.frame_width + 1,
        height=config.frame_height + 1,
        stroke_width=0,
        fill_color=BG_DARK,
        fill_opacity=1,
    )

    glow = VGroup()

    for i in range(30):

        circle = Circle(
            radius=5.5 - i * 0.15,
            stroke_width=0,
            fill_color=BG_GLOW,
            fill_opacity=0.025,
        )

        circle.move_to(ORIGIN)
        glow.add(circle)

    return VGroup(bg, glow)


# ============================================================
# BRAND LOGO
# ============================================================

def create_logo():

    flower_center = DOWN * 4.9

    petals = VGroup()

    for i in range(6):

        angle = i * TAU / 6

        petal = Ellipse(
            width=0.18,
            height=0.45,
            stroke_width=0.1,
            fill_color=WHITE,
            fill_opacity=1,
        )

        petal.move_to(
            flower_center +
            np.array([
                0.31 * np.cos(angle),
                0.31 * np.sin(angle),
                0,
            ])
        )

        petal.rotate(angle - PI / 2)

        petals.add(petal)

    core = Circle(
        radius=0.09,
        stroke_width=0,
        fill_color=YELLOW,
        fill_opacity=1,
    ).move_to(flower_center)

    brand = Text(
        "MATHSPHARE",
        font="Arial",
        font_size=14,
        weight=BOLD,
        color=WHITE,
    )

    brand.next_to(petals, DOWN, buff=0.22)

    return VGroup(petals, core, brand)


# ============================================================
# GEOMETRY HELPER — 24 BEAUTIFUL CIRCLE ART DESIGNS (SET 3)
# ============================================================

def make_diagram(kind, color):

    group = VGroup()

    SCALE = 0.70
    CENTER = UP * 0.15

    # --------------------------------------------------------
    # COORDINATE SYSTEM
    # --------------------------------------------------------

    def P(x, y):
        return CENTER + np.array([
            x * SCALE,
            y * SCALE,
            0
        ])

    # --------------------------------------------------------
    # CIRCLE
    # --------------------------------------------------------

    def C(x=0, y=0, r=1, col=None, width=4):

        if col is None:
            col = color

        return Circle(
            radius=r * SCALE,
            color=col,
            stroke_width=width
        ).move_to(P(x, y))

    # --------------------------------------------------------
    # DOT
    # --------------------------------------------------------

    def D(x, y, col=YELLOW, radius=0.045):

        return Dot(
            P(x, y),
            color=col,
            radius=radius
        )

    # --------------------------------------------------------
    # LINE
    # --------------------------------------------------------

    def L(x1, y1, x2, y2, col=WHITE, width=2):

        return Line(
            P(x1, y1),
            P(x2, y2),
            color=col,
            stroke_width=width
        )

    # --------------------------------------------------------
    # POLYGON
    # --------------------------------------------------------

    def polygon(n, radius=1, col=WHITE, rotation=0):

        points = [
            P(
                radius * np.cos(rotation + TAU * i / n),
                radius * np.sin(rotation + TAU * i / n)
            )
            for i in range(n)
        ]

        obj = Polygon(*points)
        obj.set_fill(opacity=0)
        obj.set_stroke(col, width=2)

        return obj

    # --------------------------------------------------------
    # RING OF CIRCLES
    # --------------------------------------------------------

    def ring_of_circles(
        count,
        distance,
        radius,
        rotation=PI/2,
        col=None
    ):

        if col is None:
            col = color

        result = VGroup()

        for i in range(count):

            angle = rotation + TAU * i / count

            x = distance * np.cos(angle)
            y = distance * np.sin(angle)

            result.add(
                C(x, y, radius, col)
            )

        return result

    # --------------------------------------------------------
    # PETALS
    # --------------------------------------------------------

    def petals(
        count,
        radius=0.7,
        col=None,
        distance=0.8,
        rotation=0
    ):

        if col is None:
            col = color

        result = VGroup()

        for i in range(count):

            angle = rotation + TAU * i / count

            x = distance * np.cos(angle)
            y = distance * np.sin(angle)

            result.add(
                C(x, y, radius, col, 3)
            )

        return result

    # --------------------------------------------------------
    # CIRCULAR DOTS
    # --------------------------------------------------------

    def circular_dots(count, radius, col=YELLOW):

        result = VGroup()

        for i in range(count):

            angle = TAU * i / count

            x = radius * np.cos(angle)
            y = radius * np.sin(angle)

            result.add(
                D(x, y, col)
            )

        return result

    # ========================================================
    # 1. DIAMOND MANDALA
    # ========================================================

    if kind == "diamond_mandala":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=1.3, col=YELLOW),

            polygon(4, 1.55, BLUE, PI/4),
            polygon(4, 1.55, PINK),

            polygon(8, 1.15, color, PI/8),

            petals(8, 0.65, YELLOW, 0.65),
            petals(8, 0.35, WHITE, 0.65, PI/8),

            ring_of_circles(16, 1.5, 0.1, col=BLUE),

            C(r=0.2, col=PINK)
        )

    # ========================================================
    # 2. TWISTED FLOWER
    # ========================================================

    elif kind == "twisted_flower":

        group.add(
            C(r=1.7, col=WHITE),

            petals(10, 0.9, color, 0.85),
            petals(10, 0.9, BLUE, 0.85, PI/10),

            petals(10, 0.45, YELLOW, 0.5, PI/20),

            ring_of_circles(20, 1.45, 0.1, col=PINK),

            C(r=0.35, col=WHITE),
            C(r=0.15, col=YELLOW)
        )

    # ========================================================
    # 3. DOUBLE STAR CIRCLES
    # ========================================================

    elif kind == "double_star":

        group.add(
            C(r=1.7, col=WHITE),

            polygon(12, 1.5, BLUE),
            polygon(12, 1.5, YELLOW, PI/12),

            polygon(6, 1.1, PINK),
            polygon(6, 1.1, color, PI/6),

            ring_of_circles(12, 1.5, 0.12, col=WHITE),

            C(r=0.3, col=YELLOW)
        )

    # ========================================================
    # 4. SPIRAL ROSETTE
    # ========================================================

    elif kind == "spiral_rosette":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=0.25, col=YELLOW)
        )

        for arm in range(3):

            points = []

            for t in np.linspace(0, 5*PI, 120):

                radius = 0.08 + 0.052*t
                angle = t + arm*TAU/3

                points.append(
                    P(
                        radius*np.cos(angle),
                        radius*np.sin(angle)
                    )
                )

            curve = VMobject()
            curve.set_points_smoothly(points)
            curve.set_stroke(color, width=3)

            group.add(curve)

        group.add(
            ring_of_circles(24, 1.55, 0.09, col=PINK)
        )

    # ========================================================
    # 5. HEXAGONAL BLOOM
    # ========================================================

    elif kind == "hexagonal_bloom":

        group.add(
            C(r=1.7, col=WHITE),

            polygon(6, 1.55, YELLOW),
            polygon(6, 1.25, BLUE, PI/6),

            petals(6, 0.75, color, 0.75),
            petals(6, 0.4, PINK, 0.75, PI/6),

            ring_of_circles(12, 1.5, 0.12, col=WHITE),

            C(r=0.25, col=YELLOW)
        )

    # ========================================================
    # 6. MOONLIGHT MANDALA
    # ========================================================

    elif kind == "moonlight_mandala":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=1.3, col=BLUE),
            C(r=0.8, col=YELLOW),

            petals(12, 0.65, color, 0.8),
            petals(12, 0.35, PINK, 0.8, PI/12),

            ring_of_circles(24, 1.5, 0.09, col=WHITE),

            polygon(12, 1.15, YELLOW),

            C(r=0.2, col=WHITE)
        )

    # ========================================================
    # 7. RADIANT SUNBURST
    # ========================================================

    elif kind == "sunburst":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=1.25, col=YELLOW),
            C(r=0.65, col=PINK)
        )

        for i in range(48):

            angle = TAU*i/48

            group.add(
                L(
                    0, 0,
                    1.65*np.cos(angle),
                    1.65*np.sin(angle),
                    color if i%2 == 0 else BLUE,
                    2
                )
            )

        group.add(
            petals(16, 0.4, WHITE, 0.8),
            circular_dots(32, 1.5, YELLOW),

            C(r=0.25, col=WHITE)
        )

    # ========================================================
    # 8. TRIANGLE FLOWER
    # ========================================================

    elif kind == "triangle_flower":

        group.add(
            C(r=1.7, col=WHITE),

            polygon(3, 1.5, YELLOW, PI/2),
            polygon(3, 1.5, BLUE, -PI/2),

            polygon(6, 1.1, PINK),

            petals(6, 0.65, color, 0.65),
            petals(6, 0.35, WHITE, 0.65, PI/6),

            ring_of_circles(12, 1.5, 0.1, col=YELLOW),

            C(r=0.2, col=PINK)
        )

    # ========================================================
    # 9. ORBITAL MANDALA
    # ========================================================

    elif kind == "orbital_mandala":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=0.3, col=YELLOW)
        )

        for i in range(12):

            angle = TAU*i/12

            orbit = Ellipse(
                width=2.8*SCALE,
                height=0.65*SCALE
            )

            orbit.rotate(angle)
            orbit.move_to(CENTER)
            orbit.set_stroke(color, width=3)

            group.add(orbit)

        group.add(
            ring_of_circles(12, 1.45, 0.13, col=PINK),
            circular_dots(24, 1.6, YELLOW),

            C(r=0.12, col=WHITE)
        )

    # ========================================================
    # 10. EIGHT POINT STAR
    # ========================================================

    elif kind == "eight_point_star":

        group.add(
            C(r=1.7, col=WHITE),

            polygon(8, 1.55, YELLOW, PI/8),
            polygon(8, 1.55, BLUE),

            polygon(16, 1.15, PINK),

            petals(8, 0.6, color, 0.65),

            ring_of_circles(16, 1.5, 0.1, col=WHITE),

            C(r=0.3, col=YELLOW)
        )

    # ========================================================
    # 11. RAIN DROP FLOWER
    # ========================================================

    elif kind == "raindrop_flower":

        group.add(
            C(r=1.7, col=WHITE),

            petals(12, 0.95, BLUE, 0.75),
            petals(12, 0.65, color, 0.75, PI/24),

            petals(12, 0.3, YELLOW, 0.4, PI/12),

            ring_of_circles(24, 1.5, 0.1, col=PINK),

            C(r=0.25, col=WHITE)
        )

    # ========================================================
    # 12. CIRCLE MOSAIC
    # ========================================================

    elif kind == "circle_mosaic":

        for row in range(-3, 4):

            for col in range(-3, 4):

                x = col*0.48
                y = row*0.48

                if x*x + y*y <= 2.5:

                    group.add(
                        C(
                            x, y, 0.42,
                            color if (row+col)%2 == 0 else BLUE,
                            2
                        )
                    )

                    group.add(
                        D(
                            x, y,
                            YELLOW,
                            0.025
                        )
                    )

        group.add(
            C(r=1.65, col=WHITE),
            C(r=0.25, col=PINK)
        )

    # ========================================================
    # 13. WAVE MANDALA
    # ========================================================

    elif kind == "wave_mandala":

        group.add(
            C(r=1.7, col=WHITE)
        )

        for i in range(6):

            points = []

            phase = TAU*i/6

            for t in np.linspace(0, TAU, 120):

                radius = 1.0 + 0.25*np.sin(6*t + phase)

                points.append(
                    P(
                        radius*np.cos(t),
                        radius*np.sin(t)
                    )
                )

            curve = VMobject()
            curve.set_points_smoothly(points)
            curve.set_stroke(
                color if i%2 == 0 else YELLOW,
                width=2.5
            )

            group.add(curve)

        group.add(
            C(r=0.35, col=PINK),
            C(r=0.15, col=WHITE)
        )

    # ========================================================
    # 14. CRYSTAL WHEEL
    # ========================================================

    elif kind == "crystal_wheel":

        group.add(
            C(r=1.7, col=WHITE),

            polygon(12, 1.55, BLUE),
            polygon(12, 1.25, YELLOW, PI/12),

            polygon(6, 0.85, PINK),
            polygon(6, 0.55, color, PI/6),

            ring_of_circles(24, 1.5, 0.09, col=WHITE),

            C(r=0.2, col=YELLOW)
        )

    # ========================================================
    # 15. PETAL GALAXY
    # ========================================================

    elif kind == "petal_galaxy":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=0.2, col=YELLOW)
        )

        for layer in range(4):

            count = 8 + layer*4
            distance = 0.4 + layer*0.3
            radius = 0.35 + layer*0.12

            group.add(
                petals(
                    count,
                    radius,
                    color if layer%2 == 0 else BLUE,
                    distance,
                    layer*PI/16
                )
            )

        group.add(
            ring_of_circles(24, 1.5, 0.08, col=PINK)
        )

    # ========================================================
    # 16. CIRCLE CONSTELLATION
    # ========================================================

    elif kind == "circle_constellation":

        points = []

        for i in range(20):

            angle = TAU*i/20

            x = 1.5*np.cos(angle)
            y = 1.5*np.sin(angle)

            points.append((x, y))

        for i in range(20):

            x1, y1 = points[i]
            x2, y2 = points[(i+1)%20]

            group.add(
                L(x1, y1, x2, y2, color, 2)
            )

            group.add(
                D(x1, y1, YELLOW, 0.07)
            )

            for j in range(i+2, 20, 3):

                x2, y2 = points[j]

                group.add(
                    L(x1, y1, x2, y2, BLUE, 1)
                )

        group.add(
            C(r=1.5, col=WHITE),
            C(r=0.35, col=PINK)
        )

    # ========================================================
    # 17. LOTUS STAR
    # ========================================================

    elif kind == "lotus_star":

        group.add(
            C(r=1.7, col=WHITE),

            petals(12, 0.85, PINK, 0.85),
            petals(12, 0.6, color, 0.85, PI/24),

            polygon(12, 1.5, BLUE),
            polygon(6, 1.1, YELLOW, PI/6),

            ring_of_circles(24, 1.5, 0.09, col=WHITE),

            C(r=0.3, col=YELLOW)
        )

    # ========================================================
    # 18. INTERLOCKING WHEEL
    # ========================================================

    elif kind == "interlocking_wheel":

        group.add(
            C(r=1.7, col=WHITE)
        )

        group.add(
            ring_of_circles(12, 0.8, 0.8, col=color)
        )

        group.add(
            ring_of_circles(
                12,
                1.35,
                0.35,
                rotation=PI/12,
                col=YELLOW
            )
        )

        group.add(
            C(r=0.5, col=BLUE),
            C(r=0.2, col=PINK),

            circular_dots(24, 1.55, WHITE)
        )

    # ========================================================
    # 19. HEXAGONAL WEB
    # ========================================================

    elif kind == "hexagonal_web":

        group.add(
            C(r=1.7, col=WHITE)
        )

        for r in [0.4, 0.8, 1.2, 1.6]:

            group.add(
                polygon(6, r, color, PI/6)
            )

        for i in range(12):

            angle = TAU*i/12

            group.add(
                L(
                    0, 0,
                    1.6*np.cos(angle),
                    1.6*np.sin(angle),
                    YELLOW,
                    2
                )
            )

        group.add(
            ring_of_circles(12, 1.5, 0.1, col=PINK),
            C(r=0.25, col=WHITE)
        )

    # ========================================================
    # 20. INFINITE STAR FLOWER
    # ========================================================

    elif kind == "infinite_star_flower":

        group.add(
            C(r=1.7, col=WHITE),

            polygon(12, 1.55, YELLOW),
            polygon(12, 1.55, BLUE, PI/12),

            petals(16, 0.7, color, 0.75),
            petals(16, 0.35, PINK, 0.75, PI/32),

            ring_of_circles(32, 1.5, 0.07, col=WHITE),

            C(r=0.2, col=YELLOW)
        )

    # ========================================================
    # 21. CELESTIAL BLOSSOM
    # ========================================================

    elif kind == "celestial_blossom":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=1.3, col=BLUE),

            petals(14, 0.8, color, 0.8),
            petals(14, 0.45, YELLOW, 0.8, PI/28),

            polygon(14, 1.5, PINK),

            ring_of_circles(28, 1.55, 0.08, col=WHITE),

            C(r=0.3, col=YELLOW)
        )

    # ========================================================
    # 22. FRACTAL CIRCLES
    # ========================================================

    elif kind == "fractal_circles":

        group.add(
            C(r=1.65, col=WHITE)
        )

        for layer in range(3):

            count = 6 + layer*6
            distance = 0.45 + layer*0.4
            radius = 0.45 - layer*0.1

            for i in range(count):

                angle = TAU*i/count

                x = distance*np.cos(angle)
                y = distance*np.sin(angle)

                group.add(
                    C(
                        x, y, radius,
                        color if layer%2 == 0 else YELLOW,
                        2
                    )
                )

        group.add(
            C(r=0.3, col=PINK),
            C(r=0.12, col=WHITE)
        )

    # ========================================================
    # 23. ROYAL MANDALA
    # ========================================================

    elif kind == "royal_mandala":

        group.add(
            C(r=1.75, col=WHITE),
            C(r=1.45, col=YELLOW),

            polygon(16, 1.55, BLUE),
            polygon(8, 1.25, PINK, PI/8),

            petals(16, 0.8, color, 0.85),
            petals(16, 0.4, YELLOW, 0.85, PI/32),

            ring_of_circles(32, 1.55, 0.08, col=WHITE),

            C(r=0.4, col=BLUE),
            C(r=0.2, col=WHITE)
        )

    # ========================================================
    # 24. INFINITY UNIVERSE
    # ========================================================

    elif kind == "infinity_universe":

        group.add(
            C(r=1.75, col=WHITE),
            C(r=1.5, col=YELLOW),
            C(r=1.2, col=BLUE),

            polygon(12, 1.55, PINK),
            polygon(8, 1.25, color, PI/8),
            polygon(6, 0.9, YELLOW),

            petals(24, 0.65, color, 0.9),
            petals(12, 0.4, WHITE, 0.6, PI/24),

            ring_of_circles(24, 1.65, 0.08, col=PINK),

            circular_dots(32, 1.45, YELLOW),

            C(r=0.45, col=WHITE),
            C(r=0.2, col=BLUE)
        )

    # ========================================================
    # UNKNOWN KIND SAFETY
    # ========================================================

    else:

        raise ValueError(
            f"Unknown diagram kind: {kind}"
        )

    # ========================================================
    # FINAL RETURN
    # ========================================================

    group.set_z_index(5)

    return group

# ============================================================
# MAIN SCENE
# ============================================================

class CirclesArt3(ThreeDScene):

    def construct(self):

        # ----------------------------------------------------
        # BACKGROUND
        # ----------------------------------------------------

        background = create_background()

        self.add(background)

        background_glow = background[1]

        # ----------------------------------------------------
        # LOGO
        # ----------------------------------------------------

        logo = create_logo()

        self.add(logo)

        # ----------------------------------------------------
        # MAIN TITLE
        # ----------------------------------------------------

        title_panel = RoundedRectangle(
            width=8,
            height=1.15,
            corner_radius=0.3,
            stroke_width=2,
            fill_opacity=0.16,
        )

        title_panel.set_fill(
            CARD_COLORS[0],
            opacity=0.16,
        )
        
        title_panel.set_stroke(
            CARD_COLORS[0],
            width=2,
        )

        title_panel.move_to(UP * 4.5)

        

        main_title = Text(
            "Circle Math ART | AWESOME",
            font="Arial",
            font_size=37,
            weight=BOLD,
            slant=ITALIC,
            color=WHITE,
        )

        main_title.scale_to_fit_width(7.4)
        main_title.move_to(title_panel)

        self.play(
            FadeIn(title_panel),
            FadeIn(main_title),
            run_time=0.2,
        )

        # ----------------------------------------------------
        # GLASS CARD FUNCTION
        # ----------------------------------------------------

        def glass_card(width=6.6, height=8.5):

            return RoundedRectangle(
                width=width,
                height=height,
                corner_radius=0.65,
                stroke_width=2,
                fill_opacity=0.18,
            )

        # ----------------------------------------------------
        # PREVIOUS CARDS
        # ----------------------------------------------------

        previous_cards = []

        # ----------------------------------------------------
        # SHOW CARD FUNCTION
        # ----------------------------------------------------

        def show_card(index, title, formula, kind, color):

            

            # -----------------------------------------------
            # CARD BACKGROUND
            # -----------------------------------------------

            card = glass_card()

            card.set_fill(
                color,
                opacity=0.15,
            )

            card.set_stroke(
                color,
                width=2,
            )

            # -----------------------------------------------
            # TITLE BAR
            # -----------------------------------------------

            title_bar = RoundedRectangle(
                width=5.5,
                height=0.8,
                corner_radius=0.3,
                stroke_width=0,
                fill_color=color,
                fill_opacity=0.85,
            )

            title_bar.move_to(
                card.get_top() + DOWN * 0.85
            )

            # -----------------------------------------------
            # TITLE TEXT
            # -----------------------------------------------

            heading = Text(
                title,
                font="Arial",
                font_size=30,
                color=WHITE,
                weight=BOLD,
            )

            

            heading.move_to(title_bar)

            # -----------------------------------------------
            # GEOMETRY
            # -----------------------------------------------    
            diagram = make_diagram(
                kind,
                color,
            )    
            diagram.scale(1.5)    
            diagram.move_to(UP * 0.1)
           
            # -----------------------------------------------
            # FORMULA
            # -----------------------------------------------

            equation = MathTex(
                formula,
                font_size=40,
                color=WHITE,
            )

            equation.move_to(DOWN * 3.25)

            # -----------------------------------------------
            # CARD CONTENT
            # -----------------------------------------------

            panel = VGroup(
                card,
                title_bar,
                heading,
                diagram,
                equation,
            )

            # -----------------------------------------------
            # STARTING POSITION
            # -----------------------------------------------

            panel.move_to(RIGHT * 6.6 + DOWN * 1 )

            self.add(panel)

            animations = []

            # -----------------------------------------------
            # REMOVE OLDEST CARD
            # -----------------------------------------------

            if len(previous_cards) >= 5:

                oldest_card = previous_cards.pop(0)

                animations.append(
                    FadeOut(
                        oldest_card,
                        shift=LEFT * 1.5,
                    )
                )

            # -----------------------------------------------
            # MOVE PREVIOUS CARDS
            # -----------------------------------------------

            for old_card in previous_cards:

                animations.append(
                    old_card.animate
                    .shift(LEFT * 0.9)
                    .shift(IN * 0.7)
                    .scale(0.78)
                    .set_opacity(0.65)
                )

            # -----------------------------------------------
            # NEW CARD MOVEMENT
            # -----------------------------------------------

            animations.append(
                panel.animate
                .move_to(DOWN*0.5)
                .shift(IN * 0.8)
                .scale(0.88)
            )

            # -----------------------------------------------
            # BACKGROUND GLOW TRANSITION
            # -----------------------------------------------

            for i, circle in enumerate(background_glow):

                opacity = 0.025 * max(
                    0,
                    1 - i / 24,
                )

                animations.append(
                    circle.animate.set_fill(
                        color,
                        opacity=opacity,
                    )
                )


            # -----------------------------------------------
            # MAIN TITLE COLOR TRANSITION
            # -----------------------------------------------
            
            animations.append(
                title_panel.animate
                .set_fill(color, opacity=0.16)
                .set_stroke(color, width=2)
            )    

            # -----------------------------------------------
            # PLAY CARD ANIMATION
            # -----------------------------------------------

            self.play(
                *animations,
                run_time=0.5,
                rate_func=smooth,
            )

            # -----------------------------------------------
            # DRAW GEOMETRY
            # -----------------------------------------------

            self.play(
                Create(diagram),
                run_time=0.6,
                rate_func=linear,
            )

            # -----------------------------------------------
            # STORE CARD
            # -----------------------------------------------

            previous_cards.append(panel)

        # ====================================================
        # PLAY ALL 24 CARDS
        # ====================================================

        for i, (title, formula, kind) in enumerate(CARDS):

            color = CARD_COLORS[i]

            show_card(
                i + 1,
                title,
                formula,
                kind,
                color,
            )

            self.wait(0.3)

        # ====================================================
        # FINAL WAIT
        # ====================================================

        self.wait(1.5)