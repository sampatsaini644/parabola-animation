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
# 24 PARABOLA ART CARDS — SET 1
# ============================================================

CARDS = [

    # --------------------------------------------------------
    # OPENING — PREMIUM
    # --------------------------------------------------------

    ("GRAND PARABOLA ART", r"x^2=4ay", "grand_parabola_art"),

    ("PARABOLA MANDALA", r"x^2=4ay", "parabola_mandala"),

    ("PARABOLIC PETALS", r"r=a\theta^2", "parabolic_petals"),

    ("PARABOLIC CROWN", r"x^2=4ay", "parabolic_crown"),

    ("PARABOLA KALEIDOSCOPE", r"x^2=4ay", "parabola_kaleidoscope"),

    ("PARABOLA FLOWER", r"r=a(1+\cos\theta)", "parabola_flower"),


    # --------------------------------------------------------
    # MIDDLE — MATHEMATICAL DESIGNS
    # --------------------------------------------------------

    ("STANDARD PARABOLA", r"x^2=4ay", "standard_parabola"),

    ("WIDE PARABOLA", r"x^2=8ay", "wide_parabola"),

    ("NARROW PARABOLA", r"x^2=2ay", "narrow_parabola"),

    ("INVERTED PARABOLA", r"x^2=-4ay", "inverted_parabola"),

    ("SIDEWAYS PARABOLA", r"y^2=4ax", "sideways_parabola"),

    ("DOUBLE PARABOLA", r"y=\pm ax^2", "double_parabola"),

    ("CROSS PARABOLA", r"x^2=4ay,\ y^2=4ax", "cross_parabola"),

    ("ROTATED PARABOLA", r"y=a(x-h)^2+k", "rotated_parabola"),

    ("NESTED PARABOLAS", r"y=a_nx^2", "nested_parabolas"),

    ("PARABOLIC WAVE", r"y=a(x-h)^2", "parabolic_wave"),

    ("PARABOLIC RINGS", r"y=\pm ax^2", "parabolic_rings"),

    ("PARABOLA SPIRAL", r"r=a\theta^2", "parabola_spiral"),


    # --------------------------------------------------------
    # ENDING — PREMIUM
    # --------------------------------------------------------

    ("PARABOLIC STAR", r"y=ax^2", "parabolic_star"),

    ("PARABOLIC ORBITS", r"y^2=4ax", "parabolic_orbits"),

    ("PARABOLA LATTICE", r"y=a(x-h)^2+k", "parabola_lattice"),

    ("PARABOLA SYMMETRY", r"y=ax^2,\ y=-ax^2", "parabola_symmetry"),

    ("PARABOLIC RAINBOW", r"y=a(x-h)^2+k", "parabolic_rainbow"),

    ("INFINITE PARABOLAS", r"y=a_n(x-h_n)^2+k_n", "infinite_parabolas"),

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
# PARABOLA GEOMETRY HELPER
# 24 PREMIUM PARABOLA ART DESIGNS — SET 1
# ============================================================

def make_diagram(kind, color):

    group = VGroup()

    SCALE = 0.70
    CENTER = UP * 0.15

    # ========================================================
    # COORDINATE SYSTEM
    # ========================================================

    def P(x, y):
        return CENTER + np.array([
            x * SCALE,
            y * SCALE,
            0
        ])

    # ========================================================
    # PARABOLA — CIRCLE FITTED
    # ========================================================

    def parabola(
        a=1,
        direction="up",
        shift_x=0,
        shift_y=0,
        col=None,
        width=3,
        extent=1.8
    ):

        if col is None:
            col = color

        points = []
        LIMIT = 1.52

        for t in np.linspace(-extent, extent, 300):

            if direction == "up":
                x = t
                y = a*t*t

            elif direction == "down":
                x = t
                y = -a*t*t

            elif direction == "right":
                x = a*t*t
                y = t

            elif direction == "left":
                x = -a*t*t
                y = t

            else:
                x = t
                y = a*t*t

            x += shift_x
            y += shift_y

            if x*x + y*y <= LIMIT*LIMIT:
                points.append(P(x, y))

        if len(points) < 2:
            return VMobject()

        obj = VMobject()
        obj.set_points_smoothly(points)
        obj.set_stroke(col, width=width)

        return obj

    # ========================================================
    # ROTATED PARABOLA — CIRCLE FITTED
    # ========================================================

    def rotated_parabola(
        angle=PI/4,
        a=1,
        col=None,
        extent=1.5,
        width=3
    ):

        if col is None:
            col = color

        points = []
        LIMIT = 1.52

        for t in np.linspace(-extent, extent, 300):

            x = t
            y = a*t*t

            rx = x*np.cos(angle) - y*np.sin(angle)
            ry = x*np.sin(angle) + y*np.cos(angle)

            if rx*rx + ry*ry <= LIMIT*LIMIT:
                points.append(P(rx, ry))

        if len(points) < 2:
            return VMobject()

        obj = VMobject()
        obj.set_points_smoothly(points)
        obj.set_stroke(col, width=width)

        return obj

    # ========================================================
    # PARABOLA FAMILY
    # ========================================================

    def parabola_family(
        count=5,
        spacing=0.18,
        a=0.5,
        col=None
    ):

        if col is None:
            col = color

        result = VGroup()

        for i in range(count):

            shift = (i-(count-1)/2)*spacing

            result.add(
                parabola(
                    a=a,
                    shift_y=shift,
                    col=col if i%2 == 0 else BLUE,
                    extent=1.5,
                    width=2.5
                )
            )

        return result

    # ========================================================
    # PARABOLA FLOWER
    # ========================================================

    def parabola_flower(
        count=8,
        a=0.65,
        extent=1.15
    ):

        result = VGroup()

        for i in range(count):

            angle = TAU*i/count

            result.add(
                rotated_parabola(
                    angle=angle,
                    a=a,
                    col=color if i%2 == 0 else PINK,
                    extent=extent,
                    width=2.5
                )
            )

        return result

    # ========================================================
    # CIRCLE
    # ========================================================

    def C(x=0, y=0, r=1, col=None, width=3):

        if col is None:
            col = color

        return Circle(
            radius=r*SCALE,
            color=col,
            stroke_width=width
        ).move_to(P(x, y))

    # ========================================================
    # DOT
    # ========================================================

    def D(x, y, col=YELLOW, radius=0.045):

        return Dot(
            P(x, y),
            color=col,
            radius=radius
        )

    # ========================================================
    # LINE
    # ========================================================

    def L(x1, y1, x2, y2, col=WHITE, width=2):

        return Line(
            P(x1, y1),
            P(x2, y2),
            color=col,
            stroke_width=width
        )

    # ========================================================
    # POLYGON
    # ========================================================

    def polygon(n, radius=1, col=WHITE, rotation=0):

        points = [
            P(
                radius*np.cos(rotation+TAU*i/n),
                radius*np.sin(rotation+TAU*i/n)
            )
            for i in range(n)
        ]

        obj = Polygon(*points)
        obj.set_fill(opacity=0)
        obj.set_stroke(col, width=2)

        return obj

    # ========================================================
    # CIRCULAR DOTS
    # ========================================================

    def circular_dots(count, radius, col=YELLOW):

        result = VGroup()

        for i in range(count):

            angle = TAU*i/count

            result.add(
                D(
                    radius*np.cos(angle),
                    radius*np.sin(angle),
                    col
                )
            )

        return result

    # ========================================================
    # PARAMETRIC CURVE
    # ========================================================

    def curve(points, col=None, width=3):

        if col is None:
            col = color

        obj = VMobject()
        obj.set_points_smoothly(points)
        obj.set_stroke(col, width=width)

        return obj

    # ========================================================
    # 1. GRAND PARABOLA ART
    # ========================================================

    if kind == "grand_parabola_art":

        group.add(
            C(r=1.65, col=WHITE),
            C(r=1.38, col=YELLOW),
            polygon(16, 1.35, BLUE),
            polygon(12, 1.1, PINK),
            parabola_flower(12, 0.35, 0.85),
            parabola_flower(16, 0.2, 0.55),
            circular_dots(32, 1.48, YELLOW),
            C(r=0.38, col=PINK),
            C(r=0.2, col=WHITE),
            D(0, 0, YELLOW, 0.08)
        )

        for i in range(16):

            group.add(
                rotated_parabola(
                    angle=TAU*i/16,
                    a=0.32,
                    col=color if i%2 == 0 else BLUE,
                    extent=1.25,
                    width=2.5
                )
            )

    # ========================================================
    # 2. PARABOLA MANDALA
    # ========================================================

    elif kind == "parabola_mandala":

        group.add(
            C(r=1.65, col=WHITE),
            C(r=1.3, col=YELLOW),
            parabola_flower(12, 0.48, 1.0),
            parabola_flower(12, 0.28, 0.8),
            polygon(12, 1.12, BLUE),
            circular_dots(24, 1.48, PINK),
            C(r=0.3, col=WHITE)
        )

    # ========================================================
    # 3. PARABOLIC PETALS
    # ========================================================

    elif kind == "parabolic_petals":

        group.add(
            C(r=1.65, col=WHITE),
            parabola_flower(16, 0.45, 0.95),
            parabola_flower(16, 0.25, 0.7),
            polygon(16, 1.3, YELLOW),
            circular_dots(32, 1.48, PINK),
            C(r=0.25, col=BLUE)
        )

    # ========================================================
    # 4. PARABOLIC CROWN
    # ========================================================

    elif kind == "parabolic_crown":

        group.add(
            C(r=1.65, col=WHITE),
            polygon(12, 1.3, YELLOW),
            circular_dots(24, 1.48, PINK),
            C(r=0.22, col=WHITE)
        )

        for i in range(12):

            group.add(
                rotated_parabola(
                    angle=TAU*i/12,
                    a=0.45,
                    col=color if i%2 == 0 else BLUE,
                    extent=1.05
                )
            )

    # ========================================================
    # 5. PARABOLA KALEIDOSCOPE
    # ========================================================

    elif kind == "parabola_kaleidoscope":

        group.add(
            C(r=1.65, col=WHITE),
            polygon(12, 1.4, YELLOW),
            parabola_flower(12, 0.3, 0.75),
            circular_dots(24, 1.48, PINK),
            C(r=0.2, col=WHITE)
        )

        for i in range(12):

            group.add(
                rotated_parabola(
                    angle=TAU*i/12,
                    a=0.35,
                    col=color if i%2 == 0 else BLUE,
                    extent=1.15
                )
            )

    # ========================================================
    # 6. PARABOLA FLOWER
    # ========================================================

    elif kind == "parabola_flower":

        group.add(
            C(r=1.65, col=WHITE),
            parabola_flower(8, 0.55, 1.0),
            parabola_flower(8, 0.35, 0.8),
            C(r=0.22, col=YELLOW),
            circular_dots(16, 1.45, PINK)
        )

    # ========================================================
    # 7. STANDARD PARABOLA
    # ========================================================

    elif kind == "standard_parabola":

        group.add(
            C(r=1.65, col=WHITE),
            parabola(0.55, "up", extent=1.3),
            L(-1.35, 0, 1.35, 0, WHITE, 1.5),
            L(0, -0.2, 0, 1.45, YELLOW, 1.5),
            D(0, 0, PINK, 0.07),
            D(0, 0.45, YELLOW, 0.07)
        )

    # ========================================================
    # 8. WIDE PARABOLA
    # ========================================================

    elif kind == "wide_parabola":

        group.add(
            C(r=1.65, col=WHITE),
            parabola(0.28, "up", extent=1.4, col=BLUE),
            parabola(0.28, "down", extent=1.4, col=YELLOW),
            parabola(0.28, "left", extent=1.4, col=PINK),
            parabola(0.28, "right", extent=1.4, col=color),
            D(0, 0, WHITE, 0.07)
        )

    # ========================================================
    # 9. NARROW PARABOLA
    # ========================================================

    elif kind == "narrow_parabola":

        group.add(
            C(r=1.65, col=WHITE)
        )

        for i in range(7):

            group.add(
                parabola(
                    0.5+i*0.18,
                    "up",
                    col=color if i%2 == 0 else BLUE,
                    width=2.5,
                    extent=1.1
                )
            )

        group.add(
            D(0, 0, YELLOW, 0.08)
        )

    # ========================================================
    # 10. INVERTED PARABOLA
    # ========================================================

    elif kind == "inverted_parabola":

        group.add(
            C(r=1.65, col=WHITE),
            parabola(0.55, "down", extent=1.3, col=color),
            parabola(0.55, "down", extent=1.3, col=BLUE, shift_y=-0.2),
            L(-1.3, 0, 1.3, 0, YELLOW, 2),
            D(0, 0, PINK, 0.07)
        )

    # ========================================================
    # 11. SIDEWAYS PARABOLA
    # ========================================================

    elif kind == "sideways_parabola":

        group.add(
            C(r=1.65, col=WHITE),
            parabola(0.55, "right", extent=1.3, col=color),
            parabola(0.55, "left", extent=1.3, col=BLUE),
            parabola(0.35, "right", extent=1.3, col=YELLOW),
            parabola(0.35, "left", extent=1.3, col=PINK),
            D(0, 0, WHITE, 0.07)
        )

    # ========================================================
    # 12. DOUBLE PARABOLA
    # ========================================================

    elif kind == "double_parabola":

        group.add(
            C(r=1.65, col=WHITE),
            parabola(0.6, "up", extent=1.2, col=color),
            parabola(0.6, "down", extent=1.2, col=BLUE),
            parabola(0.6, "left", extent=1.2, col=YELLOW),
            parabola(0.6, "right", extent=1.2, col=PINK),
            polygon(4, 1.05, WHITE, PI/4),
            D(0, 0, YELLOW, 0.08)
        )

    # ========================================================
    # 13. CROSS PARABOLA
    # ========================================================

    elif kind == "cross_parabola":

        group.add(
            C(r=1.65, col=WHITE)
        )

        for i in range(4):

            group.add(
                rotated_parabola(
                    angle=i*PI/4,
                    a=0.45,
                    col=[color, BLUE, YELLOW, PINK][i],
                    extent=1.2
                )
            )

        group.add(
            D(0, 0, WHITE, 0.08)
        )

    # ========================================================
    # 14. ROTATED PARABOLA
    # ========================================================

    elif kind == "rotated_parabola":

        group.add(
            C(r=1.65, col=WHITE)
        )

        for i in range(8):

            group.add(
                rotated_parabola(
                    angle=i*PI/8,
                    a=0.45,
                    col=color if i%2 == 0 else BLUE,
                    extent=1.1
                )
            )

        group.add(
            C(r=0.18, col=YELLOW)
        )

    # ========================================================
    # 15. NESTED PARABOLAS
    # ========================================================

    elif kind == "nested_parabolas":

        group.add(
            C(r=1.65, col=WHITE)
        )

        for i in range(10):

            group.add(
                parabola(
                    0.25+i*0.12,
                    "up",
                    col=color if i%2 == 0 else PINK,
                    extent=1.1,
                    width=2
                )
            )

        group.add(
            L(-1.35, 0, 1.35, 0, YELLOW, 2)
        )

    # ========================================================
    # 16. PARABOLIC WAVE
    # ========================================================

    elif kind == "parabolic_wave":

        group.add(
            C(r=1.65, col=WHITE)
        )

        for i in range(7):

            group.add(
                parabola(
                    0.35+i*0.08,
                    "up" if i%2 == 0 else "down",
                    shift_x=(i-3)*0.10,
                    col=color if i%2 == 0 else BLUE,
                    extent=1.15,
                    width=2.5
                )
            )

        group.add(
            L(-1.35, 0, 1.35, 0, YELLOW, 2)
        )

    # ========================================================
    # 17. PARABOLIC RINGS
    # ========================================================

    elif kind == "parabolic_rings":

        group.add(
            C(r=1.65, col=WHITE)
        )

        for i in range(4):

            a = 0.35+i*0.13

            group.add(
                parabola(a, "up", col=color, extent=1.15),
                parabola(a, "down", col=BLUE, extent=1.15),
                parabola(a, "left", col=YELLOW, extent=1.15),
                parabola(a, "right", col=PINK, extent=1.15)
            )

        group.add(
            C(r=0.15, col=WHITE)
        )

    # ========================================================
    # 18. PARABOLA SPIRAL
    # ========================================================

    elif kind == "parabola_spiral":

        group.add(
            C(r=1.65, col=WHITE)
        )

        for i in range(4):

            group.add(
                rotated_parabola(
                    angle=i*PI/2,
                    a=0.4,
                    col=color if i%2 == 0 else PINK,
                    extent=1.2
                )
            )

        points = []

        for t in np.linspace(0, 5*PI, 180):

            r = 0.035+0.038*t

            points.append(
                P(r*np.cos(t), r*np.sin(t))
            )

        group.add(
            curve(points, YELLOW, 2.5),
            D(0, 0, WHITE, 0.08)
        )

    # ========================================================
    # 19. PARABOLIC STAR
    # ========================================================

    elif kind == "parabolic_star":

        group.add(
            C(r=1.65, col=WHITE),
            polygon(10, 1.3, YELLOW, PI/2)
        )

        for i in range(10):

            group.add(
                rotated_parabola(
                    angle=TAU*i/10,
                    a=0.55,
                    col=color if i%2 == 0 else BLUE,
                    extent=0.95
                )
            )

        group.add(
            C(r=0.2, col=PINK)
        )

    # ========================================================
    # 20. PARABOLIC ORBITS
    # ========================================================

    elif kind == "parabolic_orbits":

        group.add(
            C(r=1.65, col=WHITE)
        )

        for i in range(8):

            group.add(
                rotated_parabola(
                    angle=TAU*i/8,
                    a=0.3,
                    col=color if i%2 == 0 else BLUE,
                    extent=1.25
                )
            )

        for i in range(8):

            angle = TAU*i/8

            group.add(
                D(
                    1.25*np.cos(angle),
                    1.25*np.sin(angle),
                    YELLOW,
                    0.055
                )
            )

        group.add(
            C(r=0.2, col=PINK)
        )

    # ========================================================
    # 21. PARABOLA LATTICE
    # ========================================================

    elif kind == "parabola_lattice":

        group.add(
            C(r=1.65, col=WHITE)
        )

        for i in range(7):

            shift = (i-3)*0.25

            group.add(
                parabola(
                    0.5,
                    "up",
                    shift_x=shift,
                    col=color if i%2 == 0 else BLUE,
                    extent=1.05
                ),
                parabola(
                    0.5,
                    "down",
                    shift_x=shift,
                    col=YELLOW if i%2 == 0 else PINK,
                    extent=1.05
                )
            )

    # ========================================================
    # 22. PARABOLA SYMMETRY
    # ========================================================

    elif kind == "parabola_symmetry":

        group.add(
            C(r=1.65, col=WHITE),
            L(0, -1.45, 0, 1.45, YELLOW, 2),
            L(-1.45, 0, 1.45, 0, YELLOW, 2)
        )

        for i in range(5):

            a = 0.3+i*0.12

            group.add(
                parabola(a, "up", col=color, extent=1.15),
                parabola(a, "down", col=BLUE, extent=1.15),
                parabola(a, "left", col=PINK, extent=1.15),
                parabola(a, "right", col=YELLOW, extent=1.15)
            )

        group.add(
            D(0, 0, WHITE, 0.08)
        )

    # ========================================================
    # 23. PARABOLIC RAINBOW
    # ========================================================

    elif kind == "parabolic_rainbow":

        group.add(
            C(r=1.65, col=WHITE)
        )

        rainbow = [
            RED, ORANGE, YELLOW,
            GREEN, BLUE, PURPLE,
            PINK, TEAL, WHITE
        ]

        for i in range(9):

            group.add(
                parabola(
                    0.25+i*0.1,
                    "down",
                    shift_y=0.55-i*0.06,
                    col=rainbow[i],
                    extent=1.15,
                    width=2.5
                )
            )

    # ========================================================
    # 24. INFINITE PARABOLAS
    # ========================================================

    elif kind == "infinite_parabolas":

        group.add(
            C(r=1.65, col=WHITE),
            C(r=1.35, col=YELLOW),
            polygon(12, 1.15, PINK)
        )

        for i in range(11):

            group.add(
                parabola(
                    0.2+i*0.075,
                    "up" if i%2 == 0 else "down",
                    shift_x=(i-5)*0.07,
                    col=color if i%2 == 0 else BLUE,
                    extent=1.05,
                    width=2
                )
            )

        group.add(
            circular_dots(24, 1.48, YELLOW),
            C(r=0.25, col=WHITE)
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

class ParabolaArt1(ThreeDScene):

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

        title_panel.move_to(UP * 4.8)

        

        main_title = Text(
            "Parabola Math ART | INSANE",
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