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
# 24 PARABOLA GEOMETRY TOPICS
# ============================================================

CARDS = [

    ("STANDARD PARABOLA", r"x^2=4ay", "standard"),
    ("DOWNWARD PARABOLA", r"x^2=-4ay", "downward"),
    ("RIGHT PARABOLA", r"y^2=4ax", "right"),
    ("LEFT PARABOLA", r"y^2=-4ax", "left"),

    ("FOCUS OF PARABOLA", r"F=(0,a)", "focus"),
    ("DIRECTRIX", r"y=-a", "directrix"),
    ("AXIS OF PARABOLA", r"x=0", "axis"),
    ("LATUS RECTUM", r"LR=4a", "latus"),

    ("FOCAL CHORD", r"t_1t_2=-1", "focal_chord"),
    ("TANGENT", r"tx=y+t^2", "tangent"),
    ("NORMAL", r"y-t^2=-\frac{1}{t}(x-2t)", "normal"),
    ("CHORD OF CONTACT", r"(t_1+t_2)x=2(y+t_1t_2)", "chord"),

    ("MIDPOINT OF CHORD", r"M=\left(\frac{x_1+x_2}{2},\frac{y_1+y_2}{2}\right)", "midpoint"),
    ("SUBTANGENT", r"ST=2t", "subtangent"),
    ("SUBNORMAL", r"SN=2t^3", "subnormal"),
    ("DOUBLE ORDINATE", r"y=k", "double_ordinate"),

    ("FOCAL RADII", r"SP=a(1+t^2)", "focal_radius"),
    ("PARALLEL TANGENTS", r"t_1=t_2", "parallel"),
    ("TWO TANGENTS", r"tx=y+t^2", "two_tangents"),
    ("INSCRIBED TRIANGLE", r"x^2=4ay", "triangle"),

    ("COMMON TANGENT", r"tx=y+t^2", "common_tangent"),
    ("COMMON NORMALS", r"y-t^2=-\frac{1}{t}(x-2t)", "common_normal"),
    ("POLE AND POLAR", r"x x_1=2(y+y_1)", "polar"),
    ("PARAMETRIC POINTS", r"P=(2t,t^2)", "parametric"),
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
# GEOMETRY HELPER — COMPLETE CORRECTED VERSION
# Standard Parabola: x² = 4y
# ============================================================

def make_diagram(kind, color):

    group = VGroup()

    SCALE = 0.70
    CENTER = UP * 0.15

    def P(x, y):
        return CENTER + np.array([
            x * SCALE,
            y * SCALE,
            0
        ])

    def line(x1, y1, x2, y2, col=WHITE, width=6):
        return Line(
            P(x1, y1),
            P(x2, y2),
            color=col,
            stroke_width=width
        )

    def dot(x, y, col=YELLOW, radius=0.055):
        return Dot(
            P(x, y),
            color=col,
            radius=radius
        )

    def label(text, x, y, col=WHITE, size=20):
        obj = MathTex(
            text,
            color=col,
            font_size=size
        )
        obj.move_to(P(x, y))
        return obj

    # --------------------------------------------------------
    # STANDARD PARABOLA: x² = 4y
    # --------------------------------------------------------

    def parabola(col=color):
        return ParametricFunction(
            lambda t: P(2 * t, t ** 2),
            t_range=[-1.9, 1.9],
            color=col,
            stroke_width=7
        )

    # Coordinate axes
    group.add(
        line(-2.5, 0, 2.5, 0, GREY_B, 4),
        line(0, -1.4, 0, 3.4, GREY_B, 4),
    )

    # --------------------------------------------------------
    # 1. STANDARD PARABOLA
    # --------------------------------------------------------

    if kind == "standard":

        group.add(
            parabola(),
            dot(0, 0, RED),
            dot(0, 1, YELLOW),
            line(-2.2, -1, 2.2, -1, BLUE, 5),
            label("V", 0.2, -0.3),
            label("F", 0.25, 1.15),
        )

    # --------------------------------------------------------
    # 2. DOWNWARD PARABOLA
    # x² = -4y
    # --------------------------------------------------------

    elif kind == "downward":

        curve = ParametricFunction(
            lambda t: P(2 * t, -t ** 2),
            t_range=[-1.9, 1.9],
            color=color,
            stroke_width=7
        )

        group.add(
            curve,
            dot(0, 0, RED),
            dot(0, -1, YELLOW),
            line(-2.2, 1, 2.2, 1, BLUE, 5),
            label("F", 0.25, -1.2),
        )

    # --------------------------------------------------------
    # 3. RIGHT PARABOLA
    # y² = 4x
    # --------------------------------------------------------

    elif kind == "right":

        curve = ParametricFunction(
            lambda t: P(t ** 2, 2 * t),
            t_range=[-1.8, 1.8],
            color=color,
            stroke_width=7
        )

        group.add(
            curve,
            dot(0, 0, RED),
            dot(1, 0, YELLOW),
            line(-1, -2.2, -1, 2.2, BLUE, 5),
            label("F", 1.2, 0.25),
        )

    # --------------------------------------------------------
    # 4. LEFT PARABOLA
    # y² = -4x
    # --------------------------------------------------------

    elif kind == "left":

        curve = ParametricFunction(
            lambda t: P(-t ** 2, 2 * t),
            t_range=[-1.8, 1.8],
            color=color,
            stroke_width=7
        )

        group.add(
            curve,
            dot(0, 0, RED),
            dot(-1, 0, YELLOW),
            line(1, -2.2, 1, 2.2, BLUE, 5),
            label("F", -1.2, 0.25),
        )

    # --------------------------------------------------------
    # 5. FOCUS
    # F = (0,1)
    # --------------------------------------------------------

    elif kind == "focus":

        group.add(
            parabola(),
            dot(0, 1, YELLOW, 0.09),
            label("F", 0.35, 1.25, YELLOW),
            line(-0.2, 1, 0.2, 1, YELLOW, 5),
        )

    # --------------------------------------------------------
    # 6. DIRECTRIX
    # y = -1
    # --------------------------------------------------------

    elif kind == "directrix":

        group.add(
            parabola(),
            line(-2.5, -1, 2.5, -1, BLUE, 5),
            label("y=-1", 1.8, -1.3, BLUE),
            dot(0, 1, YELLOW),
        )

    # --------------------------------------------------------
    # 7. AXIS OF PARABOLA
    # x = 0
    # --------------------------------------------------------

    elif kind == "axis":

        group.add(
            parabola(),
            line(0, -1.2, 0, 3.3, YELLOW, 5),
            label("Axis", 0.6, 2.8, YELLOW),
        )

    # --------------------------------------------------------
    # 8. LATUS RECTUM
    # Endpoints: (-2,1), (2,1)
    # --------------------------------------------------------

    elif kind == "latus":

        group.add(
            parabola(),
            line(-2, 1, 2, 1, YELLOW, 5),
            dot(-2, 1),
            dot(2, 1),
            dot(0, 1, RED),
            label("L", -2.2, 1.3),
            label("R", 2.2, 1.3),
        )

    # --------------------------------------------------------
    # 9. FOCAL CHORD
    # Parameters: t1 = 2, t2 = -1/2
    # t1 * t2 = -1
    # --------------------------------------------------------

    elif kind == "focal_chord":

        group.add(
            parabola(),
            line(-1, 0.25, 4, 4, YELLOW, 5),
            line(0, 1, -1, 0.25, GREEN, 5),
            line(0, 1, 4, 4, GREEN, 5),
            dot(-1, 0.25),
            dot(4, 4),
            dot(0, 1, RED),
            label("P", -1.3, 0.5),
            label("Q", 4, 4.3),
            label("F", 0.3, 1.2),
        )

    # --------------------------------------------------------
    # 10. TANGENT
    # P = (2,1), t = 1
    # y = x - 1
    # --------------------------------------------------------

    elif kind == "tangent":

        t = 1

        x = 2 * t
        y = t ** 2

        group.add(
            parabola(),
            line(-1, -2, 4, 3, YELLOW, 5),
            dot(x, y, RED),
            label("P", x + 0.3, y + 0.3),
        )

    # --------------------------------------------------------
    # 11. NORMAL
    # P = (2,1), t = 1
    # y = -x + 3
    # --------------------------------------------------------

    elif kind == "normal":

        t = 1

        group.add(
            parabola(),
            line(0, 3, 3, 0, YELLOW, 5),
            dot(2, 1, RED),
            label("P", 2.3, 1.3),
        )

    # --------------------------------------------------------
    # 12. CHORD OF CONTACT
    # t1 = -1, t2 = 1
    # y = 1
    # --------------------------------------------------------

    elif kind == "chord":

        group.add(
            parabola(),
            line(-2, 1, 2, 1, YELLOW, 5),
            dot(-2, 1),
            dot(2, 1),
            label("P", -2.2, 1.3),
            label("Q", 2.2, 1.3),
        )

    # --------------------------------------------------------
    # 13. MIDPOINT OF CHORD
    # --------------------------------------------------------

    elif kind == "midpoint":

        group.add(
            parabola(),
            line(-2, 1, 2, 1, YELLOW, 5),
            dot(-2, 1),
            dot(2, 1),
            dot(0, 1, RED, 0.09),
            label("M", 0.3, 1.3, RED),
        )

    # --------------------------------------------------------
    # 14. SUBTANGENT
    # P = (2,1)
    # Tangent meets x-axis at T = (1,0)
    # Foot of ordinate = (2,0)
    # --------------------------------------------------------

    elif kind == "subtangent":

        group.add(
            parabola(),

            # Tangent
            line(-1, -2, 4, 3, YELLOW, 5),

            # Ordinate
            line(2, 0, 2, 1, WHITE, 5),

            # Subtangent
            line(1, 0, 2, 0, BLUE, 5),

            dot(2, 1, RED),
            dot(1, 0, BLUE),
            dot(2, 0, WHITE),

            label("P", 2.3, 1.3),
            label("T", 0.8, -0.3),
        )

    # --------------------------------------------------------
    # 15. SUBNORMAL
    # P = (2,1)
    # Normal meets x-axis at N = (3,0)
    # --------------------------------------------------------

    elif kind == "subnormal":

        group.add(
            parabola(),

            # Normal
            line(0, 3, 3, 0, YELLOW, 5),

            # Ordinate
            line(2, 0, 2, 1, WHITE, 5),

            # Subnormal
            line(2, 0, 3, 0, BLUE, 5),

            dot(2, 1, RED),
            dot(2, 0, WHITE),
            dot(3, 0, BLUE),

            label("P", 2.3, 1.3),
            label("N", 3.2, -0.3),
        )

    # --------------------------------------------------------
    # 16. DOUBLE ORDINATE
    # y = 1
    # --------------------------------------------------------

    elif kind == "double_ordinate":

        group.add(
            parabola(),
            line(-2, 1, 2, 1, YELLOW, 5),
            dot(-2, 1),
            dot(2, 1),
            line(0, 0, 0, 1, BLUE, 5),
        )

    # --------------------------------------------------------
    # 17. FOCAL RADII
    # Focus F = (0,1)
    # --------------------------------------------------------

    elif kind == "focal_radius":

        group.add(
            parabola(),
            line(0, 1, -2, 1, YELLOW, 5),
            line(0, 1, 2, 1, YELLOW, 5),
            dot(0, 1, RED),
            dot(-2, 1),
            dot(2, 1),
            label("F", 0.2, 1.3),
        )

    # --------------------------------------------------------
    # 18. PARALLEL TANGENTS
    # Two distinct tangents to the same parabola cannot
    # be parallel. Show two tangents intersecting.
    # --------------------------------------------------------

    elif kind == "parallel":

        group.add(
            parabola(),

            # Tangent at t = -1
            line(-2, 1, 1, -2, YELLOW, 5),

            # Tangent at t = 1
            line(-1, -2, 3, 2, GREEN, 5),

            dot(-2, 1),
            dot(2, 1),
            dot(0, -1, RED),

            label("NOT", 0.4, -1.5, RED),
        )

    # --------------------------------------------------------
    # 19. TWO TANGENTS
    # t1 = -1 and t2 = 1
    # y = -x - 1
    # y = x - 1
    # Intersection = (0,-1)
    # --------------------------------------------------------

    elif kind == "two_tangents":

        group.add(
            parabola(),

            line(-2, 1, 1, -2, YELLOW, 5),
            line(-1, -2, 3, 2, GREEN, 5),

            dot(-2, 1, YELLOW),
            dot(2, 1, GREEN),
            dot(0, -1, RED),

            label("T", 0.3, -1.3, RED),
        )

    # --------------------------------------------------------
    # 20. INSCRIBED TRIANGLE
    # All three vertices lie on parabola.
    # --------------------------------------------------------

    elif kind == "triangle":

        group.add(
            parabola(),

            Polygon(
                P(-2, 1),
                P(2, 1),
                P(0, 0),
                color=YELLOW,
                stroke_width=5,
                fill_opacity=0.12
            ),

            dot(-2, 1),
            dot(2, 1),
            dot(0, 0, RED),
        )

    # --------------------------------------------------------
    # 21. COMMON TANGENT
    # Parabola and circle touch at P = (2,1)
    #
    # Circle centre C = (3,0)
    # Radius = sqrt(2)
    # Common tangent: y = x - 1
    # --------------------------------------------------------

    elif kind == "common_tangent":

        circle = Circle(
            radius=np.sqrt(2) * SCALE,
            color=GREEN,
            stroke_width=7
        ).move_to(P(3, 0))

        group.add(
            parabola(),
            circle,

            # Common tangent
            line(-1, -2, 4, 3, YELLOW, 5),

            dot(2, 1, RED),
            dot(3, 0, GREEN),

            label("P", 2.3, 1.3),
            label("C", 3.3, -0.3, GREEN),
        )

    # --------------------------------------------------------
    # 22. COMMON NORMAL
    # Same parabola and circle
    # Common normal: x + y = 3
    # --------------------------------------------------------

    elif kind == "common_normal":

        circle = Circle(
            radius=np.sqrt(2) * SCALE,
            color=GREEN,
            stroke_width=7
        ).move_to(P(3, 0))

        group.add(
            parabola(),
            circle,

            # Common normal
            line(0, 3, 3, 0, YELLOW, 5),

            dot(2, 1, RED),
            dot(3, 0, GREEN),

            label("P", 2.3, 1.3),
            label("C", 3.3, -0.3, GREEN),
        )

    # --------------------------------------------------------
    # 23. POLE AND POLAR
    # Pole A = (2,2)
    # Polar: 2x = 2(y+2)
    # Therefore y = x - 2
    # --------------------------------------------------------

    elif kind == "polar":

        group.add(
            parabola(),

            # Polar line
            line(-1, -3, 4, 2, YELLOW, 5),

            # Pole
            dot(2, 2, RED, 0.09),

            label("A", 2.3, 2.3, RED),
        )

    # --------------------------------------------------------
    # 24. PARAMETRIC POINTS
    # P(-1) = (-2,1)
    # Q(1) = (2,1)
    # --------------------------------------------------------

    elif kind == "parametric":

        group.add(
            parabola(),

            dot(-2, 1, YELLOW),
            dot(0, 0, RED),
            dot(2, 1, GREEN),

            line(-2, 1, 2, 1, BLUE, 5),

            label("P", -2.2, 1.3),
            label("Q", 2.2, 1.3),
        )

    return group


# ============================================================
# MAIN SCENE
# ============================================================

class ParabolaGeometry(ThreeDScene):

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
            "Parabola Math Geometry | EASY",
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

            diagram.move_to(UP * 0.1)

            # -----------------------------------------------
            # FORMULA
            # -----------------------------------------------

            equation = MathTex(
                formula,
                font_size=37,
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

            panel.move_to(RIGHT * 5)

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