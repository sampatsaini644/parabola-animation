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

BG_DARK = "#020817"       # Permanent dark background
BG_CENTER = "#123D75"     # Original center color (currently unused)
BG_GLOW = "#1B5BA0"       # Initial glow color

# ==============================================
# RADIAL GLOW BACKGROUND
# ==============================================

def create_background():

    bg = Rectangle(
        width=config.frame_width + 1,
        height=config.frame_height + 1,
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

        circle.move_to(ORIGIN)
        glow.add(circle)

    return VGroup(bg, glow)


# ==============================================
# MAIN ANIMATION CLASS
# ==============================================

class Animation4(ThreeDScene):

    def construct(self):

        background = create_background()

        self.add(background)
        
        # Background glow reference
        background_glow = background[1]
        # ==================================
        # LOGO FLOWER
        # ==================================

        flower_center = DOWN * 5.25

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

        flower = VGroup(
            petals,
            flower_core
        )

        # ==================================
        # BRAND NAME
        # ==================================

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

        # ==================================
        # LOGO REVEAL
        # ==================================

        self.play(
            LaggedStart(
                *[
                    FadeIn(petal, scale=0.1)
                    for petal in petals
                ],
                lag_ratio=0.12
            ),

            FadeIn(flower_core, scale=0.1),

            Write(brand),

            run_time=0.1
        )


        # ==========================================
        # MAIN TITLE
        # ==========================================

        title_text = Text(
            "MATH | Infinity Collections..!",
            font_size=48,
            color="#FF69B4",
            weight=BOLD,
            slant=ITALIC
        )

        title_text.scale_to_fit_width(7)


        # ==========================================
        # UNDERLINE
        # ==========================================

        underline = Line(
            LEFT * 3.5,
            RIGHT * 3.5,
            color="#FF69B4",
            stroke_width=4
        )

        underline.next_to(
            title_text,
            DOWN,
            buff=0.18
        )


        # ==========================================
        # GLASSMORPHISM TITLE PANEL
        # ==========================================

        title_bg = RoundedRectangle(
            width=8,
            height=1.4,
            corner_radius=0.35,
            stroke_color="#FF69B4",
            stroke_width=2,
            fill_color="#FFB6D9",
            fill_opacity=0.16
        )

        title_bg.move_to(UP * 5)


        # ==========================================
        # COMBINE TITLE
        # ==========================================

        title_group = VGroup(
            title_text,
            underline
        )

        title_group.move_to(
            title_bg.get_center()
        )


        # ==========================================
        # SHOW TITLE
        # ==========================================

        self.play(
            FadeIn(title_bg),
            FadeIn(title_group),
            run_time=0.2
        )


        # ==========================================
        # GLASSMORPHISM CARD FUNCTION
        # ==========================================

        def glass_card(width=6, height=8):

            card = RoundedRectangle(
                width=width,
                height=height,
                corner_radius=0.8,
                stroke_width=2,
                fill_opacity=0.18
            )

            return card


        # ==========================================
        # CARD COLORS
        # ==========================================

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


        # ==========================================
        # PREVIOUS CARDS STORAGE
        # ==========================================

        previous_cards = []


        # ==========================================
        # CARD ANIMATION FUNCTION
        # ==========================================

        def show_card(title, symbol, value, color):

            # --------------------------------------
            # CREATE CARD
            # --------------------------------------

            card = glass_card()

            card.set_fill(
                color,
                opacity=0.18
            )

            card.set_stroke(
                color,
                width=2
            )


            # --------------------------------------
            # TITLE BAR
            # --------------------------------------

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


            # --------------------------------------
            # TITLE TEXT
            # --------------------------------------

            heading = Text(
                title,
                font_size=30,
                color=WHITE,
                weight=BOLD
            )

            heading.scale_to_fit_width(2)

            heading.move_to(
                title_bar.get_center()
            )


            # --------------------------------------
            # MATHEMATICAL SYMBOL
            # --------------------------------------

            equation = MathTex(
                symbol,
                font_size=75,
                color=WHITE
            )

            equation.scale_to_fit_width(1)
            equation.scale_to_fit_height(1.2)

            equation.move_to(card.get_center() + UP*0.5)


            # --------------------------------------
            # APPROXIMATE VALUE
            # --------------------------------------

            value_text = Text(
                value,
                font_size=30,
                color=WHITE,
                weight=BOLD
            )

            value_text.scale_to_fit_width(4)

            value_text.move_to(
                DOWN * 2.2
            )


            # --------------------------------------
            # COMPLETE PANEL
            # --------------------------------------

            panel = VGroup(
                card,
                title_bar,
                heading,
                equation,
                value_text
            )


            # --------------------------------------
            # STARTING POSITION
            # --------------------------------------

            panel.move_to(RIGHT * 6)

            self.add(panel)


            # --------------------------------------
            # COLLECT ANIMATIONS
            # --------------------------------------

            animations = []


            # --------------------------------------
            # REMOVE OLDEST CARD
            # --------------------------------------

            if len(previous_cards) >= 5:

                oldest_card = previous_cards.pop(0)

                animations.append(
                    FadeOut(
                        oldest_card,
                        shift=LEFT * 1.5
                    )
                )


            # --------------------------------------
            # MOVE PREVIOUS CARDS
            # --------------------------------------

            for old_card in previous_cards:

                animations.append(
                    old_card.animate
                    .shift(LEFT * 0.9)
                    .shift(IN * 0.7)
                    .scale(0.78)
                    .set_opacity(0.65)
                )


            # --------------------------------------
            # NEW CARD MOVEMENT
            # --------------------------------------

            animations.append(
                panel.animate
                .move_to(ORIGIN)
                .shift(IN * 0.8)
                .scale(0.88)
            )

            # --------------------------------------
            # BACKGROUND COLOR TRANSITION
            # --------------------------------------
            
            background_animation = []
            
            for i, circle in enumerate(background_glow):
            
                opacity = 0.025 * (1 - i / 24)
            
                background_animation.append(
                    circle.animate.set_fill(
                        color,
                        opacity=opacity
                    )
                )
            
            
            # --------------------------------------
            # ALL ANIMATIONS TOGETHER
            # --------------------------------------
            
            self.play(
                *animations,
                *background_animation,
                run_time=0.1
            )
            

            # --------------------------------------
            # STORE CURRENT CARD
            # --------------------------------------

            previous_cards.append(panel)


        # ==========================================
        # 24 MATHEMATICAL SPECIAL SYMBOLS
        # ==========================================
        
        infinity_data = [

                ("INFINITY", r"\infty", "Unbounded quantity"),
            
                ("POSITIVE INFINITY", r"+\infty", "Positive endlessness"),
            
                ("NEGATIVE INFINITY", r"-\infty", "Negative endlessness"),
            
                ("INFINITY SQUARED", r"\infty^2", "Infinity multiplied by itself"),
            
                ("INFINITY CUBED", r"\infty^3", "Infinity to the third power"),
            
                ("RECIPROCAL INFINITY", r"\frac{1}{\infty}", "Approaches zero"),
            
                ("INFINITY PLUS ONE", r"\infty+1", "Still infinity"),
            
                ("INFINITY TIMES ZERO", r"0\times\infty", "Indeterminate form"),
            
                ("INFINITY OVER INFINITY", r"\frac{\infty}{\infty}", "Indeterminate form"),
            
                ("INFINITY MINUS INFINITY", r"\infty-\infty", "Indeterminate form"),
            
                ("LIMIT TO INFINITY", r"\lim_{x\to\infty}f(x)", "Limit at infinity"),
            
                ("COUNTABLE INFINITY", r"\aleph_0", "Countably infinite sets"),
            
                ("ALEPH ONE", r"\aleph_1", "Next cardinal infinity"),
            
                ("REAL NUMBER CARDINALITY", r"\mathfrak{c}", "Size of real numbers"),
            
                ("POWER SET", r"2^{\aleph_0}", "Cardinality of the continuum"),
            
                ("INFINITY SERIES", r"\sum_{n=1}^{\infty}\frac{1}{n}", "Harmonic series diverges"),
            
                ("GEOMETRIC SERIES", r"\sum_{n=0}^{\infty}\frac{1}{2^n}", "Infinite sum equals 2"),
            
                ("INFINITE PRODUCT", r"\prod_{n=1}^{\infty}", "Infinite multiplication"),
            
                ("GRAHAM'S NUMBER", r"G", "Enormous finite number"),
            
                ("BUSY BEAVER", r"BB(n)", "Fast-growing function"),
            
                ("HILBERT HOTEL", r"\mathbb{N}", "Infinite hotel paradox"),
            
                ("CANTOR'S THEOREM", r"|A|<|\mathcal{P}(A)|", "Power set is larger"),
            
                ("INFINITE FRACTION", r"\frac{1}{1+\frac{1}{1+\cdots}}", "Infinite continued fraction"),
            
                ("EULER IDENTITY", r"e^{i\pi}+1=0", "Beautiful mathematical identity")
            
            ]
        # ==========================================
        # PLAY ALL 24 SPECIAL SYMBOL CARDS
        # ==========================================
        
        for i, (title, symbol, value) in enumerate(infinity_data):
        
            color = card_colors[i]
        
            show_card(
                title,
                symbol,
                value,
                color
            )
        
            self.wait(0.5)


        # ==========================================
        # FINAL WAIT
        # ==========================================

        self.wait(0.4)