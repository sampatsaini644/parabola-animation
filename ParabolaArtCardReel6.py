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
# 24 INSANE PARABOLA ART DESIGNS — SET 2
# ============================================================

CARDS = [

    # --------------------------------------------------------
    # OPENING — INSANE PREMIUM ART
    # --------------------------------------------------------

    ("ROYAL PARABOLA EMPRESS", r"x^2=4ay", "royal_empress"),

    ("COSMIC PARABOLA NEBULA", r"y=ax^2", "cosmic_nebula"),

    ("CRYSTAL PARABOLA BLOOM", r"y^2=4ax", "crystal_bloom"),

    ("INFINITY PARABOLA CROWN", r"r=a\theta^2", "infinity_crown"),

    ("PHOENIX PARABOLA ART", r"x^2=4ay", "phoenix_art"),

    ("DIAMOND PARABOLA MANDALA", r"y=ax^2", "diamond_mandala"),


    # --------------------------------------------------------
    # MIDDLE — ADVANCED GEOMETRY
    # --------------------------------------------------------

    ("PARABOLA BUTTERFLY", r"y=\pm ax^2", "parabola_butterfly"),

    ("PARABOLA HELIX", r"r=a\theta^2", "parabola_helix"),

    ("DOUBLE CRYSTAL CURVE", r"x^2=4ay", "double_crystal"),

    ("PARABOLA SUNBURST", r"y=ax^2", "sunburst"),

    ("PARABOLA LOTUS", r"x^2=4ay", "parabola_lotus"),

    ("QUANTUM PARABOLA", r"y^2=4ax", "quantum_parabola"),

    ("PARABOLA RADIANCE", r"y=ax^2", "parabola_radiance"),

    ("GEOMETRIC PARABOLA WEB", r"x^2=4ay", "parabola_web"),

    ("PARABOLA ORBITAL FLOWER", r"r=a\theta^2", "orbital_flower"),

    ("PARABOLA STAR GATE", r"y=ax^2", "star_gate"),

    ("PARABOLA WAVE MATRIX", r"y=a(x-h)^2", "wave_matrix"),

    ("PARABOLA CRYSTAL WHEEL", r"x^2=4ay", "crystal_wheel"),


    # --------------------------------------------------------
    # ENDING — ULTRA PREMIUM ART
    # --------------------------------------------------------

    ("CELESTIAL PARABOLA", r"x^2=4ay", "celestial_parabola"),

    ("INFINITE PARABOLA BLOOM", r"r=a\theta^2", "infinite_bloom"),

    ("ROYAL PARABOLA FRACTAL", r"y=ax^2", "royal_fractal"),

    ("GALACTIC PARABOLA WHEEL", r"x^2=4ay", "galactic_wheel"),

    ("ETERNAL PARABOLA MANDALA", r"y^2=4ax", "eternal_mandala"),

    ("ULTIMATE PARABOLA UNIVERSE", r"x^2=4ay", "ultimate_universe"),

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

    flower_center = DOWN * 4.5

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
# GEOMETRY HELPER — 24 INSANE PARABOLA ART DESIGNS (SET 2)
# ============================================================

def make_diagram(kind, color):

    group = VGroup()

    SCALE = 0.70
    CENTER = UP * 0.15
    LIMIT = 1.48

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
    # CIRCLE-FITTED PARABOLA
    # --------------------------------------------------------

    def parabola(
        a=0.5,
        direction="up",
        angle=0,
        shift_x=0,
        shift_y=0,
        col=None,
        width=2.7,
        extent=1.7
    ):

        if col is None:
            col = color

        points = []

        for t in np.linspace(-extent, extent, 350):

            if direction == "up":
                x, y = t, a*t*t

            elif direction == "down":
                x, y = t, -a*t*t

            elif direction == "right":
                x, y = a*t*t, t

            elif direction == "left":
                x, y = -a*t*t, t

            else:
                x, y = t, a*t*t

            x += shift_x
            y += shift_y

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

    # --------------------------------------------------------
    # ROTATED PARABOLA FLOWER
    # --------------------------------------------------------

    def flower(
        count=8,
        a=0.4,
        extent=1.1,
        width=2.5,
        col1=None,
        col2=PINK
    ):

        result = VGroup()

        if col1 is None:
            col1 = color

        for i in range(count):

            result.add(
                parabola(
                    a=a,
                    angle=TAU*i/count,
                    extent=extent,
                    col=col1 if i%2 == 0 else col2,
                    width=width
                )
            )

        return result

    # --------------------------------------------------------
    # CIRCLE
    # --------------------------------------------------------

    def C(r=1, col=None, width=2.5):

        if col is None:
            col = color

        return Circle(
            radius=r*SCALE,
            color=col,
            stroke_width=width
        ).move_to(CENTER)

    # --------------------------------------------------------
    # DOT
    # --------------------------------------------------------

    def D(x=0, y=0, col=YELLOW, radius=0.04):

        return Dot(
            P(x, y),
            color=col,
            radius=radius
        )

    # --------------------------------------------------------
    # POLYGON
    # --------------------------------------------------------

    def poly(n, r=1, col=WHITE, rotation=0):

        pts = [
            P(
                r*np.cos(rotation+TAU*i/n),
                r*np.sin(rotation+TAU*i/n)
            )
            for i in range(n)
        ]

        obj = Polygon(*pts)
        obj.set_fill(opacity=0)
        obj.set_stroke(col, width=2)

        return obj

    # --------------------------------------------------------
    # CIRCULAR DOTS
    # --------------------------------------------------------

    def dots(n=16, r=1.3, col=YELLOW):

        result = VGroup()

        for i in range(n):

            angle = TAU*i/n

            result.add(
                D(
                    r*np.cos(angle),
                    r*np.sin(angle),
                    col,
                    0.035
                )
            )

        return result

    # --------------------------------------------------------
    # RADIAL LINES
    # --------------------------------------------------------

    def rays(n=12, r=1.35, col=WHITE):

        result = VGroup()

        for i in range(n):

            angle = TAU*i/n

            result.add(
                Line(
                    P(0, 0),
                    P(r*np.cos(angle), r*np.sin(angle)),
                    color=col,
                    stroke_width=1.4
                )
            )

        return result

    # --------------------------------------------------------
    # SPIRAL
    # --------------------------------------------------------

    def spiral(turns=3.5, radius=1.35, col=YELLOW):

        pts = []

        for t in np.linspace(0, TAU*turns, 300):

            r = 0.03 + radius*t/(TAU*turns)

            pts.append(
                P(r*np.cos(t), r*np.sin(t))
            )

        obj = VMobject()
        obj.set_points_smoothly(pts)
        obj.set_stroke(col, width=2.5)

        return obj

    # --------------------------------------------------------
    # PETAL RINGS
    # --------------------------------------------------------

    def rings(count=5, col=BLUE):

        result = VGroup()

        for i in range(count):

            result.add(
                C(
                    r=0.25+i*0.24,
                    col=col if i%2 == 0 else PINK,
                    width=2
                )
            )

        return result

    # ========================================================
    # 1. ROYAL PARABOLA EMPRESS
    # ========================================================

    if kind == "royal_empress":

        group.add(
            C(1.65, WHITE),
            C(1.4, YELLOW),
            poly(12, 1.28, PINK, PI/12),
            poly(24, 1.05, BLUE),
            flower(16, 0.32, 0.85, 2.4),
            flower(12, 0.23, 0.62, 2.2, YELLOW, PINK),
            dots(32, 1.48, YELLOW),
            C(0.32, PINK),
            C(0.17, WHITE)
        )

    # ========================================================
    # 2. COSMIC PARABOLA NEBULA
    # ========================================================

    elif kind == "cosmic_nebula":

        group.add(
            C(1.65, WHITE),
            poly(8, 1.35, BLUE, PI/8),
            flower(12, 0.42, 1.0, 2.5),
            flower(16, 0.25, 0.72, 2.0, PINK, BLUE),
            spiral(3.0, 1.2, YELLOW),
            dots(28, 1.45, PINK),
            C(0.25, YELLOW)
        )

    # ========================================================
    # 3. CRYSTAL PARABOLA BLOOM
    # ========================================================

    elif kind == "crystal_bloom":

        group.add(
            C(1.65, WHITE),
            poly(6, 1.35, BLUE, PI/6),
            poly(12, 1.12, YELLOW),
            flower(12, 0.48, 1.0, 2.4, BLUE, PINK),
            flower(6, 0.3, 0.72, 2.2, YELLOW, color),
            dots(24, 1.48, WHITE),
            C(0.3, PINK)
        )

    # ========================================================
    # 4. INFINITY PARABOLA CROWN
    # ========================================================

    elif kind == "infinity_crown":

        group.add(
            C(1.65, WHITE),
            poly(16, 1.35, YELLOW),
            flower(16, 0.35, 0.95),
            flower(8, 0.28, 0.68, 2.2, PINK, BLUE),
            spiral(2.5, 1.1, YELLOW),
            dots(32, 1.48, PINK),
            C(0.22, WHITE)
        )

    # ========================================================
    # 5. PHOENIX PARABOLA ART
    # ========================================================

    elif kind == "phoenix_art":

        group.add(
            C(1.65, WHITE),
            poly(8, 1.35, ORANGE, PI/8),
            flower(10, 0.52, 0.95, 2.7, RED, ORANGE),
            flower(10, 0.28, 0.65, 2.2, YELLOW, PINK),
            rays(16, 1.3, ORANGE),
            dots(24, 1.45, YELLOW),
            C(0.25, RED)
        )

    # ========================================================
    # 6. DIAMOND PARABOLA MANDALA
    # ========================================================

    elif kind == "diamond_mandala":

        group.add(
            C(1.65, WHITE),
            poly(4, 1.4, YELLOW, PI/4),
            poly(8, 1.25, BLUE, PI/8),
            poly(16, 1.05, PINK),
            flower(16, 0.35, 0.85),
            flower(8, 0.25, 0.65, 2.2, YELLOW, BLUE),
            dots(32, 1.48, PINK),
            C(0.28, WHITE)
        )

    # ========================================================
    # 7. PARABOLA BUTTERFLY
    # ========================================================

    elif kind == "parabola_butterfly":

        group.add(
            C(1.65, WHITE),
            parabola(0.48, "up", col=color, extent=1.2),
            parabola(0.48, "down", col=PINK, extent=1.2),
            parabola(0.48, "left", col=BLUE, extent=1.2),
            parabola(0.48, "right", col=YELLOW, extent=1.2),
            flower(8, 0.3, 0.8),
            D(0, 0, WHITE, 0.08)
        )

    # ========================================================
    # 8. PARABOLA HELIX
    # ========================================================

    elif kind == "parabola_helix":

        group.add(
            C(1.65, WHITE),
            spiral(3.8, 1.25, YELLOW),
            flower(8, 0.35, 0.95, 2.2),
            flower(8, 0.22, 0.65, 2.0, BLUE, PINK),
            dots(24, 1.45, WHITE),
            C(0.2, PINK)
        )

    # ========================================================
    # 9. DOUBLE CRYSTAL CURVE
    # ========================================================

    elif kind == "double_crystal":

        group.add(
            C(1.65, WHITE),
            poly(6, 1.35, BLUE),
            poly(6, 1.05, YELLOW, PI/6),
            flower(12, 0.42, 0.9),
            flower(12, 0.25, 0.65, 2.0, PINK, BLUE),
            dots(24, 1.45, YELLOW),
            C(0.28, WHITE)
        )

    # ========================================================
    # 10. PARABOLA SUNBURST
    # ========================================================

    elif kind == "sunburst":

        group.add(
            C(1.65, WHITE),
            rays(24, 1.4, YELLOW),
            flower(12, 0.42, 0.95, 2.5, ORANGE, YELLOW),
            flower(12, 0.25, 0.65, 2.0, RED, PINK),
            poly(12, 0.9, WHITE),
            C(0.32, ORANGE)
        )

    # ========================================================
    # 11. PARABOLA LOTUS
    # ========================================================

    elif kind == "parabola_lotus":

        group.add(
            C(1.65, WHITE),
            poly(12, 1.35, PINK),
            flower(12, 0.48, 1.0, 2.5, PINK, color),
            flower(12, 0.28, 0.7, 2.0, BLUE, YELLOW),
            dots(24, 1.45, YELLOW),
            C(0.28, WHITE)
        )

    # ========================================================
    # 12. QUANTUM PARABOLA
    # ========================================================

    elif kind == "quantum_parabola":

        group.add(
            C(1.65, WHITE),
            rings(5, BLUE),
            flower(8, 0.4, 0.95, 2.4, BLUE, PINK),
            flower(8, 0.25, 0.68, 2.0, YELLOW, color),
            dots(32, 1.45, WHITE),
            C(0.25, YELLOW)
        )

    # ========================================================
    # 13. PARABOLA RADIANCE
    # ========================================================

    elif kind == "parabola_radiance":

        group.add(
            C(1.65, WHITE),
            rays(16, 1.3, BLUE),
            flower(16, 0.38, 0.95),
            poly(16, 1.2, YELLOW),
            dots(32, 1.45, PINK),
            C(0.28, WHITE)
        )

    # ========================================================
    # 14. GEOMETRIC PARABOLA WEB
    # ========================================================

    elif kind == "parabola_web":

        group.add(
            C(1.65, WHITE),
            poly(8, 1.3, BLUE),
            poly(8, 1.0, PINK, PI/8),
            flower(8, 0.4, 1.0),
            flower(16, 0.22, 0.65, 2.0, YELLOW, BLUE),
            dots(24, 1.45, WHITE),
            C(0.2, YELLOW)
        )

    # ========================================================
    # 15. PARABOLA ORBITAL FLOWER
    # ========================================================

    elif kind == "orbital_flower":

        group.add(
            C(1.65, WHITE),
            rings(4, BLUE),
            flower(12, 0.38, 0.9),
            flower(12, 0.23, 0.65, 2.0, PINK, YELLOW),
            dots(24, 1.45, YELLOW),
            C(0.25, PINK)
        )

    # ========================================================
    # 16. PARABOLA STAR GATE
    # ========================================================

    elif kind == "star_gate":

        group.add(
            C(1.65, WHITE),
            poly(8, 1.4, YELLOW, PI/8),
            poly(8, 1.05, BLUE),
            flower(8, 0.45, 1.0, 2.5),
            flower(16, 0.25, 0.65, 2.0, PINK, BLUE),
            dots(32, 1.48, YELLOW),
            C(0.3, WHITE)
        )

    # ========================================================
    # 17. PARABOLA WAVE MATRIX
    # ========================================================

    elif kind == "wave_matrix":

        group.add(
            C(1.65, WHITE),
            flower(8, 0.35, 1.0, 2.0),
            flower(8, 0.25, 0.72, 2.0, BLUE, PINK),
            poly(12, 1.15, YELLOW),
            dots(24, 1.45, WHITE)
        )

        for i in range(6):

            group.add(
                parabola(
                    0.28+i*0.07,
                    "up" if i%2 == 0 else "down",
                    shift_x=(i-2.5)*0.1,
                    extent=1.0,
                    col=color if i%2 == 0 else BLUE,
                    width=2
                )
            )

    # ========================================================
    # 18. PARABOLA CRYSTAL WHEEL
    # ========================================================

    elif kind == "crystal_wheel":

        group.add(
            C(1.65, WHITE),
            poly(12, 1.35, BLUE),
            poly(12, 1.05, YELLOW, PI/12),
            flower(12, 0.42, 0.95),
            flower(12, 0.25, 0.65, 2.0, PINK, BLUE),
            dots(36, 1.48, WHITE),
            C(0.28, YELLOW)
        )

    # ========================================================
    # 19. CELESTIAL PARABOLA
    # ========================================================

    elif kind == "celestial_parabola":

        group.add(
            C(1.65, WHITE),
            C(1.35, BLUE),
            poly(12, 1.25, YELLOW),
            flower(16, 0.4, 0.95),
            flower(12, 0.24, 0.65, 2.0, PINK, BLUE),
            spiral(2.5, 0.95, YELLOW),
            dots(32, 1.48, WHITE),
            C(0.3, PINK)
        )

    # ========================================================
    # 20. INFINITE PARABOLA BLOOM
    # ========================================================

    elif kind == "infinite_bloom":

        group.add(
            C(1.65, WHITE),
            poly(16, 1.3, YELLOW),
            flower(16, 0.38, 0.95),
            flower(16, 0.22, 0.65, 2.0, PINK, BLUE),
            spiral(3.2, 0.85, YELLOW),
            dots(32, 1.48, WHITE),
            C(0.28, BLUE)
        )

    # ========================================================
    # 21. ROYAL PARABOLA FRACTAL
    # ========================================================

    elif kind == "royal_fractal":

        group.add(
            C(1.65, WHITE),
            poly(8, 1.35, YELLOW),
            poly(16, 1.08, BLUE),
            flower(16, 0.42, 0.95),
            flower(8, 0.25, 0.65, 2.0, PINK, YELLOW),
            dots(40, 1.48, WHITE),
            C(0.32, PINK)
        )

    # ========================================================
    # 22. GALACTIC PARABOLA WHEEL
    # ========================================================

    elif kind == "galactic_wheel":

        group.add(
            C(1.65, WHITE),
            rings(5, BLUE),
            poly(12, 1.35, YELLOW),
            flower(16, 0.38, 0.95),
            flower(16, 0.22, 0.65, 2.0, PINK, BLUE),
            spiral(2.8, 0.9, YELLOW),
            dots(40, 1.48, WHITE),
            C(0.3, PINK)
        )

    # ========================================================
    # 23. ETERNAL PARABOLA MANDALA
    # ========================================================

    elif kind == "eternal_mandala":

        group.add(
            C(1.65, WHITE),
            C(1.35, YELLOW),
            poly(12, 1.25, PINK),
            poly(24, 1.0, BLUE),
            flower(24, 0.35, 0.9),
            flower(12, 0.23, 0.62, 2.0, YELLOW, PINK),
            dots(40, 1.48, WHITE),
            C(0.3, BLUE),
            C(0.15, WHITE)
        )

    # ========================================================
    # 24. ULTIMATE PARABOLA UNIVERSE
    # ========================================================

    elif kind == "ultimate_universe":

        group.add(
            C(1.65, WHITE),
            C(1.4, YELLOW),
            C(1.12, BLUE),
            poly(16, 1.3, PINK),
            poly(12, 1.0, YELLOW),
            flower(24, 0.36, 0.92),
            flower(16, 0.24, 0.68, 2.0, BLUE, PINK),
            flower(8, 0.18, 0.48, 2.0, YELLOW, WHITE),
            spiral(2.5, 0.85, YELLOW),
            dots(48, 1.48, WHITE),
            C(0.35, PINK),
            C(0.2, WHITE),
            D(0, 0, YELLOW, 0.08)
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

class ParabolaArt2(ThreeDScene):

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
                font_size=26,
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

            panel.move_to(RIGHT * 6 + DOWN * 0.5 )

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
                .move_to(ORIGIN)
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