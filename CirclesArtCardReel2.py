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
# 24 BEAUTIFUL CIRCLE ART TOPICS — SET 1
# ============================================================

CARDS = [

    ("COSMIC FLOWER", r"r=R", "cosmic_flower"),

    ("INFINITY MANDALA", r"\theta=2\pi n", "infinity_mandala"),

    ("CELESTIAL ORBITS", r"x=R\cos\theta", "celestial_orbits"),

    ("CRYSTAL BLOOM", r"\theta=\frac{2\pi}{8}", "crystal_bloom"),

    ("DOUBLE FLOWER OF LIFE", r"d=r", "double_flower"),

    ("RAINBOW ROSETTE", r"r_n=na", "rainbow_rosette"),

    ("COSMIC EYE", r"x^2+y^2=r^2", "cosmic_eye"),

    ("SPIRAL GALAXY", r"r=a+b\theta", "spiral_galaxy"),

    ("LOTUS MANDALA", r"\theta=\frac{2\pi}{12}", "lotus_mandala"),

    ("CIRCLE KALEIDOSCOPE", r"\theta=\frac{2\pi}{n}", "kaleidoscope"),

    ("ORBITAL FLOWER", r"x=R\cos\theta", "orbital_flower"),

    ("SACRED FLOWER", r"d=2r", "sacred_flower"),

    ("DIAMOND CIRCLE ART", r"x^2+y^2=r^2", "diamond_circle"),

    ("FRACTAL BLOSSOM", r"N=6^n", "fractal_blossom"),

    ("SOLAR MANDALA", r"r=R", "solar_mandala"),

    ("COSMIC WEB", r"d=2r", "cosmic_web"),

    ("ETERNAL BLOOM", r"\theta=\frac{2\pi}{n}", "eternal_bloom"),

    ("CELESTIAL WHEEL", r"x^2+y^2=R^2", "celestial_wheel"),

    ("POLYGONAL FLOWER", r"\theta=\frac{2\pi}{n}", "polygonal_flower"),

    ("INFINITE PETALS", r"r=R", "infinite_petals"),

    ("GALAXY MANDALA", r"r=a+b\theta", "galaxy_mandala"),

    ("SYMMETRY UNIVERSE", r"\theta=\frac{2\pi}{n}", "symmetry_universe"),

    ("MEGA ROSETTE", r"N=24", "mega_rosette"),

    ("ULTIMATE CIRCLE ART", r"x^2+y^2=R^2", "ultimate_circle_art"),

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
# GEOMETRY HELPER — 24 BEAUTIFUL CIRCLE ART DESIGNS (SET 2)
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

    def ring_of_circles(count, distance, radius,
                        rotation=PI/2, col=None):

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

    def petals(count, radius=0.7, col=None,
               distance=0.8, rotation=0):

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
    # 1. COSMIC FLOWER
    # ========================================================

    if kind == "cosmic_flower":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=1.25, col=YELLOW),

            petals(12, 0.8, color, 0.85),
            petals(12, 0.42, BLUE, 0.85, PI/12),

            ring_of_circles(12, 1.55, 0.16, col=YELLOW),

            C(r=0.35, col=PINK),
            C(r=0.15, col=WHITE),

            circular_dots(24, 1.7)
        )

    # ========================================================
    # 2. INFINITY MANDALA
    # ========================================================

    elif kind == "infinity_mandala":

        group.add(
            C(r=1.7, col=WHITE),

            petals(16, 0.85, color, 0.85),
            petals(16, 0.4, YELLOW, 0.85, PI/16),

            polygon(16, 1.55, BLUE),

            ring_of_circles(16, 1.55, 0.12, col=PINK),

            C(r=0.55, col=YELLOW),
            C(r=0.25, col=WHITE)
        )

    # ========================================================
    # 3. CELESTIAL ORBITS
    # ========================================================

    elif kind == "celestial_orbits":

        group.add(
            C(r=1.8, col=BLUE),
            C(r=0.3, col=YELLOW)
        )

        for i in range(6):

            angle = TAU * i / 6

            orbit = Ellipse(
                width=3.5 * SCALE,
                height=1.15 * SCALE
            )

            orbit.rotate(angle)
            orbit.move_to(CENTER)

            orbit.set_stroke(color, width=4)

            group.add(orbit)

            x = 1.65 * np.cos(angle)
            y = 1.65 * np.sin(angle)

            group.add(
                D(x, y, YELLOW, 0.07)
            )

        group.add(
            ring_of_circles(12, 1.5, 0.09, col=WHITE)
        )

    # ========================================================
    # 4. CRYSTAL BLOOM
    # ========================================================

    elif kind == "crystal_bloom":

        group.add(
            C(r=1.7, col=WHITE),

            polygon(8, 1.6, YELLOW, PI/8),
            polygon(8, 1.15, BLUE),

            petals(8, 0.75, color, 0.75),
            petals(8, 0.35, PINK, 0.35, PI/8),

            ring_of_circles(8, 1.55, 0.12, col=WHITE),

            C(r=0.2, col=YELLOW)
        )

    # ========================================================
    # 5. DOUBLE FLOWER OF LIFE
    # ========================================================

    elif kind == "double_flower":

        for row in range(-2, 3):

            for col in range(-2, 3):

                x = col * 0.55
                y = row * 0.55

                if x*x + y*y < 3.1:

                    group.add(
                        C(x, y, 0.55, color, 3)
                    )

        group.add(
            C(r=1.65, col=YELLOW),
            C(r=0.55, col=WHITE),
            C(r=0.2, col=PINK)
        )

    # ========================================================
    # 6. RAINBOW ROSETTE
    # ========================================================

    elif kind == "rainbow_rosette":

        palette = [
            color, BLUE, PINK, YELLOW,
            GREEN, PURPLE, ORANGE
        ]

        for i in range(8):

            group.add(
                C(
                    r=0.25 + i * 0.19,
                    col=palette[i % len(palette)],
                    width=3
                )
            )

        group.add(
            petals(16, 0.65, color, 1.0),
            petals(16, 0.3, WHITE, 1.0, PI/16),

            ring_of_circles(16, 1.55, 0.1, col=YELLOW),

            C(r=0.15, col=PINK)
        )

    # ========================================================
    # 7. COSMIC EYE
    # ========================================================

    elif kind == "cosmic_eye":

        group.add(
            C(r=1.6, col=WHITE),

            C(r=1.25, col=color),

            Ellipse(
                width=2.8 * SCALE,
                height=1.1 * SCALE
            ).move_to(CENTER).set_stroke(YELLOW, 3),

            C(r=0.65, col=BLUE),
            C(r=0.3, col=PINK),
            C(r=0.12, col=WHITE),

            ring_of_circles(16, 1.55, 0.09, col=YELLOW),

            circular_dots(12, 1.25, WHITE)
        )

    # ========================================================
    # 8. SPIRAL GALAXY
    # ========================================================

    elif kind == "spiral_galaxy":

        group.add(
            C(r=0.25, col=WHITE),
            C(r=0.45, col=YELLOW)
        )

        for arm in range(5):

            points = []

            for t in np.linspace(0, 4*PI, 100):

                radius = 0.12 + 0.105*t

                angle = t + arm * TAU/5

                points.append(
                    P(
                        radius * np.cos(angle),
                        radius * np.sin(angle)
                    )
                )

            curve = VMobject()
            curve.set_points_smoothly(points)
            curve.set_stroke(color, width=3)

            group.add(curve)

            for t in np.linspace(0.5, 4*PI, 12):

                radius = 0.12 + 0.105*t
                angle = t + arm * TAU/5

                group.add(
                    D(
                        radius*np.cos(angle),
                        radius*np.sin(angle),
                        YELLOW,
                        0.035
                    )
                )

        group.add(
            C(r=1.7, col=BLUE)
        )

    # ========================================================
    # 9. LOTUS MANDALA
    # ========================================================

    elif kind == "lotus_mandala":

        group.add(
            C(r=1.7, col=WHITE),

            petals(12, 0.8, color, 0.8),
            petals(12, 0.55, PINK, 0.95, PI/24),

            polygon(12, 1.5, BLUE),

            ring_of_circles(12, 1.5, 0.13, col=YELLOW),

            C(r=0.45, col=WHITE),
            C(r=0.2, col=PINK)
        )

    # ========================================================
    # 10. CIRCLE KALEIDOSCOPE
    # ========================================================

    elif kind == "kaleidoscope":

        group.add(
            C(r=1.7, col=WHITE),

            polygon(12, 1.5, BLUE),
            polygon(12, 1.1, YELLOW, PI/12),

            petals(12, 0.8, color, 0.8),
            petals(12, 0.4, PINK, 0.8, PI/24),

            ring_of_circles(24, 1.5, 0.08, col=WHITE),

            C(r=0.25, col=YELLOW)
        )

    # ========================================================
    # 11. ORBITAL FLOWER
    # ========================================================

    elif kind == "orbital_flower":

        group.add(
            C(r=1.6, col=WHITE),
            C(r=0.35, col=YELLOW)
        )

        for i in range(10):

            angle = TAU*i/10

            orbit = Ellipse(
                width=2.8*SCALE,
                height=0.85*SCALE
            )

            orbit.rotate(angle)
            orbit.move_to(CENTER)
            orbit.set_stroke(color, width=3)

            group.add(orbit)

        group.add(
            ring_of_circles(10, 1.4, 0.12, col=PINK),
            circular_dots(20, 1.6, YELLOW)
        )

    # ========================================================
    # 12. SACRED FLOWER
    # ========================================================

    elif kind == "sacred_flower":

        group.add(
            C(r=1.7, col=WHITE),

            petals(6, 0.65, color, 0.65),
            petals(6, 0.65, YELLOW, 0.65, PI/6),

            polygon(6, 1.5, BLUE),
            polygon(6, 1.5, PINK, PI/6),

            ring_of_circles(12, 1.5, 0.1, col=YELLOW),

            C(r=0.3, col=WHITE)
        )

    # ========================================================
    # 13. DIAMOND CIRCLE ART
    # ========================================================

    elif kind == "diamond_circle":

        group.add(
            C(r=1.7, col=WHITE),

            polygon(4, 1.5, color),
            polygon(4, 1.5, YELLOW, PI/4),

            polygon(8, 1.15, BLUE),

            petals(8, 0.6, PINK, 0.65),

            ring_of_circles(8, 1.55, 0.12, col=WHITE),

            C(r=0.25, col=YELLOW)
        )

    # ========================================================
    # 14. FRACTAL BLOSSOM
    # ========================================================

    elif kind == "fractal_blossom":

        group.add(
            C(r=0.8, col=WHITE)
        )

        for i in range(8):

            angle = TAU*i/8

            x = 0.8*np.cos(angle)
            y = 0.8*np.sin(angle)

            group.add(
                C(x, y, 0.8, color, 3)
            )

            for j in range(6):

                a = TAU*j/6

                group.add(
                    C(
                        x + 0.35*np.cos(a),
                        y + 0.35*np.sin(a),
                        0.35,
                        YELLOW,
                        2
                    )
                )

        group.add(
            C(r=1.7, col=PINK)
        )

    # ========================================================
    # 15. SOLAR MANDALA
    # ========================================================

    elif kind == "solar_mandala":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=1.3, col=YELLOW),
            C(r=0.85, col=color),
            C(r=0.4, col=PINK)
        )

        for i in range(32):

            angle = TAU*i/32

            group.add(
                L(
                    0, 0,
                    1.6*np.cos(angle),
                    1.6*np.sin(angle),
                    BLUE,
                    2
                )
            )

        group.add(
            petals(16, 0.4, WHITE, 0.9),
            ring_of_circles(24, 1.45, 0.1, col=YELLOW)
        )

    # ========================================================
    # 16. COSMIC WEB
    # ========================================================

    elif kind == "cosmic_web":

        points = []

        for i in range(16):

            angle = TAU*i/16

            x = 1.5*np.cos(angle)
            y = 1.5*np.sin(angle)

            points.append((x, y))

            group.add(
                C(x, y, 0.13, YELLOW, 2)
            )

        for i in range(16):

            for j in range(i+1, 16):

                if (j-i) in [1, 2, 5, 7, 8, 9, 15]:

                    x1, y1 = points[i]
                    x2, y2 = points[j]

                    group.add(
                        L(x1, y1, x2, y2, color, 1.5)
                    )

        group.add(
            C(r=1.5, col=WHITE),
            C(r=0.35, col=PINK)
        )

    # ========================================================
    # 17. ETERNAL BLOOM
    # ========================================================

    elif kind == "eternal_bloom":

        group.add(
            C(r=1.7, col=WHITE)
        )

        for layer in range(4):

            radius = 0.4 + layer*0.35
            size = 0.4 + layer*0.16
            count = 6 + layer*4

            group.add(
                petals(
                    count,
                    size,
                    color if layer%2 == 0 else YELLOW,
                    radius,
                    layer*PI/12
                )
            )

        group.add(
            C(r=0.3, col=PINK),
            C(r=0.12, col=WHITE)
        )

    # ========================================================
    # 18. CELESTIAL WHEEL
    # ========================================================

    elif kind == "celestial_wheel":

        for r in [0.35, 0.65, 1.0, 1.35, 1.65]:

            group.add(
                C(r=r, col=color if r < 1 else YELLOW)
            )

        for i in range(24):

            angle = TAU*i/24

            group.add(
                L(
                    0, 0,
                    1.65*np.cos(angle),
                    1.65*np.sin(angle),
                    BLUE,
                    2
                )
            )

        group.add(
            polygon(12, 1.2, WHITE),
            ring_of_circles(24, 1.45, 0.09, col=PINK),
            C(r=0.2, col=WHITE)
        )

    # ========================================================
    # 19. POLYGONAL FLOWER
    # ========================================================

    elif kind == "polygonal_flower":

        group.add(
            C(r=1.7, col=WHITE)
        )

        for n in [5, 6, 7, 8, 10, 12]:

            group.add(
                polygon(n, 1.25, color, PI/n)
            )

        group.add(
            petals(10, 0.55, YELLOW, 0.75, PI/10),
            C(r=0.25, col=PINK)
        )

    # ========================================================
    # 20. INFINITE PETALS
    # ========================================================

    elif kind == "infinite_petals":

        group.add(
            C(r=1.7, col=WHITE),

            petals(16, 0.8, color, 0.8),
            petals(16, 0.45, YELLOW, 0.8, PI/32),

            petals(8, 0.35, PINK, 0.35, PI/16),

            ring_of_circles(32, 1.55, 0.07, col=BLUE),

            C(r=0.2, col=WHITE)
        )

    # ========================================================
    # 21. GALAXY MANDALA
    # ========================================================

    elif kind == "galaxy_mandala":

        group.add(
            C(r=1.7, col=WHITE),

            petals(20, 0.65, color, 1.0),
            petals(20, 0.35, YELLOW, 1.0, PI/40),

            polygon(20, 1.55, BLUE),

            ring_of_circles(20, 1.55, 0.11, col=PINK),

            C(r=0.42, col=WHITE),
            C(r=0.2, col=YELLOW)
        )

    # ========================================================
    # 22. SYMMETRY UNIVERSE
    # ========================================================

    elif kind == "symmetry_universe":

        group.add(
            C(r=1.7, col=WHITE)
        )

        for n in [4, 6, 8, 10, 12, 16]:

            group.add(
                polygon(n, 1.45, color, PI/n)
            )

        group.add(
            petals(12, 0.7, BLUE, 0.85, PI/24),

            ring_of_circles(16, 1.5, 0.09, col=YELLOW),

            C(r=0.25, col=PINK)
        )

    # ========================================================
    # 23. MEGA ROSETTE
    # ========================================================

    elif kind == "mega_rosette":

        group.add(
            C(r=1.7, col=WHITE)
        )

        for n in [6, 10, 14, 18]:

            group.add(
                petals(
                    n,
                    0.85,
                    color if n%2 == 0 else BLUE,
                    0.85,
                    PI/n
                )
            )

        group.add(
            ring_of_circles(24, 1.5, 0.1, col=YELLOW),

            C(r=0.35, col=PINK),
            C(r=0.15, col=WHITE)
        )

    # ========================================================
    # 24. ULTIMATE CIRCLE ART
    # ========================================================

    elif kind == "ultimate_circle_art":

        group.add(
            C(r=1.75, col=WHITE),

            C(r=1.5, col=YELLOW),
            C(r=1.2, col=BLUE),
            C(r=0.85, col=color),
            C(r=0.5, col=PINK),

            petals(24, 0.7, color, 1.0),
            petals(12, 0.45, YELLOW, 0.65, PI/24),

            polygon(12, 1.55, BLUE),
            polygon(8, 1.25, WHITE, PI/8),
            polygon(6, 0.85, PINK),

            ring_of_circles(24, 1.65, 0.085, col=YELLOW),

            C(r=0.35, col=WHITE),
            C(r=0.15, col=color)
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

class CirclesArt2(ThreeDScene):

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