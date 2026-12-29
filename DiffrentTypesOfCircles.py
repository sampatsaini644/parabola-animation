from manim import *
import numpy as np

# ==============================================
# CONFIGURATION
# ==============================================

config.pixel_width = 1080
config.pixel_height = 1920

config.frame_height = 16
config.frame_width = 9

config.frame_rate = 30
config.renderer = "cairo"


# ==============================================
# BACKGROUND COLORS
# ==============================================

BG_DARK = "#020817"
BG_GLOW = "#1B5BA0"

PINK = "#FF69B4"


# ==============================================
# RADIAL GLOW BACKGROUND
# ==============================================

def create_background():

    bg = Rectangle(
        width=10,
        height=17,
        stroke_width=0,
        fill_color=BG_DARK,
        fill_opacity=1
    )

    glow = VGroup()

    for i in range(30):

        circle = Circle(
            radius=5.5 - i * 0.15,
            stroke_width=0,
            fill_color=BG_GLOW,
            fill_opacity=0.025
        )

        glow.add(circle)

    return VGroup(bg, glow)


# ==============================================
# CARD COLORS
# ==============================================

card_colors = [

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


# ==============================================
# 24 EXPONENT VALUES
# ==============================================

n_values = [

    12, 10, 8, 6, 5, 4,
    3, 2.5, 2, 1.75, 1.5, 1.25,
    1, 0.9, 0.8, 0.7, 0.6, 0.5,

    -0.25, -0.5, -0.75,
    -1, -1.5, -2

]


# ==============================================
# CURVE NAMES
# ==============================================

def get_curve_name(n):

    if n == 2:
        return "PERFECT CIRCLE"

    elif n == 1:
        return "DIAMOND CURVE"

    elif n > 2:
        return "ROUNDED SQUARE"

    elif 1 < n < 2:
        return "ROUNDED DIAMOND"

    elif 0 < n < 1:
        return "ASTROID-LIKE CURVE"

    else:
        return "NEGATIVE EXPONENT CURVE"

# ==============================================
# GENERATE MATHEMATICAL CURVE
# ==============================================

def create_curve(n, color):

    curve_group = VGroup()

    plot_scale = 1.7

    # ------------------------------------------
    # POSITIVE EXPONENTS
    # ------------------------------------------

    if n > 0:

        theta = np.linspace(
            0,
            TAU,
            1200
        )

        x = (
            np.sign(np.cos(theta))
            *
            np.abs(np.cos(theta)) ** (2 / n)
        )

        y = (
            np.sign(np.sin(theta))
            *
            np.abs(np.sin(theta)) ** (2 / n)
        )

        points = [
            np.array([
                plot_scale * a,
                plot_scale * b,
                0
            ])
            for a, b in zip(x, y)
        ]

        curve = VMobject()

        curve.set_points_smoothly(points)

        curve.set_stroke(
            color=color,
            width=8
        )

        curve_group.add(curve)


    else:
    # ----------------------------------
    # NEGATIVE EXPONENT CURVES
    # ----------------------------------

        max_range = 3.0

        x_min = (1 - max_range ** n) ** (1 / n)

        x_values = np.linspace(
            x_min,
            max_range,
            1000
        )

        y_values = (
            1 - x_values ** n
        ) ** (1 / n)

        # ----------------------------------
        # AUTOMATIC SCALING
        # ----------------------------------

        max_coordinate = max(
            np.max(np.abs(x_values)),
            np.max(np.abs(y_values))
        )

        plot_scale = 1.45 / max_coordinate

        # ----------------------------------
        # FOUR SEPARATE BRANCHES
        # ----------------------------------

        for sx, sy in [
            (1, 1),
            (-1, 1),
            (-1, -1),
            (1, -1)
        ]:

            points = [
                np.array([
                    sx * x * plot_scale,
                    sy * y * plot_scale,
                    0
                ])
                for x, y in zip(
                    x_values,
                    y_values
                )
            ]

            branch = VMobject()

            branch.set_points_as_corners(points)

            branch.set_stroke(
                color=color,
                width=4
            )

            curve_group.add(branch)    
    
    return curve_group

# ==============================================
# MAIN ANIMATION
# ==============================================

class DiffrentTypeOfCircle(ThreeDScene):

    def construct(self):

        # ======================================
        # BACKGROUND
        # ======================================

        background = create_background()

        self.add(background)

        background_glow = background[1]

        # ======================================
        # LOGO FLOWER
        # ======================================

        flower_center = DOWN * 4.9

        petals = VGroup()

        for i in range(6):

            angle = i * TAU / 6

            petal = Ellipse(
                width=0.18,
                height=0.45,
                stroke_width=0.1,
                fill_color=WHITE,
                fill_opacity=1
            )

            petal.move_to(
                flower_center +
                np.array([
                    0.31 * np.cos(angle),
                    0.31 * np.sin(angle),
                    0
                ])
            )

            petal.rotate(angle - PI / 2)

            petals.add(petal)

        flower_core = Circle(
            radius=0.09,
            stroke_width=0,
            fill_color=YELLOW,
            fill_opacity=1
        ).move_to(flower_center)

        brand = Text(
            "MATHSPHARE",
            font="Arial",
            font_size=14,
            weight=BOLD,
            color=WHITE
        )

        brand.next_to(
            petals,
            DOWN,
            buff=0.22
        )

        self.play(
            LaggedStart(
                *[
                    FadeIn(p, scale=0.1)
                    for p in petals
                ],
                lag_ratio=0.12
            ),

            FadeIn(flower_core, scale=0.1),

            Write(brand),

            run_time=0.1
        )

        # ======================================
        # MAIN TITLE
        # ======================================

        title_text = Text(
            "Diffrent Types Of Circles | Math",
            font_size=58,
            color=PINK,
            weight=BOLD,
            slant=ITALIC
        )

        title_text.scale_to_fit_width(7)

        underline = Line(
            LEFT * 3.5,
            RIGHT * 3.5,
            color=PINK,
            stroke_width=3
        )

        underline.next_to(
            title_text,
            DOWN,
            buff=0.19
        )

        title_bg = RoundedRectangle(
            width=8,
            height=1.4,
            corner_radius=0.35,
            stroke_color=PINK,
            stroke_width=2,
            fill_color="#FFB6D9",
            fill_opacity=0.16
        )

        title_bg.move_to(UP * 5)

        title_group = VGroup(
            title_text,
            underline
        )

        title_group.move_to(
            title_bg.get_center()
        )

        self.play(
            FadeIn(title_bg),
            FadeIn(title_group),
            run_time=0.2
        )

        # ======================================
        # GLASS CARD FUNCTION
        # ======================================

        def glass_card(width=6, height=8):

            return RoundedRectangle(
                width=width,
                height=height,
                corner_radius=0.8,
                stroke_width=2,
                fill_opacity=0.18
            )

        # ======================================
        # PREVIOUS CARDS
        # ======================================

        previous_cards = []

        # ======================================
        # CARD ANIMATION FUNCTION
        # ======================================

        def show_card(n, color):

            # ----------------------------------
            # CARD BACKGROUND
            # ----------------------------------

            card = glass_card()

            card.set_fill(
                color,
                opacity=0.15
            )

            card.set_stroke(
                color,
                width=2
            )

            # ----------------------------------
            # TITLE BAR
            # ----------------------------------

            title_bar = RoundedRectangle(
                width=4.8,
                height=0.8,
                corner_radius=0.3,
                stroke_width=0,
                fill_color=color,
                fill_opacity=0.85
            )

            title_bar.move_to(
                card.get_top() + DOWN * 0.75
            )

            # ----------------------------------
            # CURVE NAME
            # ----------------------------------

            curve_name = get_curve_name(n)

            heading = Text(
                curve_name,
                font_size=23,
                color=WHITE,
                weight=BOLD
            )

            heading.scale_to_fit_width(4.5)

            heading.move_to(
                title_bar.get_center()
            )

            # ----------------------------------
            # MATHEMATICAL CURVE
            # ----------------------------------

            curve = create_curve(
                n,
                color
            )

            curve.move_to(
                UP * 0.45
            )

            # ----------------------------------
            # MATHEMATICAL EQUATION
            # ----------------------------------

            n_text = str(n)

            equation = MathTex(
                rf"|x|^{{{n_text}}}+|y|^{{{n_text}}}=1",
                font_size=40,
                color=WHITE
            )

            equation.scale_to_fit_width(5)

            equation.move_to(
                DOWN * 2.45
            )

            # ----------------------------------
            # COMPLETE PANEL
            # ----------------------------------

            panel = VGroup(
                card,
                title_bar,
                heading,
                curve,
                equation
            )

            # ----------------------------------
            # STARTING POSITION
            # ----------------------------------

            panel.move_to(
                RIGHT * 6
            )

            self.add(panel)

            animations = []

            # ----------------------------------
            # REMOVE OLDEST CARD
            # ----------------------------------

            if len(previous_cards) >= 5:

                oldest_card = previous_cards.pop(0)

                animations.append(
                    FadeOut(
                        oldest_card,
                        shift=LEFT * 1.5
                    )
                )

            # ----------------------------------
            # MOVE PREVIOUS CARDS
            # ----------------------------------

            for old_card in previous_cards:

                animations.append(
                    old_card.animate
                    .shift(LEFT * 0.9)
                    .shift(IN * 0.7)
                    .scale(0.78)
                    .set_opacity(0.65)
                )

            # ----------------------------------
            # NEW CARD MOVEMENT
            # ----------------------------------

            animations.append(
                panel.animate
                .move_to(ORIGIN)
                .shift(IN * 0.8)
                .scale(0.88)
            )

            # ----------------------------------
            # BACKGROUND GLOW
            # ----------------------------------

            for i, circle in enumerate(background_glow):

                opacity = 0.025 * max(
                    0,
                    1 - i / 24
                )

                animations.append(
                    circle.animate.set_fill(
                        color,
                        opacity=opacity
                    )
                )

            # ----------------------------------
            # PLAY CARD MOVEMENT
            # ----------------------------------

            self.play(
                *animations,
                run_time=0.5,
                rate_func=smooth
            )

            # ----------------------------------
            # DRAW MATHEMATICAL CURVE
            # ----------------------------------

            self.play(
                Create(curve),
                run_time=0.4,
                rate_func=linear
            )

            # ----------------------------------
            # STORE CARD
            # ----------------------------------

            previous_cards.append(panel)

        # ======================================
        # PLAY ALL 24 CARDS
        # ======================================

        for i, n in enumerate(n_values):

            color = card_colors[i]

            show_card(
                n,
                color
            )

            self.wait(0.3)

        # ======================================
        # FINAL WAIT
        # ======================================

        self.wait(1.3)