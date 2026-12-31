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
# 24 PREMIUM CIRCLE ART TOPICS — SET 4
# ============================================================

CARDS = [

    ("AURORA MANDALA", r"\theta=\frac{2\pi}{18}", "aurora_mandala"),

    ("BUTTERFLY GEOMETRY", r"N=4", "butterfly_geometry"),

    ("PHOENIX CIRCLE", r"\theta=\frac{2\pi}{8}", "phoenix_circle"),

    ("DIAMOND PETAL SYMPHONY", r"\theta=\frac{2\pi}{12}", "diamond_petals"),

    ("SPIRAL INFINITY BLOOM", r"r=a+b\theta", "spiral_infinity_bloom"),

    ("MYSTIC FLOWER GRID", r"(x-h)^2+(y-k)^2=r^2", "mystic_flower_grid"),

    ("QUANTUM RINGS", r"x=R\cos\theta", "quantum_rings"),

    ("CRYSTAL SNOWFLAKE", r"\theta=\frac{2\pi}{6}", "crystal_snowflake"),

    ("GOLDEN RATIO BLOOM", r"\phi=\frac{1+\sqrt5}{2}", "golden_ratio_bloom"),

    ("CELESTIAL BUTTERFLY", r"N=6", "celestial_butterfly"),

    ("NEON WAVE RINGS", r"r=1+a\sin(n\theta)", "neon_wave_rings"),

    ("STARBURST INFINITY", r"N=48", "starburst_infinity"),

    ("ROYAL PEACOCK MANDALA", r"\theta=\frac{2\pi}{12}", "royal_peacock_mandala"),

    ("GEOMETRIC DREAMCATCHER", r"\theta=\frac{2\pi}{24}", "geometric_dreamcatcher"),

    ("PRISM FLOWER", r"\theta=\frac{2\pi}{12}", "prism_flower"),

    ("LUNAR ECLIPSE ART", r"x^2+y^2=R^2", "lunar_eclipse_art"),

    ("HYPNOTIC CIRCLE TUNNEL", r"r_n=R-na", "hypnotic_circle_tunnel"),

    ("LOTUS INFINITY WHEEL", r"N=16", "lotus_infinity_wheel"),

    ("FRACTAL SNOW CRYSTAL", r"N=6+6n", "fractal_snow_crystal"),

    ("GALACTIC FLOWER WHEEL", r"N=8+4n", "galactic_flower_wheel"),

    ("GOLDEN SUNFLOWER", r"\theta=n\pi(3-\sqrt5)", "golden_sunflower"),

    ("ABSTRACT ORBITAL WEAVE", r"x=R\cos\theta", "abstract_orbital_weave"),

    ("INFINITE CRYSTAL MANDALA", r"N=40", "infinite_crystal_mandala"),

    ("GRAND COSMIC SYMPHONY", r"\theta=\frac{2\pi}{24}", "grand_cosmic_symphony"),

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
# GEOMETRY HELPER — 24 PREMIUM CIRCLE ART DESIGNS (SET 4)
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
                radius * np.cos(rotation + TAU*i/n),
                radius * np.sin(rotation + TAU*i/n)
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

            angle = rotation + TAU*i/count

            x = distance*np.cos(angle)
            y = distance*np.sin(angle)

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

            angle = rotation + TAU*i/count

            x = distance*np.cos(angle)
            y = distance*np.sin(angle)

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

            angle = TAU*i/count

            x = radius*np.cos(angle)
            y = radius*np.sin(angle)

            result.add(
                D(x, y, col)
            )

        return result

    # --------------------------------------------------------
    # PARAMETRIC CURVE
    # --------------------------------------------------------

    def curve(points, col=None, width=3):

        if col is None:
            col = color

        obj = VMobject()
        obj.set_points_smoothly(points)
        obj.set_stroke(col, width=width)

        return obj

    # ========================================================
    # 1. AURORA MANDALA
    # ========================================================

    if kind == "aurora_mandala":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=1.35, col=BLUE),

            petals(18, 0.75, color, 0.85),
            petals(18, 0.48, PINK, 0.85, PI/36),

            polygon(18, 1.5, YELLOW),

            ring_of_circles(36, 1.55, 0.075, col=WHITE),

            C(r=0.5, col=YELLOW),
            C(r=0.2, col=PINK)
        )

        for i in range(6):

            angle = TAU*i/6

            group.add(
                L(
                    0, 0,
                    1.5*np.cos(angle),
                    1.5*np.sin(angle),
                    BLUE,
                    2
                )
            )

    # ========================================================
    # 2. BUTTERFLY GEOMETRY
    # ========================================================

    elif kind == "butterfly_geometry":

        group.add(
            C(r=1.7, col=WHITE),

            C(x=-0.65, r=0.65, col=color),
            C(x=0.65, r=0.65, col=BLUE),

            C(x=-0.65, y=0.65, r=0.48, col=PINK),
            C(x=0.65, y=0.65, r=0.48, col=YELLOW),

            C(x=-0.65, y=-0.65, r=0.48, col=YELLOW),
            C(x=0.65, y=-0.65, r=0.48, col=PINK),

            L(0, -1.2, 0, 1.2, WHITE, 3),

            C(r=0.18, col=WHITE),

            ring_of_circles(16, 1.5, 0.08, col=YELLOW)
        )

        for side in [-1, 1]:

            group.add(
                curve(
                    [
                        P(0, 0.1),
                        P(side*0.3, 0.8),
                        P(side*0.65, 1.35),
                        P(side*0.95, 1.5)
                    ],
                    BLUE,
                    3
                )
            )

    # ========================================================
    # 3. PHOENIX CIRCLE
    # ========================================================

    elif kind == "phoenix_circle":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=1.25, col=YELLOW),

            polygon(8, 1.4, BLUE, PI/8),

            petals(8, 0.7, color, 0.7),
            petals(8, 0.35, PINK, 0.7, PI/8),

            C(r=0.25, col=WHITE)
        )

        for side in [-1, 1]:

            for i in range(5):

                y = -0.7 + i*0.32

                group.add(
                    curve(
                        [
                            P(0, y),
                            P(side*0.45, y+0.15),
                            P(side*0.9, y+0.5),
                            P(side*1.35, y+0.8)
                        ],
                        color if i%2 == 0 else YELLOW,
                        3
                    )
                )

    # ========================================================
    # 4. DIAMOND PETAL SYMPHONY
    # ========================================================

    elif kind == "diamond_petals":

        group.add(
            C(r=1.7, col=WHITE),

            polygon(12, 1.55, YELLOW),
            polygon(12, 1.25, BLUE, PI/12),

            petals(12, 0.85, color, 0.85),
            petals(12, 0.5, PINK, 0.85, PI/24),

            polygon(24, 1.0, WHITE),

            ring_of_circles(24, 1.55, 0.08, col=YELLOW),

            C(r=0.3, col=PINK)
        )

    # ========================================================
    # 5. SPIRAL INFINITY BLOOM
    # ========================================================

    elif kind == "spiral_infinity_bloom":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=0.18, col=YELLOW)
        )

        for arm in range(4):

            points = []

            for t in np.linspace(0, 4*PI, 140):

                radius = 0.08 + 0.105*t

                angle = t + arm*PI/2

                points.append(
                    P(
                        radius*np.cos(angle),
                        radius*np.sin(angle)
                    )
                )

            group.add(
                curve(
                    points,
                    color if arm%2 == 0 else PINK,
                    3
                )
            )

        group.add(
            ring_of_circles(24, 1.5, 0.08, col=YELLOW)
        )

    # ========================================================
    # 6. MYSTIC FLOWER GRID
    # ========================================================

    elif kind == "mystic_flower_grid":

        for row in range(-2, 3):

            for col in range(-2, 3):

                x = col*0.52
                y = row*0.52

                if x*x + y*y <= 2.6:

                    group.add(
                        C(
                            x, y, 0.5,
                            color if (row+col)%2 == 0 else BLUE,
                            2
                        )
                    )

        group.add(
            C(r=1.7, col=WHITE),

            petals(12, 0.6, YELLOW, 0.65),

            C(r=0.25, col=PINK)
        )

    # ========================================================
    # 7. QUANTUM RINGS
    # ========================================================

    elif kind == "quantum_rings":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=0.3, col=YELLOW)
        )

        for i in range(9):

            orbit = Ellipse(
                width=(3.2-i*0.12)*SCALE,
                height=(1.0+i*0.07)*SCALE
            )

            orbit.rotate(i*PI/9)
            orbit.move_to(CENTER)

            orbit.set_stroke(
                color if i%2 == 0 else BLUE,
                width=2.5
            )

            group.add(orbit)

        group.add(
            circular_dots(24, 1.5, PINK)
        )

    # ========================================================
    # 8. CRYSTAL SNOWFLAKE
    # ========================================================

    elif kind == "crystal_snowflake":

        group.add(
            C(r=1.7, col=WHITE),
            polygon(6, 1.5, BLUE),
            polygon(6, 0.9, YELLOW, PI/6)
        )

        for i in range(6):

            angle = TAU*i/6

            x1 = 0.4*np.cos(angle)
            y1 = 0.4*np.sin(angle)

            x2 = 1.5*np.cos(angle)
            y2 = 1.5*np.sin(angle)

            group.add(
                L(x1, y1, x2, y2, color, 3)
            )

            for side in [-1, 1]:

                branch_angle = angle + side*PI/4

                bx = 0.9*np.cos(angle)
                by = 0.9*np.sin(angle)

                group.add(
                    L(
                        bx, by,
                        bx+0.4*np.cos(branch_angle),
                        by+0.4*np.sin(branch_angle),
                        PINK,
                        3
                    )
                )

        group.add(
            C(r=0.25, col=YELLOW)
        )

    # ========================================================
    # 9. GOLDEN RATIO BLOOM
    # ========================================================

    elif kind == "golden_ratio_bloom":

        phi = (1 + np.sqrt(5))/2

        group.add(
            C(r=1.7, col=WHITE)
        )

        for i in range(21):

            angle = i*PI*(3-np.sqrt(5))

            radius = 0.18*np.sqrt(i)

            x = radius*np.cos(angle)
            y = radius*np.sin(angle)

            group.add(
                C(
                    x, y,
                    0.12 + 0.025*i/3,
                    color if i%2 == 0 else YELLOW,
                    2
                )
            )

        group.add(
            polygon(10, 1.5, BLUE),
            C(r=0.3, col=PINK)
        )

    # ========================================================
    # 10. CELESTIAL BUTTERFLY
    # ========================================================

    elif kind == "celestial_butterfly":

        group.add(
            C(r=1.7, col=WHITE),
            L(0, -1.3, 0, 1.3, YELLOW, 3)
        )

        for side in [-1, 1]:

            for i in range(3):

                y = 0.65 - i*0.65

                group.add(
                    C(
                        side*0.65,
                        y,
                        0.65-i*0.1,
                        color if i%2 == 0 else BLUE,
                        3
                    )
                )

                group.add(
                    C(
                        side*0.65,
                        y,
                        0.25,
                        PINK
                    )
                )

            group.add(
                curve(
                    [
                        P(0, 0.1),
                        P(side*0.25, 0.75),
                        P(side*0.55, 1.2)
                    ],
                    YELLOW,
                    3
                )
            )

        group.add(
            ring_of_circles(20, 1.5, 0.07, col=WHITE)
        )

    # ========================================================
    # 11. NEON WAVE RINGS
    # ========================================================

    elif kind == "neon_wave_rings":

        group.add(
            C(r=1.7, col=WHITE)
        )

        for i in range(7):

            points = []

            for t in np.linspace(0, TAU, 180):

                radius = (
                    0.35 + i*0.18
                    + 0.09*np.sin(8*t+i*0.5)
                )

                points.append(
                    P(
                        radius*np.cos(t),
                        radius*np.sin(t)
                    )
                )

            group.add(
                curve(
                    points,
                    color if i%2 == 0 else BLUE,
                    2.5
                )
            )

        group.add(
            C(r=0.15, col=YELLOW)
        )

    # ========================================================
    # 12. STARBURST INFINITY
    # ========================================================

    elif kind == "starburst_infinity":

        group.add(
            C(r=1.7, col=WHITE),

            polygon(16, 1.5, BLUE),
            polygon(16, 1.2, YELLOW, PI/16),

            petals(16, 0.55, color, 0.65),

            ring_of_circles(32, 1.55, 0.07, col=PINK)
        )

        for i in range(48):

            angle = TAU*i/48

            group.add(
                L(
                    0, 0,
                    1.5*np.cos(angle),
                    1.5*np.sin(angle),
                    WHITE if i%2 == 0 else BLUE,
                    1.5
                )
            )

        group.add(
            C(r=0.25, col=YELLOW)
        )

    # ========================================================
    # 13. ROYAL PEACOCK MANDALA
    # ========================================================

    elif kind == "royal_peacock_mandala":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=1.25, col=YELLOW),

            polygon(12, 1.5, BLUE)
        )

        for i in range(12):

            angle = TAU*i/12

            x = 1.0*np.cos(angle)
            y = 1.0*np.sin(angle)

            group.add(
                C(x, y, 0.45, color, 3),
                C(x, y, 0.23, YELLOW, 3),
                D(x, y, WHITE, 0.07)
            )

            group.add(
                curve(
                    [
                        P(0, 0),
                        P(0.5*np.cos(angle+0.2),
                          0.5*np.sin(angle+0.2)),
                        P(1.5*np.cos(angle),
                          1.5*np.sin(angle))
                    ],
                    PINK,
                    2
                )
            )

        group.add(
            C(r=0.3, col=WHITE)
        )

    # ========================================================
    # 14. GEOMETRIC DREAMCATCHER
    # ========================================================

    elif kind == "geometric_dreamcatcher":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=1.3, col=YELLOW),
            C(r=0.85, col=BLUE)
        )

        for i in range(24):

            angle = TAU*i/24

            x = 1.3*np.cos(angle)
            y = 1.3*np.sin(angle)

            group.add(
                D(x, y, PINK, 0.055)
            )

            next_angle = angle + TAU/24

            x2 = 1.3*np.cos(next_angle)
            y2 = 1.3*np.sin(next_angle)

            group.add(
                L(
                    x, y,
                    0.85*np.cos(next_angle),
                    0.85*np.sin(next_angle),
                    color,
                    1.5
                )
            )

        group.add(
            polygon(12, 0.85, WHITE),
            polygon(6, 0.55, PINK),
            C(r=0.2, col=YELLOW)
        )

        for x in [-0.8, 0, 0.8]:

            group.add(
                L(x, -1.3, x, -1.65, YELLOW, 2),
                D(x, -1.65, PINK, 0.07)
            )

    # ========================================================
    # 15. PRISM FLOWER
    # ========================================================

    elif kind == "prism_flower":

        group.add(
            C(r=1.7, col=WHITE),

            polygon(6, 1.5, BLUE),
            polygon(6, 1.2, YELLOW, PI/6),

            polygon(12, 0.95, PINK)
        )

        for i in range(12):

            angle = TAU*i/12

            x1 = 0.3*np.cos(angle)
            y1 = 0.3*np.sin(angle)

            x2 = 1.5*np.cos(angle)
            y2 = 1.5*np.sin(angle)

            group.add(
                L(x1, y1, x2, y2, color, 2)
            )

        group.add(
            petals(12, 0.5, WHITE, 0.65),
            ring_of_circles(24, 1.55, 0.08, col=YELLOW),
            C(r=0.25, col=PINK)
        )

    # ========================================================
    # 16. LUNAR ECLIPSE ART
    # ========================================================

    elif kind == "lunar_eclipse_art":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=1.35, col=YELLOW),
            C(r=0.95, col=BLUE),
            C(r=0.55, col=PINK),
            C(r=0.2, col=WHITE)
        )

        for i in range(4):

            orbit = Ellipse(
                width=(3.0-i*0.35)*SCALE,
                height=(0.7+i*0.2)*SCALE
            )

            orbit.rotate(i*PI/5)
            orbit.move_to(CENTER)
            orbit.set_stroke(color, width=2)

            group.add(orbit)

        group.add(
            circular_dots(24, 1.55, YELLOW)
        )

    # ========================================================
    # 17. HYPNOTIC CIRCLE TUNNEL
    # ========================================================

    elif kind == "hypnotic_circle_tunnel":

        for i in range(18):

            radius = 1.65-i*0.085

            group.add(
                C(
                    r=radius,
                    col=color if i%2 == 0 else BLUE,
                    width=2.5
                )
            )

        for i in range(24):

            angle = TAU*i/24

            group.add(
                L(
                    0, 0,
                    1.65*np.cos(angle),
                    1.65*np.sin(angle),
                    YELLOW,
                    1
                )
            )

        group.add(
            C(r=0.18, col=PINK),
            D(0, 0, WHITE, 0.08)
        )

    # ========================================================
    # 18. LOTUS INFINITY WHEEL
    # ========================================================

    elif kind == "lotus_infinity_wheel":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=1.25, col=YELLOW),

            polygon(16, 1.5, BLUE),

            petals(16, 0.8, color, 0.8),
            petals(16, 0.4, PINK, 0.8, PI/32),

            ring_of_circles(32, 1.55, 0.075, col=WHITE),

            C(r=0.35, col=YELLOW),
            C(r=0.15, col=PINK)
        )

        for i in range(8):

            angle = TAU*i/8

            group.add(
                L(
                    0, 0,
                    1.25*np.cos(angle),
                    1.25*np.sin(angle),
                    color,
                    2
                )
            )

    # ========================================================
    # 19. FRACTAL SNOW CRYSTAL
    # ========================================================

    elif kind == "fractal_snow_crystal":

        group.add(
            C(r=1.7, col=WHITE),
            polygon(6, 1.45, BLUE)
        )

        for i in range(6):

            angle = TAU*i/6

            x1 = 0.2*np.cos(angle)
            y1 = 0.2*np.sin(angle)

            x2 = 1.45*np.cos(angle)
            y2 = 1.45*np.sin(angle)

            group.add(
                L(x1, y1, x2, y2, YELLOW, 3)
            )

            for distance in [0.65, 1.0]:

                bx = distance*np.cos(angle)
                by = distance*np.sin(angle)

                for side in [-1, 1]:

                    branch_angle = angle + side*PI/3

                    group.add(
                        L(
                            bx, by,
                            bx+0.35*np.cos(branch_angle),
                            by+0.35*np.sin(branch_angle),
                            color,
                            2
                        )
                    )

        group.add(
            ring_of_circles(12, 1.5, 0.09, col=PINK),
            C(r=0.25, col=WHITE)
        )

    # ========================================================
    # 20. GALACTIC FLOWER WHEEL
    # ========================================================

    elif kind == "galactic_flower_wheel":

        group.add(
            C(r=1.7, col=WHITE),
            C(r=0.2, col=YELLOW)
        )

        for layer in range(5):

            count = 8 + layer*4

            distance = 0.35 + layer*0.25

            radius = 0.25 + layer*0.08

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
            polygon(16, 1.5, PINK),
            ring_of_circles(32, 1.55, 0.07, col=YELLOW)
        )

    # ========================================================
    # 21. GOLDEN SUNFLOWER
    # ========================================================

    elif kind == "golden_sunflower":

        group.add(
            C(r=1.7, col=WHITE)
        )

        for i in range(24):

            angle = TAU*i/24

            x = 0.95*np.cos(angle)
            y = 0.95*np.sin(angle)

            group.add(
                C(x, y, 0.48, YELLOW, 3),
                C(x, y, 0.22, color, 2)
            )

        group.add(
            C(r=0.65, col=YELLOW),
            C(r=0.48, col=BLUE)
        )

        for i in range(40):

            angle = i*PI*(3-np.sqrt(5))

            radius = 0.42*np.sqrt(i/40)

            group.add(
                D(
                    radius*np.cos(angle),
                    radius*np.sin(angle),
                    WHITE,
                    0.025
                )
            )

        group.add(
            ring_of_circles(24, 1.55, 0.08, col=PINK)
        )

    # ========================================================
    # 22. ABSTRACT ORBITAL WEAVE
    # ========================================================

    elif kind == "abstract_orbital_weave":

        group.add(
            C(r=1.7, col=WHITE)
        )

        for i in range(12):

            angle = TAU*i/12

            orbit = Ellipse(
                width=2.8*SCALE,
                height=0.75*SCALE
            )

            orbit.rotate(angle)
            orbit.move_to(CENTER)

            orbit.set_stroke(
                color if i%2 == 0 else BLUE,
                width=2.5
            )

            group.add(orbit)

        group.add(
            ring_of_circles(24, 1.5, 0.09, col=YELLOW),

            polygon(12, 0.8, PINK),
            C(r=0.25, col=WHITE)
        )

    # ========================================================
    # 23. INFINITE CRYSTAL MANDALA
    # ========================================================

    elif kind == "infinite_crystal_mandala":

        group.add(
            C(r=1.75, col=WHITE),
            C(r=1.45, col=YELLOW),

            polygon(20, 1.55, BLUE),
            polygon(16, 1.3, PINK, PI/16),
            polygon(12, 1.05, color),

            polygon(8, 0.8, WHITE, PI/8),
            polygon(6, 0.55, YELLOW),

            petals(24, 0.5, color, 0.6),

            ring_of_circles(40, 1.6, 0.065, col=WHITE),

            C(r=0.3, col=PINK),
            C(r=0.12, col=YELLOW)
        )

    # ========================================================
    # 24. GRAND COSMIC SYMPHONY
    # ========================================================

    elif kind == "grand_cosmic_symphony":

        group.add(
            C(r=1.75, col=WHITE),
            C(r=1.5, col=YELLOW),
            C(r=1.2, col=BLUE),
            C(r=0.9, col=PINK)
        )

        for n, radius, col in [
            (6, 1.55, BLUE),
            (8, 1.4, YELLOW),
            (12, 1.25, PINK),
            (16, 1.05, color),
            (20, 0.85, WHITE)
        ]:

            group.add(
                polygon(n, radius, col, PI/n)
            )

        group.add(
            petals(24, 0.6, color, 0.75),
            petals(16, 0.35, YELLOW, 0.55, PI/32),

            ring_of_circles(40, 1.62, 0.065, col=PINK),

            circular_dots(32, 1.4, WHITE),

            C(r=0.4, col=BLUE),
            C(r=0.2, col=YELLOW),
            C(r=0.08, col=WHITE)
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

class CirclesArt4(ThreeDScene):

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