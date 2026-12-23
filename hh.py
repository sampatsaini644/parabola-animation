from manim import *
import numpy as np
import random

# =====================================================
# CONFIGURATION
# =====================================================

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 8
config.frame_height = 14.222
config.frame_rate = 30
config.background_color = BLACK


class ParabolaGeometry(Scene):

    # =================================================
    # COLORS
    # =================================================

    PINK = "#FF168B"
    GREEN = "#00FF78"
    BLUE = "#168BFF"
    RED = "#FF3030"
    ORANGE = "#FF8C00"
    YELLOW = "#FFE600"
    WHITE = "#FFFFFF"
    AXIS_COLOR = "#777777"

    COLORS = [
        PINK,
        GREEN,
        BLUE,
        RED,
        ORANGE,
        YELLOW
    ]

    A = 0.55


    # =================================================
    # TITLE SYSTEM
    # =================================================
    
    def make_header(self, next_part=False):
    
        if next_part:
            title_text = "Next lecture Parabola"
        else:
            title_text = "1st lecture Parabola"
    
        # WHITE MAIN TITLE
    
        title = Text(
            title_text,
            font_size=28,
            weight=BOLD,
            color=WHITE
        )
    
        # BLUE NEON JEE TITLE
    
        jee = Text(
            "|JEE ADVANCED",
            font_size=28,
            weight=BOLD,
            color="#168BFF"
        )
    
        jee_glow = jee.copy().set_color("#168BFF")
        jee_glow.set_stroke(
            color="#168BFF",
            width=12,
            opacity=0.20
        )
    
        jee_group = VGroup(
            jee_glow,
            jee
        )
    
        # ARRANGEMENT
    
        heading = VGroup(
            title,
            jee_group
        ).arrange(
            RIGHT,
            buff=0.10
        )
    
        heading.move_to(UP * 5)
    
        return heading
    
    
    # =================================================
    # COORDINATE SYSTEM
    # =================================================

    def point(self, x, y):
        return np.array([x * 0.65, y * 0.65 - 0.1, 0])

    def glow_line(self, start, end, color, width=3):

        glow = VGroup()

        glow.add(
            Line(
                start,
                end,
                color=color,
                stroke_width=12,
                stroke_opacity=0.08
            )
        )

        glow.add(
            Line(
                start,
                end,
                color=color,
                stroke_width=7,
                stroke_opacity=0.16
            )
        )

        glow.add(
            Line(
                start,
                end,
                color=color,
                stroke_width=width
            )
        )

        return glow

    def glow_dot(self, position, color, radius=0.055):

        dot = VGroup()

        dot.add(
            Dot(
                position,
                radius=radius * 2.5,
                color=color
            ).set_opacity(0.15)
        )

        dot.add(
            Dot(
                position,
                radius=radius * 1.6,
                color=color
            ).set_opacity(0.35)
        )

        dot.add(
            Dot(
                position,
                radius=radius,
                color=color
            )
        )

        return dot


    # =================================================
    # AXES
    # =================================================

    def create_axes(self):

        x_axis = self.glow_line(
            self.point(-4.5, 0),
            self.point(4.5, 0),
            self.AXIS_COLOR,
            2
        )

        y_axis = self.glow_line(
            self.point(0, -4.5),
            self.point(0, 4.5),
            self.AXIS_COLOR,
            2
        )

        return VGroup(x_axis, y_axis)

    # =================================================
    # PARABOLA FUNCTIONS
    # =================================================

    def parabola(self, direction, shift=(0, 0), color=BLUE):

        a = self.A

        def get_point(t):

            if direction == "right":
                x, y = a * t**2, 2 * a * t

            elif direction == "left":
                x, y = -a * t**2, 2 * a * t

            elif direction == "up":
                x, y = 2 * a * t, a * t**2

            else:
                x, y = 2 * a * t, -a * t**2

            return self.point(
                x + shift[0],
                y + shift[1]
            )

        curve = ParametricFunction(
            lambda t: get_point(t),
            t_range=[-2.0, 2.0],
            color=color,
            stroke_width=4
        )

        return curve

    # =================================================
    # PARABOLA ELEMENTS
    # =================================================

    def parabola_elements(
        self,
        direction,
        color,
        shift=(0, 0)
    ):

        a = self.A
        sx, sy = shift

        if direction == "right":

            vertex = (sx, sy)
            focus = (sx + a, sy)
            directrix_x = sx - a

            directrix = DashedLine(
                self.point(directrix_x, -2.5),
                self.point(directrix_x, 2.5),
                color=self.YELLOW,
                dash_length=0.08
            )

            ordinate_x = sx + 2 * a

            ordinate = Line(
                self.point(ordinate_x, -2 * np.sqrt(a * 2 * a)),
                self.point(ordinate_x, 2 * np.sqrt(a * 2 * a)),
                color=self.ORANGE,
                stroke_width=3
            )

        elif direction == "left":

            vertex = (sx, sy)
            focus = (sx - a, sy)
            directrix_x = sx + a

            directrix = DashedLine(
                self.point(directrix_x, -2.5),
                self.point(directrix_x, 2.5),
                color=self.YELLOW,
                dash_length=0.08
            )

            ordinate_x = sx - 2 * a

            ordinate = Line(
                self.point(ordinate_x, -2 * np.sqrt(a * 2 * a)),
                self.point(ordinate_x, 2 * np.sqrt(a * 2 * a)),
                color=self.ORANGE,
                stroke_width=3
            )

        elif direction == "up":

            vertex = (sx, sy)
            focus = (sx, sy + a)

            directrix = DashedLine(
                self.point(-2.5, sy - a),
                self.point(2.5, sy - a),
                color=self.YELLOW,
                dash_length=0.08
            )

            ordinate_y = sy + 2 * a

            ordinate = Line(
                self.point(-2 * np.sqrt(a * 2 * a), ordinate_y),
                self.point(2 * np.sqrt(a * 2 * a), ordinate_y),
                color=self.ORANGE,
                stroke_width=3
            )

        else:

            vertex = (sx, sy)
            focus = (sx, sy - a)

            directrix = DashedLine(
                self.point(-2.5, sy + a),
                self.point(2.5, sy + a),
                color=self.YELLOW,
                dash_length=0.08
            )

            ordinate_y = sy - 2 * a

            ordinate = Line(
                self.point(-2 * np.sqrt(a * 2 * a), ordinate_y),
                self.point(2 * np.sqrt(a * 2 * a), ordinate_y),
                color=self.ORANGE,
                stroke_width=3
            )

        V = self.glow_dot(self.point(*vertex), color)
        S = self.glow_dot(self.point(*focus), self.GREEN)

        elements = VGroup(
            directrix,
            ordinate,
            V,
            S
        )

        labels = VGroup(
            MathTex("V", color=color, font_size=24)
            .next_to(V, DOWN, buff=0.08),

            MathTex("S", color=self.GREEN, font_size=24)
            .next_to(S, UP, buff=0.08),

            MathTex("D", color=self.YELLOW, font_size=22)
            .next_to(directrix, LEFT, buff=0.08)
        )

        return elements, labels

    # =================================================
    # ANIMATION TITLE
    # =================================================

    def geometry_title(self, text, color):

        title = Text(
            text,
            font_size=23,
            weight=BOLD,
            color=color
        )

        title.move_to(UP * 3.35)

        return title

    # =================================================
    # GEOMETRY TRANSITION
    # =================================================

    def show_geometry(
        self,
        name,
        geometry,
        color,
        create_objects=None
    ):

        title = self.geometry_title(name, color)

        self.play(
            FadeIn(title),
            FadeIn(geometry),
            run_time=0.1,
            lag_ratio=0
        )

        if create_objects is not None:

            self.play(
                *[
                    Create(obj)
                    for obj in create_objects
                ],
                run_time=1.1
            )

        self.wait(0.2)

        self.play(
            FadeOut(title),
            FadeOut(geometry),
            run_time=0.1,
            lag_ratio=0
        )

    # =================================================
    # FIRST PART - BASIC GEOMETRY
    # =================================================

    def first_part(self):

        geometries = [
            ("y² = 4ax", "right"),
            ("y² = -4ax", "left"),
            ("x² = 4ay", "up"),
            ("x² = -4ay", "down")
        ]

        for i, (name, direction) in enumerate(geometries):

            color = self.COLORS[i]

            curve = self.parabola(
                direction,
                color=color
            )

            elements, labels = self.parabola_elements(
                direction,
                color
            )

            geometry = VGroup(curve, elements, labels)

            self.show_geometry(
                name,
                geometry,
                color,
                [curve]
            )

        # =============================================
        # SHIFTED PARABOLA 1
        # =============================================

        color = self.ORANGE

        curve = self.parabola(
            "right",
            shift=(-0.6, -0.3),
            color=color
        )

        elements, labels = self.parabola_elements(
            "right",
            color,
            shift=(-0.6, -0.3)
        )

        geometry = VGroup(curve, elements, labels)

        self.show_geometry(
            "(y - β)² = 4a(x - α)",
            geometry,
            color,
            [curve]
        )

        # =============================================
        # SHIFTED PARABOLA 2
        # =============================================

        color = self.YELLOW

        curve = self.parabola(
            "up",
            shift=(0.3, -0.5),
            color=color
        )

        elements, labels = self.parabola_elements(
            "up",
            color,
            shift=(0.3, -0.5)
        )

        geometry = VGroup(curve, elements, labels)

        self.show_geometry(
            "(x - β)² = 4a(y - α)",
            geometry,
            color,
            [curve]
        )

    # =================================================
    # ADVANCED GEOMETRY 1
    # VARIABLE CIRCLE
    # =================================================

    def advanced_one(self):

        color = self.PINK

        fixed_circle = Circle(
            radius=0.48,
            color=self.BLUE,
            stroke_width=3
        ).move_to(self.point(-1.0, 0.65))

        fixed_line = Line(
            self.point(-3, -0.3),
            self.point(3, -0.3),
            color=self.GREEN,
            stroke_width=3
        )

        variable_circle = DashedVMobject(
            Circle(
                radius=0.35,
                color=color,
                stroke_width=3
            ),
            num_dashes=40,
            dashed_ratio=0.55
        )

        locus = self.parabola(
            "up",
            color=self.ORANGE
        )

        center = Dot(
            self.point(0, 0),
            color=color
        )

        geometry = VGroup(
            fixed_circle,
            fixed_line,
            locus,
            variable_circle,
            center
        )

        self.show_geometry(
            "Variable Circle - Parabola Locus",
            geometry,
            color,
            [fixed_circle, fixed_line, locus]
        )

    # =================================================
    # ADVANCED GEOMETRY 2
    # DOUBLE ORDINATE DIVISION
    # =================================================

    def advanced_two(self):

        color = self.GREEN

        curve = self.parabola(
            "right",
            color=self.BLUE
        )

        x = 1.1
        y = 2 * np.sqrt(self.A * x)

        ordinate = Line(
            self.point(x, -y),
            self.point(x, y),
            color=self.YELLOW,
            stroke_width=4
        )

        p1 = self.point(x, -y / 3)
        p2 = self.point(x, y / 3)

        dots = VGroup(
            self.glow_dot(p1, self.PINK),
            self.glow_dot(p2, self.ORANGE)
        )

        geometry = VGroup(
            curve,
            ordinate,
            dots
        )

        self.show_geometry(
            "Double Ordinate - Trisection Locus",
            geometry,
            color,
            [curve, ordinate]
        )

    # =================================================
    # ADVANCED GEOMETRY 3
    # SYMMETRIC TRIANGLE
    # =================================================

    def advanced_three(self):

        color = self.BLUE

        curve = self.parabola(
            "right",
            color=color
        )

        a = self.A
        t = 1.4

        P = self.point(a * t**2, 2 * a * t)
        S = self.point(a, 0)
        M = self.point(-a, 2 * a * t)

        triangle = Polygon(
            S,
            P,
            M,
            color=self.PINK,
            stroke_width=4
        )

        dots = VGroup(
            self.glow_dot(S, self.GREEN),
            self.glow_dot(P, self.YELLOW),
            self.glow_dot(M, self.ORANGE)
        )

        labels = VGroup(
            MathTex("S", font_size=25, color=self.GREEN)
            .next_to(S, DOWN),

            MathTex("P", font_size=25, color=self.YELLOW)
            .next_to(P, RIGHT),

            MathTex("M", font_size=25, color=self.ORANGE)
            .next_to(M, LEFT)
        )

        geometry = VGroup(
            curve,
            triangle,
            dots,
            labels
        )

        self.show_geometry(
            "Symmetric Triangle",
            geometry,
            color,
            [curve, triangle]
        )

    # =================================================
    # ADVANCED GEOMETRY 4
    # RIGHT ANGLE CHORD
    # =================================================

    def advanced_four(self):

        color = self.ORANGE

        curve = self.parabola(
            "right",
            color=self.BLUE
        )

        a = self.A

        t = 2
        u = -4 / t

        P = self.point(a * t**2, 2 * a * t)
        Q = self.point(a * u**2, 2 * a * u)
        O = self.point(0, 0)
        A = self.point(4 * a, 0)

        chord = Line(
            P,
            Q,
            color=self.PINK,
            stroke_width=4
        )

        triangle = VGroup(
            Line(O, P, color=self.GREEN, stroke_width=3),
            Line(O, Q, color=self.GREEN, stroke_width=3)
        )

        dots = VGroup(
            self.glow_dot(P, self.YELLOW),
            self.glow_dot(Q, self.YELLOW),
            self.glow_dot(O, self.RED),
            self.glow_dot(A, self.ORANGE)
        )

        labels = VGroup(
            MathTex("P", color=self.YELLOW).next_to(P, RIGHT),
            MathTex("Q", color=self.YELLOW).next_to(Q, LEFT),
            MathTex("O", color=self.RED).next_to(O, DOWN),
            MathTex("A(4a,0)", color=self.ORANGE).next_to(A, DOWN)
        )

        geometry = VGroup(
            curve,
            chord,
            triangle,
            dots,
            labels
        )

        self.show_geometry(
            "Right Angle Chord",
            geometry,
            color,
            [curve, chord, triangle]
        )

    # =================================================
    # ADVANCED GEOMETRY 5
    # TWO TANGENTS FROM EXTERNAL POINT
    # =================================================

    def advanced_five(self):

        color = self.YELLOW

        a = self.A

        curve = self.parabola(
            "right",
            color=self.BLUE
        )

        h = 2.0
        k = 1.9

        discriminant = k**2 - 4 * a * h

        if discriminant > 0:

            t1 = (k + np.sqrt(discriminant)) / (2 * a)
            t2 = (k - np.sqrt(discriminant)) / (2 * a)

        else:

            t1 = 1.6
            t2 = -1.6

        P = self.point(h, k)

        tangent1 = Line(
            self.point(-0.4, -0.4 * t1 + a * t1**2),
            self.point(3, 3 * t1 + a * t1**2),
            color=self.PINK,
            stroke_width=4
        )

        tangent2 = Line(
            self.point(-0.4, -0.4 * t2 + a * t2**2),
            self.point(3, 3 * t2 + a * t2**2),
            color=self.GREEN,
            stroke_width=4
        )

        point = self.glow_dot(P, self.RED, 0.075)

        labels = MathTex(
            "P(h,k)",
            color=self.RED,
            font_size=26
        ).next_to(P, UP)

        geometry = VGroup(
            curve,
            tangent1,
            tangent2,
            point,
            labels
        )

        self.show_geometry(
            "Two Tangents From External Point",
            geometry,
            color,
            [curve, tangent1, tangent2]
        )

    # =================================================
    # SECOND PART
    # =================================================

    def second_part(self):

        self.advanced_one()
        self.advanced_two()
        self.advanced_three()
        self.advanced_four()
        self.advanced_five()

    # =================================================
    # MAIN CONSTRUCTION
    # =================================================

    def construct(self):

        # Background

        self.camera.background_color = BLACK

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

            run_time=0.2
        )
        

        # First header

        header = self.make_header(False)

        self.play(
            FadeIn(header),
            run_time=0.1,
            lag_ratio=0
        )

        
        # Axes

        axes = self.create_axes()

        self.play(
            FadeIn(axes),
            run_time=0.1,
            lag_ratio=0
        )

        # First part

        self.first_part()

        # =============================================
        # TRANSITION TO SECOND PART
        # =============================================

        self.play(
            FadeOut(header),
            run_time=0.2
        )

        next_header = self.make_header(True)

        self.play(
            FadeIn(next_header),
            run_time=0.1,
            lag_ratio=0
        )

        # Advanced geometries

        self.second_part()

        self.wait(0.3)
