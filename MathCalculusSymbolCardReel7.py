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

class Animation3(ThreeDScene):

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
            "MATH-SPHARE",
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
            "CALCULUS | Math Symbols..!",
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
                font_size=28,
                color=WHITE,
                weight=BOLD
            )

            heading.scale_to_fit_width(3)
            heading.scale_to_fit_height(0.2)

            heading.move_to(
                title_bar.get_center()
            )


            # --------------------------------------
            # MATHEMATICAL SYMBOL
            # --------------------------------------

            equation = MathTex(
                symbol,
                font_size=200,
                color=WHITE
            )

            equation.scale_to_fit_height(1.7)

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

            value_text.scale_to_fit_width(2.8)
            value_text.scale_to_fit_height(0.3)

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
        
        calculus_data = [

                ("DERIVATIVE", r"\frac{dy}{dx}", "Rate of change"),
            
                ("FIRST DERIVATIVE", r"f'(x)", "First order derivative"),
            
                ("SECOND DERIVATIVE", r"f''(x)", "Second order derivative"),
            
                ("PARTIAL DERIVATIVE", r"\frac{\partial f}{\partial x}", "Partial rate of change"),
            
                ("SECOND PARTIAL", r"\frac{\partial^2 f}{\partial x^2}", "Second partial derivative"),
            
                ("MIXED PARTIAL", r"\frac{\partial^2 f}{\partial x \partial y}", "Mixed partial derivative"),
            
                ("INTEGRAL", r"\int f(x)\,dx", "Indefinite integration"),
            
                ("DEFINITE INTEGRAL", r"\int_a^b f(x)\,dx", "Integration with limits"),
            
                ("DOUBLE INTEGRAL", r"\iint f(x,y)\,dA", "Double integration"),
            
                ("TRIPLE INTEGRAL", r"\iiint f(x,y,z)\,dV", "Triple integration"),
            
                ("CONTOUR INTEGRAL", r"\oint f(z)\,dz", "Closed path integration"),
            
                ("LINE INTEGRAL", r"\int_C f(x,y)\,ds", "Integration along a curve"),
            
                ("LIMIT", r"\lim_{x\to a} f(x)", "Value approached by function"),
            
                ("INFINITY LIMIT", r"\lim_{x\to\infty} f(x)", "Limit at infinity"),
            
                ("NABLA", r"\nabla f", "Gradient operator"),
            
                ("DIVERGENCE", r"\nabla\cdot\vec{F}", "Divergence of a field"),
            
                ("CURL", r"\nabla\times\vec{F}", "Curl of a vector field"),
            
                ("LAPLACIAN", r"\nabla^2 f", "Second spatial derivative"),
            
                ("TOTAL DIFFERENTIAL", r"df", "Total change in function"),
            
                ("INFINITESIMAL", r"dx", "Infinitesimal change"),
            
                ("JACOBIAN", r"\frac{\partial(u,v)}{\partial(x,y)}", "Transformation determinant"),
            
                ("TAYLOR SERIES", r"\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^n", "Function expansion"),
            
                ("LEIBNIZ RULE", r"\frac{d}{dx}(uv)", "Derivative of a product"),
            
                ("FUNDAMENTAL THEOREM", r"\int_a^b f'(x)\,dx", "Connects derivative and integral")
            
            ]
        # ==========================================
        # PLAY ALL 24 SPECIAL SYMBOL CARDS
        # ==========================================
        
        for i, (title, symbol, value) in enumerate(calculus_data):
        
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