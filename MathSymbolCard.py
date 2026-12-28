from manim import *
import numpy as np
import random
import math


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
BG_CENTER = "#123D75"
BG_GLOW = "#1B5BA0"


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

    for i in range(20):

        circle = Circle(
            radius=4.5 - i * 0.15,
            stroke_width=0,
            fill_color=BG_GLOW,
            fill_opacity=0.012
        )

        circle.move_to(ORIGIN)
        glow.add(circle)

    return VGroup(bg, glow)


# ==============================================
# MAIN ANIMATION CLASS
# ==============================================

class Animation(ThreeDScene):

    def construct(self):

        background = create_background()
        self.add(background) 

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
            "MATH | Alphabet Symbol..!",
            font_size=48,
            color="#FF69B4",
            weight=BOLD,
            slant=ITALIC
        )
        
        title_text.scale_to_fit_width(7)
        
        
        # UNDERLINE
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
        # GLASSMORPHISM BACKGROUND PANEL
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
        # COMBINE EVERYTHING
        # ==========================================
        
        title_group = VGroup(
            title_text,
            underline
        )
        
        title_group.move_to(
            title_bg.get_center()
        )

        # ==========================================
        # SHOW MAIN TITLE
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
            "#4361EE"
        ]
        
        
        # ==========================================
        # PREVIOUS CARDS STORAGE
        # ==========================================
        
        previous_cards = []
        
        
        # ==========================================
        # CARD ANIMATION FUNCTION
        # ==========================================
        
        def show_card(title, symbol, color):
        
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
                width=4.5,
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
        
            heading.move_to(
                title_bar.get_center()
            )
        
            # --------------------------------------
            # MATHEMATICAL SYMBOL
            # --------------------------------------
        
            equation = MathTex(
                symbol,
                font_size=150,
                color=WHITE
            )
        
            equation.move_to(ORIGIN)
        
            # --------------------------------------
            # COMPLETE PANEL
            # --------------------------------------
        
            panel = VGroup(
                card,
                title_bar,
                heading,
                equation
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
            # PREVIOUS CARDS MOVEMENT
            # --------------------------------------
        
            # Maximum 5 cards visible
        
            if len(previous_cards) >= 5:
        
                oldest_card = previous_cards.pop(0)
        
                animations.append(
                    FadeOut(
                        oldest_card,
                        shift=LEFT * 1.5
                    )
                )
        
            # Move remaining cards
        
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
            # ALL ANIMATIONS TOGETHER
            # --------------------------------------
        
            self.play(
                *animations,
                run_time=0.1
            )
        
            # --------------------------------------
            # STORE CURRENT CARD
            # --------------------------------------
        
            previous_cards.append(panel)
        
        
        # ==========================================
        # 24 GREEK MATHEMATICAL SYMBOLS
        # ==========================================
        
        symbols_data = [
        
            ("ALPHA", r"\alpha"),
            ("BETA", r"\beta"),
            ("GAMMA", r"\gamma"),
            ("DELTA", r"\delta"),
            ("EPSILON", r"\epsilon"),
            ("ZETA", r"\zeta"),
            ("ETA", r"\eta"),
            ("THETA", r"\theta"),
            ("IOTA", r"\iota"),
            ("KAPPA", r"\kappa"),
            ("LAMBDA", r"\lambda"),
            ("MU", r"\mu"),
            ("NU", r"\nu"),
            ("XI", r"\xi"),
            ("OMICRON", r"o"),
            ("PI", r"\pi"),
            ("RHO", r"\rho"),
            ("SIGMA", r"\sigma"),
            ("TAU", r"\tau"),
            ("UPSILON", r"\upsilon"),
            ("PHI", r"\phi"),
            ("CHI", r"\chi"),
            ("PSI", r"\psi"),
            ("OMEGA", r"\omega")
        
        ]
        
        
        # ==========================================
        # PLAY ALL 24 CARDS
        # ==========================================
        
        for i, (title, symbol) in enumerate(symbols_data):
        
            color = card_colors[i]
        
            show_card(
                title,
                symbol,
                color
            )
        
            self.wait(0.5)