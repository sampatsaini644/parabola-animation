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
# 24 BEAUTIFUL CIRCLE ART TOPICS
# ============================================================

CARDS = [

    ("CIRCLE MANDALA", r"r=R", "mandala"),

    ("FLOWER OF LIFE", r"d=2r", "flower_of_life"),

    ("CONCENTRIC CIRCLES", r"x^2+y^2=r^2", "concentric"),

    ("INTERLOCKING CIRCLES", r"d<2r", "interlocking"),

    ("CIRCULAR SPIRAL", r"r=a+b\theta", "spiral"),

    ("YIN YANG DESIGN", r"r=R", "yin_yang"),

    ("GEOMETRIC LOTUS", r"\theta=\frac{2\pi}{n}", "lotus"),

    ("SIX CIRCLE FLOWER", r"d=r", "six_flower"),

    ("VESICA PISCIS", r"d=r", "vesica"),

    ("EIGHT CIRCLE FLOWER", r"\theta=\frac{2\pi}{8}", "eight_flower"),

    ("TWELVE CIRCLE ROSETTE", r"\theta=\frac{2\pi}{12}", "twelve_rosette"),

    ("CIRCLE LATTICE", r"(x-h)^2+(y-k)^2=r^2", "circle_lattice"),

    ("SPIRAL CIRCLES", r"r_n=a-bn", "spiral_circles"),

    ("SACRED GEOMETRY", r"d=2r", "sacred_geometry"),

    ("INFINITE RINGS", r"r_n=na", "infinite_rings"),

    ("CIRCULAR GRID", r"x^2+y^2=R^2", "circular_grid"),

    ("THREE CIRCLE DESIGN", r"d=2r", "three_circle"),

    ("SEVEN CIRCLE FLOWER", r"N=1+6", "seven_flower"),

    ("CIRCULAR ORBITS", r"x=R\cos\theta", "orbit"),

    ("DUAL CIRCLE PATTERN", r"d<2r", "dual_circles"),

    ("CIRCULAR GALAXY", r"r=a+b\theta", "galaxy"),

    ("CIRCLE WEB", r"\theta=\frac{2\pi}{n}", "circle_web"),

    ("FLOWER GEOMETRY", r"\theta=\frac{2\pi}{n}", "flower_geometry"),

    ("INFINITY CIRCLES", r"x^2+y^2=R^2", "infinity_circles"),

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
# GEOMETRY HELPER — 24 BEAUTIFUL CIRCLE ART DESIGNS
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

    def C(x=0, y=0, r=1, col=color, width=5):

        return Circle(
            radius=r * SCALE,
            color=col,
            stroke_width=width,
        ).move_to(P(x, y))

    # --------------------------------------------------------
    # DOT
    # --------------------------------------------------------

    def D(x, y, col=YELLOW, radius=0.045):

        return Dot(
            P(x, y),
            color=col,
            radius=radius,
        )

    # --------------------------------------------------------
    # LINE
    # --------------------------------------------------------

    def L(x1, y1, x2, y2, col=WHITE, width=4):

        return Line(
            P(x1, y1),
            P(x2, y2),
            color=col,
            stroke_width=width,
        )

    # --------------------------------------------------------
    # POINT ON CIRCLE
    # --------------------------------------------------------

    def point(angle, r=1, cx=0, cy=0):

        return (
            cx + r * np.cos(angle),
            cy + r * np.sin(angle)
        )

    # --------------------------------------------------------
    # CIRCLE ARRANGEMENT
    # --------------------------------------------------------

    def ring_of_circles(count, distance, radius,
                        rotation=PI/2, col=color):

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
    # PETAL PATTERN
    # --------------------------------------------------------

    def petals(count, radius=1, col=color,
               distance=0.7):

        result = VGroup()

        for i in range(count):

            angle = TAU * i / count

            x = distance * np.cos(angle)
            y = distance * np.sin(angle)

            result.add(
                C(x, y, radius, col)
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
    # 1. CIRCLE MANDALA
    # ========================================================

    if kind == "mandala":

        group.add(
            C(r=1.5, col=color),
            C(r=0.75, col=YELLOW),
            C(r=0.25, col=PINK),

            petals(
                8, 0.85,
                color,
                0.75
            ),

            petals(
                8, 0.42,
                YELLOW,
                0.75
            ),

            circular_dots(16, 1.5),
        )

    # ========================================================
    # 2. FLOWER OF LIFE
    # ========================================================

    elif kind == "flower_of_life":

        group.add(
            C(r=1, col=WHITE),

            ring_of_circles(
                6, 1, 1,
                PI/2,
                color
            ),

            C(r=2, col=YELLOW),

            circular_dots(6, 1),
        )

    # ========================================================
    # 3. CONCENTRIC RINGS
    # ========================================================

    elif kind == "concentric":

        for i in range(12):

            radius = 0.20 + i * 0.145

            col = [
                color,
                BLUE,
                PINK,
                YELLOW,
                GREEN,
            ][i % 5]

            group.add(
                C(r=radius, col=col, width=4)
            )

        group.add(
            D(0, 0, WHITE, 0.07)
        )

    # ========================================================
    # 4. INTERLOCKING CIRCLES
    # ========================================================

    elif kind == "interlocking":

        group.add(
            C(-0.65, 0, 1, YELLOW),
            C(0.65, 0, 1, color),

            C(0, 0.65, 1, BLUE),
            C(0, -0.65, 1, PINK),

            C(r=0.3, col=WHITE),
        )

    # ========================================================
    # 5. CIRCULAR SPIRAL
    # ========================================================

    elif kind == "spiral":

        for i in range(8):

            radius = 1.5 - i * 0.12

            group.add(
                C(
                    0.35 * np.cos(i * 0.55),
                    0.35 * np.sin(i * 0.55),
                    radius,
                    [
                        color,
                        PINK,
                        BLUE,
                        YELLOW,
                    ][i % 4],
                    4
                )
            )

        group.add(
            D(0, 0, WHITE, 0.07)
        )

    # ========================================================
    # 6. YIN YANG CIRCLE
    # ========================================================

    elif kind == "yin_yang":

        group.add(
            C(r=1.7, col=WHITE, width=6),

            C(0, 0.85, 0.85, color),
            C(0, -0.85, 0.85, YELLOW),

            D(0, 0.85, YELLOW, 0.09),
            D(0, -0.85, color, 0.09),
        )

        group.add(
            ParametricFunction(
                lambda t: P(
                    0.85 * np.sin(PI * t),
                    1.7 * t
                ),
                t_range=[-1, 1],
                color=WHITE,
                stroke_width=5
            )
        )

    # ========================================================
    # 7. GEOMETRIC LOTUS
    # ========================================================

    elif kind == "lotus":

        group.add(
            C(r=1.65, col=color),
            petals(8, 0.85, PINK, 0.85),
            petals(8, 0.48, BLUE, 0.85),
            petals(8, 0.23, YELLOW, 0.85),
            C(r=0.15, col=WHITE),
            circular_dots(8, 1.65),
        )

    # ========================================================
    # 8. SIX CIRCLE FLOWER
    # ========================================================

    elif kind == "six_flower":

        group.add(
            C(r=1, col=WHITE),

            ring_of_circles(
                6, 1, 1,
                PI/2,
                YELLOW
            ),

            C(r=2, col=color),

            circular_dots(6, 2),
        )

    # ========================================================
    # 9. VESICA PISCIS
    # ========================================================

    elif kind == "vesica":

        group.add(
            C(-0.75, 0, 1.5, color),
            C(0.75, 0, 1.5, YELLOW),

            C(r=0.35, col=PINK),

            D(0, 1.299, WHITE),
            D(0, -1.299, WHITE),
        )

    # ========================================================
    # 10. EIGHT CIRCLE FLOWER
    # ========================================================

    elif kind == "eight_flower":

        group.add(
            C(r=0.8, col=WHITE),

            ring_of_circles(
                8, 0.8, 0.8,
                PI/2,
                color
            ),

            C(r=1.8, col=YELLOW),

            circular_dots(8, 1.8),
        )

    # ========================================================
    # 11. TWELVE CIRCLE ROSETTE
    # ========================================================

    elif kind == "twelve_rosette":

        group.add(
            C(r=0.8, col=WHITE),

            ring_of_circles(
                12, 0.8, 0.8,
                PI/2,
                color
            ),

            C(r=1.65, col=YELLOW),

            circular_dots(12, 1.65),
        )

    # ========================================================
    # 12. CIRCLE LATTICE
    # ========================================================

    elif kind == "circle_lattice":

        group.add(
            C(r=2, col=WHITE),
            ring_of_circles(
                6, 1, 1,
                PI/2,
                color
            ),
            ring_of_circles(
                12, 1.7, 0.7,
                PI/2,
                YELLOW
            ),

            circular_dots(12, 1.7),
        )

    # ========================================================
    # 13. SPIRAL CIRCLES
    # ========================================================

    elif kind == "spiral_circles":

        for i in range(10):

            angle = i * 0.55

            group.add(
                C(
                    0.75 * np.cos(angle),
                    0.75 * np.sin(angle),
                    1.35 - i * 0.09,
                    [
                        PINK,
                        BLUE,
                        YELLOW,
                        color,
                    ][i % 4],
                    4
                )
            )

    # ========================================================
    # 14. SACRED GEOMETRY
    # ========================================================

    elif kind == "sacred_geometry":

        group.add(
            C(r=1.7, col=color),

            ring_of_circles(
                6, 1, 1,
                PI/2,
                YELLOW
            ),

            ring_of_circles(
                6, 1.7, 0.7,
                PI/2,
                BLUE
            ),

            C(r=0.35, col=PINK),

            circular_dots(6, 1.7),
        )

    # ========================================================
    # 15. INFINITE RINGS
    # ========================================================

    elif kind == "infinite_rings":

        for i in range(20):

            radius = 0.12 + i * 0.09

            group.add(
                C(
                    r=radius,
                    col=[
                        color,
                        YELLOW,
                        BLUE,
                        PINK,
                    ][i % 4],
                    width=3
                )
            )

    # ========================================================
    # 16. CIRCULAR GRID
    # ========================================================

    elif kind == "circular_grid":

        group.add(
            C(r=1.8, col=color),

            C(r=1.25, col=YELLOW),

            C(r=0.65, col=BLUE),

            ring_of_circles(
                8, 1.25, 0.65,
                PI/8,
                PINK
            ),

            circular_dots(16, 1.8),
        )

    # ========================================================
    # 17. THREE CIRCLE DESIGN
    # ========================================================

    elif kind == "three_circle":

        group.add(
            C(0, 0.8, 1, color),
            C(-0.7, -0.4, 1, PINK),
            C(0.7, -0.4, 1, YELLOW),

            C(r=0.25, col=WHITE),
        )

    # ========================================================
    # 18. SEVEN CIRCLE FLOWER
    # ========================================================

    elif kind == "seven_flower":

        group.add(
            C(r=0.9, col=WHITE),

            ring_of_circles(
                6, 0.9, 0.9,
                PI/2,
                color
            ),

            C(r=1.8, col=YELLOW),

            circular_dots(12, 1.8),
        )

    # ========================================================
    # 19. ORBIT DESIGN
    # ========================================================

    elif kind == "orbit":

        group.add(
            C(r=0.3, col=PINK),

            C(r=1, col=BLUE),

            C(r=1.5, col=YELLOW),

            C(r=1.9, col=color),

            circular_dots(8, 1.9),

            circular_dots(6, 1.5),
        )

        for angle in [0, PI/3, 2*PI/3]:

            x = 1.35 * np.cos(angle)
            y = 1.35 * np.sin(angle)

            group.add(
                D(x, y, WHITE, 0.075)
            )

    # ========================================================
    # 20. DUAL CIRCLES
    # ========================================================

    elif kind == "dual_circles":

        group.add(
            C(-0.7, 0, 1.2, color),
            C(0.7, 0, 1.2, YELLOW),

            C(r=0.5, col=PINK),

            C(r=1.9, col=BLUE),
        )

        group.add(
            circular_dots(12, 1.9)
        )

    # ========================================================
    # 21. CIRCULAR GALAXY
    # ========================================================

    elif kind == "galaxy":

        group.add(
            C(r=0.25, col=PINK),
            C(r=0.55, col=BLUE),
            C(r=0.85, col=YELLOW),
        )

        for i in range(30):

            angle = i * 2.4

            radius = 0.35 + i * 0.045

            x = radius * np.cos(angle)
            y = radius * np.sin(angle)

            group.add(
                D(
                    x, y,
                    [
                        color,
                        BLUE,
                        YELLOW,
                        PINK,
                    ][i % 4],
                    0.035 + (i % 3) * 0.012
                )
            )

    # ========================================================
    # 22. CIRCLE WEB
    # ========================================================

    elif kind == "circle_web":

        group.add(
            C(r=1.9, col=color),

            C(r=1.45, col=YELLOW),

            C(r=0.95, col=BLUE),

            C(r=0.45, col=PINK),

            ring_of_circles(
                12, 1.9, 0.7,
                PI/12,
                GREEN
            ),

            circular_dots(12, 1.9),
        )

    # ========================================================
    # 23. FLOWER GEOMETRY
    # ========================================================

    elif kind == "flower_geometry":

        group.add(
            C(r=1.75, col=color),

            petals(
                6, 1.15,
                YELLOW,
                0.65
            ),

            petals(
                12, 0.55,
                PINK,
                0.75
            ),

            petals(
                6, 0.3,
                BLUE,
                0.35
            ),

            C(r=0.15, col=WHITE),

            circular_dots(12, 1.75),
        )

    # ========================================================
    # 24. INFINITY CIRCLES
    # ========================================================

    elif kind == "infinity_circles":

        group.add(
            C(-0.8, 0, 1.2, color),
            C(0.8, 0, 1.2, BLUE),

            C(r=0.35, col=PINK),

            C(r=1.9, col=YELLOW),

            circular_dots(16, 1.9),
        )

    return group

# ============================================================
# MAIN SCENE
# ============================================================

class CirclesArt(ThreeDScene):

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