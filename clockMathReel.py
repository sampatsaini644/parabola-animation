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

BG_DARK = "#000000"

BG_GLOW = "#D900FF"

NUMBER_COLORS = [
    "#690336",  # 1
    "#ED4D04",  # 2
    "#04EA60",  # 3
    "#E98902",  # 4
    "#8705EA",  # 5
    "#EAC705",  # 6
    "#EA061D",  # 7
    "#03E3AB",  # 8
    "#63024C",  # 9
    "#805A03",  # 10
    "#4B7605",  # 11
    "#0724DF",  # 12
]


# ==============================================
# RADIAL GREEN GLOW BACKGROUND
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

    for i in range(40):

        radius = 6.5 - i * 0.10

        opacity = 0.003 + (i / 40) * 0.012

        circle = Circle(
            radius=radius,
            stroke_width=0,
            fill_color=BG_GLOW,
            fill_opacity=opacity
        )

        circle.move_to(ORIGIN)

        glow.add(circle)

    return VGroup(bg, glow)


# ==============================================
# MAIN ANIMATION
# ==============================================

class Clock(ThreeDScene):

    def construct(self):

        # ======================================
        # 1. BACKGROUND
        # ======================================

        background = create_background()

        background.set_z_index(-10)

        self.add(background)

        background_glow = background[1]


        # ======================================
        # 2. LOGO FLOWER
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
        )

        flower_core.move_to(flower_center)


        flower = VGroup(
            petals,
            flower_core
        )


        # ======================================
        # 3. BRAND NAME
        # ======================================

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


        # ======================================
        # 4. LOGO REVEAL
        # ======================================

        self.play(

            LaggedStart(
                *[
                    FadeIn(petal, scale=0.1)
                    for petal in petals
                ],
                lag_ratio=0.12
            ),

            FadeIn(
                flower_core,
                scale=0.1
            ),

            Write(brand),

            run_time=0.2
        )



        # ==============================================
        # 5. PREMIUM NEW YEAR TITLE
        # ==============================================
        
        title_text = Text(
            "HAPPY NEW YEAR 2027",
            font="Arial",
            font_size=34,
            weight=BOLD,
            slant=ITALIC,
            color="#FFD700"
        )
        
        title_text.set_stroke(
            color="#FFB800",
            width=1,
            opacity=0.8
        )
        
        
        subtitle = Text(
            "NOW WISHES TIME 11:11",
            font="Arial",
            font_size=23,
            weight=BOLD,
            color="#FF69B4"
        )
        
        subtitle.set_stroke(
            color="#FF1493",
            width=0.5,
            opacity=0.7
        )
        
        
        # ==============================================
        # TITLE GROUP
        # ==============================================
        
        title_content = VGroup(
            title_text,
            subtitle
        ).arrange(
            DOWN,
            buff=0.22
        )
        
        
        # ==============================================
        # GOLDEN UNDERLINE
        # ==============================================
        
        title_underline = Line(
            LEFT * (title_content.width * 0.42),
            RIGHT * (title_content.width * 0.42),
            color="#FFD700",
            stroke_width=3
        )
        
        title_underline.next_to(
            title_content,
            DOWN,
            buff=0.18
        )
        
        
        # ==============================================
        # GLASS PANEL
        # ==============================================
        
        title_glass = RoundedRectangle(
            corner_radius=0.30,
            width=title_content.width + 0.85,
            height=title_content.height + 0.85
        )
        
        title_glass.set_fill(
            color="#3D3A14",
            opacity=0.45
        )
        
        title_glass.set_stroke(
            color="#FFD700",
            width=1.8,
            opacity=0.65
        )
        
        
        # ==============================================
        # INNER GLASS BORDER
        # ==============================================
        
        inner_glass = RoundedRectangle(
            corner_radius=0.25,
            width=title_glass.width - 0.12,
            height=title_glass.height - 0.12
        )
        
        inner_glass.set_fill(
            opacity=0
        )
        
        inner_glass.set_stroke(
            color=WHITE,
            width=0.7,
            opacity=0.20
        )
        
        
        # ==============================================
        # GOLDEN GLOW BORDER
        # ==============================================
        
        glow_border = VGroup()
        
        for width, opacity in [
            (12, 0.035),
            (7, 0.06),
            (3, 0.12),
        ]:
        
            glow = RoundedRectangle(
                corner_radius=0.30,
                width=title_glass.width,
                height=title_glass.height
            )
        
            glow.set_fill(
                opacity=0
            )
        
            glow.set_stroke(
                color="#FFD700",
                width=width,
                opacity=opacity
            )
        
            glow_border.add(glow)
        
        
        # ==============================================
        # FINAL TITLE GROUP
        # ==============================================
        
        title_group = VGroup(
            glow_border,
            title_glass,
            inner_glass,
            title_content,
            title_underline
        )
        
        title_group.move_to(
            UP * 4.2
        )
        
        title_group.set_z_index(2)
        
        
        # ==============================================
        # SMOOTH TITLE REVEAL
        # ==============================================
        
        self.play(
        
            FadeIn(
                glow_border,
                scale=0.85
            ),
        
            FadeIn(
                title_glass,
                scale=0.85
            ),
        
            FadeIn(
                inner_glass,
                scale=0.9
            ),
        
            run_time=0.1,
        
            rate_func=smooth
        
        )
        
        
        self.play(
        
            LaggedStart(
        
                FadeIn(title_text),
        
                FadeIn(
                    subtitle,
                    shift=UP * 0.15
                ),
        
                Create(title_underline),
        
                lag_ratio=0.25
        
            ),
        
            run_time=0.4,
        
            rate_func=smooth
        
        )

        # ======================================
        # 6. GLASS CLOCK SHADOW
        # ======================================

        shadow_layers = VGroup()

        for i in range(8):

            shadow = Circle(
                radius=2.35 + i * 0.025
            )

            shadow.shift(
                DOWN * (0.10 + i * 0.015)
            )

            shadow.set_fill(
                "#000000",
                opacity=0
            )

            shadow.set_stroke(
                color="#000000",
                width=12 - i,
                opacity=0.035
            )

            shadow_layers.add(shadow)

        self.add(shadow_layers)


        # ======================================
        # 7. GLASS CLOCK BODY
        # ======================================

        glass_body = Circle(
            radius=2.35
        )

        glass_body.set_fill(
            color="#38DFA0",
            opacity=0.10
        )

        glass_body.set_stroke(
            color="#A9DBFF",
            width=2.5,
            opacity=0.75
        )

        self.add(glass_body)


        # ======================================
        # 8. LIQUID GREEN GLASS LAYER
        # ======================================

        liquid_layer = Circle(
            radius=2.22
        )

        liquid_layer.set_fill(
            color="#65F5B5",
            opacity=0.045
        )

        liquid_layer.set_stroke(
            width=0
        )

        self.add(liquid_layer)


        # ======================================
        # 9. GLASS DEPTH EDGE
        # ======================================

        depth_edge = Arc(
            radius=2.35,
            start_angle=PI * 1.05,
            angle=PI * 0.90
        )

        depth_edge.shift(DOWN * 0.045)

        depth_edge.set_stroke(
            color="#4A9BD8",
            width=5,
            opacity=0.55
        )

        self.add(depth_edge)


        # ======================================
        # 10. CENTER GLASS LIGHT
        # ======================================

        center_light = Circle(
            radius=2.15
        )

        center_light.set_fill(
            color=WHITE,
            opacity=0.018
        )

        center_light.set_stroke(
            width=0
        )

        self.add(center_light)


        # ======================================
        # 11. OUTER GLASS GLOW
        # ======================================

        outer_glow = VGroup()

        for width, opacity in [

            (12, 0.035),
            (8, 0.055),
            (5, 0.09),

        ]:

            ring = Circle(
                radius=2.35
            )

            ring.set_fill(
                opacity=0
            )

            ring.set_stroke(
                color="#72BDFA",
                width=width,
                opacity=opacity * 0.65
            )

            outer_glow.add(ring)

        self.add(outer_glow)


        # ======================================
        # 12. INNER GLASS BORDER
        # ======================================

        inner_border = Circle(
            radius=2.22
        )

        inner_border.set_fill(
            opacity=0
        )

        inner_border.set_stroke(
            color=WHITE,
            width=1,
            opacity=0.20
        )

        self.add(inner_border)


        # ======================================
        # 13. TOP GLASS REFLECTION
        # ======================================

        top_reflection = Arc(
            radius=2.25,
            start_angle=PI * 0.12,
            angle=PI * 0.76
        )

        top_reflection.set_stroke(
            color=WHITE,
            width=3,
            opacity=0.35
        )

        self.add(top_reflection)


        # ======================================
        # 14. SMALL LIGHT REFLECTION
        # ======================================

        highlight = Arc(
            radius=2.18,
            start_angle=PI * 0.22,
            angle=PI * 0.30
        )

        highlight.set_stroke(
            color=WHITE,
            width=5,
            opacity=0.15
        )

        self.add(highlight)


        # ======================================
        # 15. BOTTOM GLASS REFLECTION
        # ======================================

        bottom_reflection = Arc(
            radius=2.25,
            start_angle=PI * 1.08,
            angle=PI * 0.50
        )

        bottom_reflection.set_stroke(
            color="#ED4D04",
            width=2,
            opacity=0.18
        )

        self.add(bottom_reflection)


        # ======================================
        # 16. MATHEMATICAL EXPRESSIONS
        # ======================================

        expressions = [

            r"i^4",
            r"\sqrt{4}",
            r"\int_0^3 1\,dx",
            r"2^2",
            r"\frac{5!}{4!}",
            r"3!",
            r"\sqrt{49}",
            r"2^3",
            r"3^2",
            r"\frac{10!}{9!}",
            r"\binom{11}{1}",
            r"3\times4",

        ]


        math_numbers = VGroup()

        number_radius = 1.82

        for i, expression in enumerate(expressions):

            # 1 TO 12 CLOCK POSITION
            angle = PI / 2 - (i + 1) * TAU / 12

            equation = MathTex(
                expression,
                font_size=35,
                color=NUMBER_COLORS[i]
            )

            max_width = 0.95

            if equation.width > max_width:

                equation.scale_to_fit_width(
                    max_width
                )

            position = np.array([

                number_radius * np.cos(angle),
                number_radius * np.sin(angle),
                0

            ])

            equation.move_to(position)

            math_numbers.add(equation)

        self.add(math_numbers)


        # ======================================
        # 17. REAL WORKING CLOCK
        # ======================================

        HOUR_LENGTH = 0.95

        MINUTE_LENGTH = 1.40

        SECOND_LENGTH = 1.75

        # Starting time = 11:11:00

        START_TIME = (11 * 3600) + (11 * 60)
        
        time_tracker = ValueTracker(START_TIME)


        # ======================================
        # 18. HAND CREATION FUNCTION
        # ======================================

        def create_hand(length, width, angle):

            return Line(
                ORIGIN,
                UP * length,
                color=WHITE,
                stroke_width=width
            ).rotate(
                -angle,
                about_point=ORIGIN
            )


        # ======================================
        # 19. SECOND HAND
        # ======================================

        second_hand = always_redraw(

            lambda: create_hand(
                SECOND_LENGTH,
                2.5,

                TAU *
                time_tracker.get_value() / 60
            )

        )


        # ======================================
        # 20. MINUTE HAND
        # ======================================

        minute_hand = always_redraw(

            lambda: create_hand(
                MINUTE_LENGTH,
                5,

                TAU *
                time_tracker.get_value() / 3600
            )

        )


        # ======================================
        # 21. HOUR HAND
        # ======================================

        hour_hand = always_redraw(

            lambda: create_hand(
                HOUR_LENGTH,
                7,

                TAU *
                time_tracker.get_value() / 43200
            )

        )


        # ======================================
        # 22. CENTER PIN
        # ======================================

        center_pin = Circle(
            radius=0.075,
            fill_color=WHITE,
            fill_opacity=1,
            stroke_width=0
        )

        self.add(

            hour_hand,
            minute_hand,
            second_hand,
            center_pin

        )


        # ======================================
        # 23. COLOR BLENDING FUNCTION
        # ======================================

        def blend_colors(color1, color2, alpha):

            return interpolate_color(

                ManimColor(color1),
                ManimColor(color2),
                alpha

            )


        # ======================================
        # 24. SYNCHRONIZED COLOR TRANSITION
        # ======================================

        def update_colors():

            t = time_tracker.get_value() - START_TIME

            # Every 5 seconds next number
            phase = t / 5

            # Every 5 seconds next number
            phase = t / 5

            segment = int(phase) % 12

            progress = phase - int(phase)

            progress = smooth(progress)

            current_index = segment

            next_index = (segment + 1) % 12

            glow_color = blend_colors(
                NUMBER_COLORS[current_index],
                NUMBER_COLORS[next_index],
                progress
            )


            # Background radial green glow
            for i, circle in enumerate(background_glow):

                opacity = 0.003 + (i / 40) * 0.012

                circle.set_fill(
                    color= "#D900FF",
                    opacity=opacity
                )


            # Outer glass glow
            for ring in outer_glow:

                ring.set_stroke(
                    color=glow_color
                )


            # Glass body border
            body_color = blend_colors(
                "#A9DBFF",
                glow_color,
                0.55
            )

            glass_body.set_stroke(
                color=body_color,
                width=2.5,
                opacity=0.75
            )


            # Glass depth edge
            depth_edge.set_stroke(
                color=glow_color,
                width=5,
                opacity=0.55
            )


            # Bottom reflection
            bottom_reflection.set_stroke(
                color=glow_color,
                width=2,
                opacity=0.18
            )


        # ======================================
        # 25. COLOR TRANSITION DRIVER
        # ======================================

        color_driver = VectorizedPoint()

        update_colors()

        self.add(

            time_tracker,

            color_driver

        )


        # ======================================
        # 26. RUN CLOCK + COLOR ANIMATION
        # ======================================

        self.play(

            time_tracker.animate.set_value(START_TIME + 11),

            UpdateFromAlphaFunc(

                color_driver,

                lambda mob, alpha: update_colors()

            ),

            run_time=11,

            rate_func=linear

        )


        # ======================================
        # 27. CLEANUP
        # ======================================

        self.remove(

            color_driver,

            time_tracker

        )