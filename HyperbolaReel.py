from manim import *
import numpy as np

# ==========================================
# CONFIGURATION
# ==========================================

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 8
config.frame_height = 14.222
config.frame_rate = 30
config.renderer = "cairo"


class HyperbolaGeometryReveal(Scene):

    def construct(self):

        self.camera.background_color = BLACK

        # ==========================================
        # HYPERBOLA PARAMETERS
        # ==========================================

        a = 3
        b = 2
        c = np.sqrt(a**2 + b**2)
        e = c/a

        # ==========================================
        # LOGO FLOWER
        # ==========================================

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
                    0.31*np.cos(angle),
                    0.31*np.sin(angle),
                    0
                ])
            )

            petal.rotate(angle - PI/2)

            petals.add(petal)

        flower_core = Circle(
            radius=0.09,
            stroke_width=0,
            fill_color=YELLOW,
            fill_opacity=1
        ).move_to(flower_center)

        brand = Text(
            "MATH-SPHARE",
            font="Arial",
            font_size=14,
            weight=BOLD,
            color=WHITE
        )

        brand.next_to(petals, DOWN, buff=0.22)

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

        # ==========================================
        # COLORS
        # ==========================================

        EASY_COLORS = [
            "#D625B6",
            "#29CA29",
            "#2892EE",
            "#F3A324",
            "#E72D49",
            "#A3E428"
        ]

        HARD_COLORS = [
            RED,
            YELLOW,
            GREEN,
            BLUE,
            PURPLE,
            ORANGE,
            "#19CADE",
            "#C5247A",
            "#8DC91E",
            "#C05B13"
        ]

        # ==========================================
        # AXES
        # ==========================================

        axes = Axes(
            x_range=[-5, 5, 2],
            y_range=[-5, 5, 2],
            x_length=6.3,
            y_length=6.3,
            axis_config={
                "color": GRAY_A,
                "stroke_width": 2,
                "include_numbers": False
            },
            tips=False
        )

        axes.move_to(DOWN * 1.35)

        x_labels = axes.x_axis.add_labels({
            -4: MathTex("-4", font_size=22),
            -2: MathTex("-2", font_size=22),
            0: MathTex("0", font_size=22),
            2: MathTex("2", font_size=22),
            4: MathTex("4", font_size=22)
        })

        y_labels = axes.y_axis.add_labels({
            -4: MathTex("-4", font_size=22),
            -2: MathTex("-2", font_size=22),
            2: MathTex("2", font_size=22),
            4: MathTex("4", font_size=22)
        })

        axes_group = VGroup(
            axes,
            x_labels,
            y_labels
        )

        self.add(axes_group)

        # ==========================================
        # COORDINATE HELPERS
        # ==========================================

        def P(x, y):
            return axes.c2p(x, y)

        # ==========================================
        # CLIPPED LINE
        # ==========================================

        def clipped_line(
            point_xy,
            direction,
            color=WHITE,
            width=4
        ):

            x0, y0 = point_xy
            dx, dy = direction

            xmin, xmax = -4.6, 4.6
            ymin, ymax = -4.6, 4.6

            intersections = []

            if abs(dx) > 1e-8:

                for x in [xmin, xmax]:

                    s = (x-x0)/dx
                    y = y0+s*dy

                    if ymin <= y <= ymax:
                        intersections.append((x, y))

            if abs(dy) > 1e-8:

                for y in [ymin, ymax]:

                    s = (y-y0)/dy
                    x = x0+s*dx

                    if xmin <= x <= xmax:
                        intersections.append((x, y))

            unique = []

            for point in intersections:

                if not any(
                    np.linalg.norm(
                        np.array(point)-np.array(old)
                    ) < 1e-7
                    for old in unique
                ):
                    unique.append(point)

            if len(unique) < 2:
                return VGroup()

            unique.sort(
                key=lambda q:
                (q[0]-x0)*dx + (q[1]-y0)*dy
            )

            return Line(
                P(*unique[0]),
                P(*unique[-1]),
                color=color,
                stroke_width=width
            )

        # ==========================================
        # SEGMENTS
        # ==========================================

        def segment(A, B, color=WHITE, width=4):

            return Line(
                P(*A),
                P(*B),
                color=color,
                stroke_width=width
            )

        # ==========================================
        # DOTS
        # ==========================================

        def dot(x, y, color=WHITE, radius=0.065):

            return Dot(
                P(x, y),
                color=color,
                radius=radius
            )

        # ==========================================
        # LABELS
        # ==========================================

        def label(x, y, name, direction=UR):

            d = dot(x, y)

            t = MathTex(
                name,
                font_size=25,
                color=WHITE
            )

            t.next_to(
                d,
                direction,
                buff=0.12
            )

            return VGroup(d, t)

        # ==========================================
        # HYPERBOLA BRANCHES
        # ==========================================

        def branch(sign=1, color=WHITE):

            return axes.plot_parametric_curve(
                lambda t: np.array([
                    sign*a*np.cosh(t),
                    b*np.sinh(t),
                    0
                ]),
                t_range=[-1.0, 1.0],
                color=color,
                stroke_width=5
            )

        def hyperbola(color):

            return VGroup(
                branch(1, color),
                branch(-1, color)
            )

        # ==========================================
        # PARAMETRIC POINT
        # ==========================================

        def HP(t, sign=1):

            return (
                sign*a*np.cosh(t),
                b*np.sinh(t)
            )

        # ==========================================
        # FOCI AND VERTICES
        # ==========================================

        F1 = (-c, 0)
        F2 = (c, 0)

        A1 = (-a, 0)
        A2 = (a, 0)

        # ==========================================
        # ASYMPTOTES
        # ==========================================

        def asymptotes(color=GRAY_B):

            return VGroup(
                clipped_line(
                    (0, 0),
                    (1, b/a),
                    color,
                    3
                ),

                clipped_line(
                    (0, 0),
                    (1, -b/a),
                    color,
                    3
                )
            )

        # ==========================================
        # TANGENT
        # ==========================================

        def tangent(t, sign=1, color=YELLOW):

            Q = HP(t, sign)

            direction = (
                sign*a*np.cosh(t)*np.sinh(t),
                b*np.cosh(t)**2
            )

            return clipped_line(
                Q,
                direction,
                color,
                5
            )

        # ==========================================
        # NORMAL
        # ==========================================

        def normal(t, sign=1, color=RED):

            Q = HP(t, sign)

            direction = (
                b*np.cosh(t)**2,
                -sign*a*np.cosh(t)*np.sinh(t)
            )

            return clipped_line(
                Q,
                direction,
                color,
                5
            )

        # ==========================================
        # TITLE SYSTEM
        # ==========================================

        def create_diagram(
            title,
            subtitle,
            diagram,
            color
        ):

            heading = Text(
                title,
                font_size=37,
                weight=BOLD,
                color=color
            )

            heading.move_to(UP*3.65)

            eq = MathTex(
                subtitle,
                font_size=34,
                color=WHITE
            )

            if eq.width > 6.1:
                eq.scale_to_fit_width(6.1)

            eq.next_to(
                heading,
                DOWN,
                buff=0.45
            )

            complete = VGroup(
                heading,
                eq,
                diagram
            )

            self.play(
                FadeIn(complete),
                run_time=0.1
            )

            self.wait(0.5)

            self.play(
                FadeOut(complete),
                run_time=0.1
            )

        # ==========================================
        # EASY 1
        # CENTRE, FOCI AND VERTICES
        # ==========================================

        def easy1():

            return VGroup(
                hyperbola(EASY_COLORS[0]),

                asymptotes(GRAY_B),

                segment(F1, F2, RED, 4),

                label(0, 0, "O", DL),
                label(*F1, "F_1", DL),
                label(*F2, "F_2", DR),

                label(*A1, "A_1", DL),
                label(*A2, "A_2", DR)
            )

        # ==========================================
        # EASY 2
        # TANGENT AND NORMAL
        # ==========================================

        def easy2():

            t = 0.45

            Q = HP(t)

            return VGroup(
                hyperbola(EASY_COLORS[1]),

                asymptotes(),

                tangent(t, 1, YELLOW),
                normal(t, 1, RED),

                segment(F2, Q, BLUE, 3),

                label(*Q, "P", UR),
                label(*F2, "F_2", DL),
                label(0, 0, "O", DL)
            )

        # ==========================================
        # EASY 3
        # FOCAL DISTANCE DIFFERENCE
        # ==========================================

        def easy3():

            t = 0.55

            Q = HP(t)

            return VGroup(
                hyperbola(EASY_COLORS[2]),

                segment(F1, Q, RED, 5),
                segment(F2, Q, BLUE, 5),

                label(*F1, "F_1", DL),
                label(*F2, "F_2", DR),
                label(*Q, "P", UR),
                label(0, 0, "O", DL)
            )

        # ==========================================
        # EASY 4
        # CHORD OF CONTACT / POLAR
        # ==========================================

        def easy4():

            # External point (0,4)
            # Polar: -y/b² = 1
            # Therefore y = -4

            h, k = 0, 4

            return VGroup(
                hyperbola(EASY_COLORS[3]),

                asymptotes(),

                clipped_line(
                    (0, -b*b/k),
                    (1, 0),
                    YELLOW,
                    5
                ),

                label(h, k, "P", UR),
                label(0, 0, "O", DL)
            )

        # ==========================================
        # EASY 5
        # RECTANGULAR HYPERBOLA CONDITION
        # ==========================================

        def easy5():

            # For rectangular hyperbola:
            # a = b
            #
            # Here show the asymptotes
            # and their angle.

            return VGroup(
                hyperbola(EASY_COLORS[4]),

                asymptotes(BLUE),

                Angle(
                    Line(P(0, 0), P(2, 0)),
                    Line(P(0, 0), P(2, 4/3)),
                    radius=0.55,
                    color=YELLOW
                ),

                label(0, 0, "O", DL)
            )

        # ==========================================
        # EASY 6
        # LATUS RECTUM
        # ==========================================

        def easy6():

            return VGroup(
                hyperbola(EASY_COLORS[5]),

                asymptotes(),

                segment(
                    (c, -b*b/a),
                    (c, b*b/a),
                    RED,
                    6
                ),

                segment(
                    (-c, -b*b/a),
                    (-c, b*b/a),
                    BLUE,
                    6
                ),

                label(*F1, "F_1", DL),
                label(*F2, "F_2", DR),

                label(0, 0, "O", DL)
            )

        # ==========================================
        # EASY REVEAL
        # ==========================================

        easy_graphs = [

            (
                r"\text{Centre, Foci and Vertices}",
                easy1
            ),

            (
                r"\text{Tangent and Normal}",
                easy2
            ),

            (
                r"\text{Focal Radii}",
                easy3
            ),

            (
                r"\text{Polar of a Point}",
                easy4
            ),

            (
                r"\text{Asymptotes}",
                easy5
            ),

            (
                r"\text{Latus Rectum}",
                easy6
            )
        ]

        for i, (subtitle, builder) in enumerate(easy_graphs):

            create_diagram(
                "Hyperbola Geometry | EASY",
                subtitle,
                builder(),
                EASY_COLORS[i]
            )

        # ==========================================
        # TRANSITION
        # ==========================================

        words = [
            ("Now", 46, GREEN),
            ("Ready", 50, BLUE),
            ("To Face", 57, YELLOW),
            ("Real", 65, PINK),
            ("Hyperbola Geometry", 48, RED)
        ]

        self.play(
            FadeOut(axes_group),
            run_time=0.1
        )

        for word, size, color in words:

            t = Text(
                word,
                font_size=size,
                weight=BOLD,
                color=color
            )

            self.play(
                FadeIn(t),
                run_time=0.3
            )

            self.play(
                FadeOut(t),
                run_time=0.1
            )

        self.play(
            FadeIn(axes_group),
            run_time=0.1
        )

        # ==========================================
        # HARD 1
        # PAIR OF TANGENTS
        # ==========================================

        def hard1():

            # External point (0,4)
            # Tangency condition:
            # -2 tanh(t) = 1
            #
            # Two tangents are symmetric.

            t = np.arctanh(-0.5)

            g = VGroup(
                hyperbola(HARD_COLORS[0]),

                tangent(t, 1, YELLOW),
                tangent(t, -1, BLUE),

                label(0, 4, "P", UR),
                label(*HP(t, 1), "Q", DR),
                label(*HP(t, -1), "R", DL)
            )

            return g

        # ==========================================
        # HARD 2
        # POLAR EQUATION
        # ==========================================

        def hard2():

            h = 0
            k = 4

            # Polar:
            # hx/a² - ky/b² = 1

            # Here y = -1

            return VGroup(
                hyperbola(HARD_COLORS[1]),

                clipped_line(
                    (0, -b*b/k),
                    (1, 0),
                    YELLOW,
                    5
                ),

                label(0, 4, "P", UR),
                label(0, 0, "O", DL)
            )

        # ==========================================
        # HARD 3
        # NORMAL PROPERTY
        # ==========================================

        def hard3():

            t = 0.5

            Q = HP(t)

            return VGroup(
                hyperbola(HARD_COLORS[2]),

                asymptotes(),

                normal(t, 1, RED),

                tangent(t, 1, YELLOW),

                segment(F2, Q, BLUE, 3),

                label(*Q, "P", UR),
                label(*F2, "F_2", DR)
            )

        # ==========================================
        # HARD 4
        # DIRECTRICES
        # ==========================================

        def hard4():

            directrix = a/e

            return VGroup(
                hyperbola(HARD_COLORS[3]),

                asymptotes(),

                clipped_line(
                    (directrix, 0),
                    (0, 1),
                    YELLOW,
                    4
                ),

                clipped_line(
                    (-directrix, 0),
                    (0, 1),
                    BLUE,
                    4
                ),

                segment((0, 0), F2, RED, 3),

                label(*F1, "F_1", DL),
                label(*F2, "F_2", DR),

                label(directrix, 0, "D_1", UR),
                label(-directrix, 0, "D_2", UL)
            )

        # ==========================================
        # HARD 5
        # CONJUGATE HYPERBOLA
        # ==========================================

        def hard5():

            # Original:
            # x²/a² - y²/b² = 1
            #
            # Conjugate:
            # y²/b² - x²/a² = 1

            conjugate = axes.plot_parametric_curve(
                lambda t: np.array([
                    a*np.sinh(t),
                    b*np.cosh(t),
                    0
                ]),
                t_range=[-1.0, 1.0],
                color=BLUE,
                stroke_width=4
            )

            conjugate_left = axes.plot_parametric_curve(
                lambda t: np.array([
                    a*np.sinh(t),
                    -b*np.cosh(t),
                    0
                ]),
                t_range=[-1.0, 1.0],
                color=BLUE,
                stroke_width=4
            )

            return VGroup(
                hyperbola(HARD_COLORS[4]),

                conjugate,
                conjugate_left,

                asymptotes(YELLOW),

                label(0, 0, "O", DL)
            )

        # ==========================================
        # HARD 6
        # MIDPOINT LOCUS OF PARALLEL CHORDS
        # ==========================================

        def hard6():

            g = VGroup()

            m = 0.5

            offsets = [
                -1.2, -0.8, -0.4,
                 0.4,  0.8,  1.2
            ]

            colors = [
                RED, YELLOW, GREEN,
                BLUE, ORANGE, PINK
            ]

            # Chords of hyperbola:
            # y = mx + k
            #
            # Midpoint locus:
            # y = (b²/a²m)x

            for i, k in enumerate(offsets):

                # b²/a²*x² - (mx+k)² = b²
                #
                # Solve:
                # A*x² + B*x + C = 0

                A = b*b/a**2 - m*m
                B = -2*m*k
                C = -k*k - b*b

                roots = np.roots([A, B, C])

                roots = np.sort(
                    np.real_if_close(roots)
                )

                if np.iscomplexobj(roots):
                    continue

                x1 = float(roots[0])
                x2 = float(roots[1])

                Q = (x1, m*x1+k)
                R = (x2, m*x2+k)

                M = (
                    (Q[0]+R[0])/2,
                    (Q[1]+R[1])/2
                )

                g.add(
                    segment(Q, R, colors[i], 4),
                    dot(*M, WHITE)
                )

            diameter_slope = b*b/(a*a*m)

            g.add(
                hyperbola(HARD_COLORS[5]),

                clipped_line(
                    (0, 0),
                    (1, diameter_slope),
                    YELLOW,
                    5
                )
            )

            return g

        # ==========================================
        # HARD 7
        # RECTANGULAR HYPERBOLA
        # ==========================================

        def hard7():

            # Rectangular hyperbola:
            # a = b
            #
            # Its asymptotes are perpendicular.

            rectangular = axes.plot_parametric_curve(
                lambda t: np.array([
                    2*np.cosh(t),
                    2*np.sinh(t),
                    0
                ]),
                t_range=[-1.0, 1.0],
                color=RED,
                stroke_width=5
            )

            rectangular_left = axes.plot_parametric_curve(
                lambda t: np.array([
                    -2*np.cosh(t),
                    2*np.sinh(t),
                    0
                ]),
                t_range=[-1.0, 1.0],
                color=RED,
                stroke_width=5
            )

            return VGroup(
                hyperbola(HARD_COLORS[6]),

                rectangular,
                rectangular_left,

                asymptotes(YELLOW),

                label(0, 0, "O", DL)
            )

        # ==========================================
        # HARD 8
        # FOCAL PROPERTY
        # ==========================================

        def hard8():

            t = 0.55

            Q = HP(t)

            return VGroup(
                hyperbola(HARD_COLORS[7]),

                segment(F1, Q, RED, 5),
                segment(F2, Q, BLUE, 5),

                label(*F1, "F_1", DL),
                label(*F2, "F_2", DR),
                label(*Q, "P", UR)
            )

        # ==========================================
        # HARD 9
        # ASYMPTOTIC BEHAVIOUR
        # ==========================================

        def hard9():

            return VGroup(
                hyperbola(HARD_COLORS[8]),

                asymptotes(YELLOW),

                dot(0, 0, WHITE),

                label(0, 0, "O", DL)
            )

        # ==========================================
        # HARD 10
        # FOCAL DISTANCE DIFFERENCE
        # ==========================================

        def hard10():

            t = 0.65

            Q = HP(t)

            return VGroup(
                hyperbola(HARD_COLORS[9]),

                segment(F1, Q, RED, 5),
                segment(F2, Q, BLUE, 5),

                label(*F1, "F_1", DL),
                label(*F2, "F_2", DR),
                label(*Q, "P", UR),

                label(0, 0, "O", DL)
            )

        # ==========================================
        # HARD REVEAL
        # ==========================================

        hard_graphs = [

            (
                r"\text{Pair of Tangents}",
                hard1
            ),

            (
                r"\text{Polar Equation}",
                hard2
            ),

            (
                r"\text{Normal and Its Property}",
                hard3
            ),

            (
                r"\text{Directrices}",
                hard4
            ),

            (
                r"\text{Conjugate Hyperbola}",
                hard5
            ),

            (
                r"\text{Midpoint Locus}",
                hard6
            ),

            (
                r"\text{Rectangular Hyperbola}",
                hard7
            ),

            (
                r"\text{Focal Property}",
                hard8
            ),

            (
                r"\text{Asymptotic Behaviour}",
                hard9
            ),

            (
                r"\text{Focal Distance Property}",
                hard10
            )
        ]

        for i, (subtitle, builder) in enumerate(hard_graphs):

            create_diagram(
                "Real Hyperbola Geometry",
                subtitle,
                builder(),
                HARD_COLORS[i]
            )

        # ==========================================
        # ENDING
        # ==========================================

        self.play(
            FadeOut(axes_group),
            run_time=0.1
        )

        self.wait(0.3)