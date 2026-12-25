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


class MathGeometryReveal3(Scene):

    def construct(self):

        # ==============================================
        # BACKGROUND COLORS
        # ==============================================

        BG_DARK = "#050217"
        BG_CENTER = "#211275"
        BG_GLOW = "#451BA0"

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
                    radius=4.5 - i * 0.14,
                    stroke_width=0,
                    fill_color=interpolate_color(
                        BG_GLOW,
                        BG_CENTER,
                        i / 30
                    ),
                    fill_opacity=0.2
                )

                circle.move_to(ORIGIN)
                glow.add(circle)

            return VGroup(bg, glow)

  
        # ==========================================
        # ELLIPSE PARAMETERS
        # ==========================================

        a = 3
        b = 2 
        c = np.sqrt(a**2 - b**2)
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

        flower = VGroup(petals, flower_core)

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
            "#A3E428",
            "#9513C0"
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
        # ELLIPSE
        # ==========================================

        def ellipse(color):

            return axes.plot_parametric_curve(
                lambda t: np.array([
                    a*np.cos(t),
                    b*np.sin(t),
                    0
                ]),
                t_range=[0, TAU],
                color=color,
                stroke_width=5
            )

        # ==========================================
        # PARAMETRIC POINT
        # ==========================================

        def EP(t):

            return (
                a*np.cos(t),
                b*np.sin(t)
            )

        # ==========================================
        # FOCI AND VERTICES
        # ==========================================

        F1 = (-c, 0)
        F2 = (c, 0)

        A1 = (-a, 0)
        A2 = (a, 0)

        B1 = (0, -b)
        B2 = (0, b)

        # ==========================================
        # TANGENT
        # ==========================================

        def tangent(t, color=YELLOW):

            Q = EP(t)

            return clipped_line(
                Q,
                (-a*np.sin(t), b*np.cos(t)),
                color,
                5
            )

        # ==========================================
        # NORMAL
        # ==========================================

        def normal(t, color=RED):

            Q = EP(t)

            return clipped_line(
                Q,
                (b*np.cos(t), a*np.sin(t)),
                color,
                5
            )

        # ==========================================
        # AUXILIARY CIRCLE
        # ==========================================

        def auxiliary_circle(color=BLUE):

            return Circle(
                radius=a*axes.x_axis.unit_size,
                color=color,
                stroke_width=3
            ).move_to(P(0, 0))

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

            self.wait(0.4)

            self.play(
                FadeOut(complete),
                run_time=0.1
            )

        # ==========================================
        # EASY 1
        # CIRCLE GEOMETRY
        # ==========================================

        def easy1():

            R = 2.5
            r = 1.25

            g = VGroup(
                Circle(radius=R, color=EASY_COLORS[0], stroke_width=4),
                Circle(radius=r, color=BLUE, stroke_width=3),
                Circle(radius=0.65, color=GREEN, stroke_width=3),

                clipped_line((-R, 0), (1, 0), GRAY_A, 2),
                clipped_line((0, -R), (0, 1), GRAY_A, 2)
            )

            P1 = (R*np.cos(PI/4), R*np.sin(PI/4))
            P2 = (-P1[0], P1[1])

            g.add(
                segment((0, 0), P1, RED, 3),
                segment((0, 0), P2, YELLOW, 3),
                dot(*P1, RED),
                dot(*P2, YELLOW),
                dot(0, 0, WHITE),
                label(*P1, "A", UR),
                label(*P2, "B", UL),
                label(0, 0, "O", DL)
            )

            return g


        # ==========================================
        # EASY 2
        # ARCHIMEDEAN SPIRAL
        # ==========================================

        def easy2():

            spiral = ParametricFunction(
                lambda t: P(
                    0.13*t*np.cos(t),
                    0.13*t*np.sin(t)
                ),
                t_range=[0, 8*PI],
                color=EASY_COLORS[1],
                stroke_width=4
            )

            g = VGroup(spiral)

            for t in np.arange(0, 8*PI, PI/2):

                x = 0.13*t*np.cos(t)
                y = 0.13*t*np.sin(t)

                g.add(
                    dot(x, y, WHITE, 0.035)
                )

            g.add(
                dot(0, 0, YELLOW, 0.09),
                label(0, 0, "O", DL)
            )

            return g


        # ==========================================
        # EASY 3
        # ROSE CURVES
        # ==========================================

        def easy3():

            g = VGroup()

            for k, color in zip(
                [3, 4, 5],
                [RED, BLUE, GREEN]
            ):

                rose = ParametricFunction(
                    lambda t, k=k: P(
                        2.1*np.cos(k*t)*np.cos(t),
                        2.1*np.cos(k*t)*np.sin(t)
                    ),
                    t_range=[0, TAU],
                    color=color,
                    stroke_width=3
                )

                g.add(rose)

            g.add(
                dot(0, 0, WHITE, 0.07),
                label(0, 0, "O", DL)
            )

            return g


        # ==========================================
        # EASY 4
        # CARDIOID GEOMETRY
        # ==========================================

        def easy4():

            cardioid = ParametricFunction(
                lambda t: P(
                    1.25*(1+np.cos(t))*np.cos(t),
                    1.25*(1+np.cos(t))*np.sin(t)
                ),
                t_range=[0, TAU],
                color=EASY_COLORS[3],
                stroke_width=4
            )

            g = VGroup(
                cardioid,
                Circle(
                    radius=1.25,
                    color=BLUE,
                    stroke_width=2,
                    stroke_opacity=0.5
                )
            )

            g.add(
                dot(0, 0, YELLOW, 0.08)
            )

            return g


        # ==========================================
        # EASY 5
        # CYCLOID GEOMETRY
        # ==========================================

        def easy5():

            r = 0.65

            cycloid = ParametricFunction(
                lambda t: P(
                    r*(t-np.sin(t)),
                    r*(1-np.cos(t))
                ),
                t_range=[0, 4*PI],
                color=EASY_COLORS[4],
                stroke_width=4
            )

            baseline = clipped_line(
                (0, 0),
                (1, 0),
                GRAY_A,
                2
            )

            g = VGroup(
                baseline,
                cycloid
            )

            for t in [0, PI, 2*PI, 3*PI, 4*PI]:

                x = r*(t-np.sin(t))
                y = r*(1-np.cos(t))

                g.add(
                    dot(x, y, YELLOW, 0.06)
                )

            return g


        # ==========================================
        # EASY 6
        # EPICYCLOID
        # ==========================================

        def easy6():

            R = 1.0
            r = 0.5

            epicycloid = ParametricFunction(
                lambda t: P(
                    (R+r)*np.cos(t)
                    - r*np.cos(((R+r)/r)*t),

                    (R+r)*np.sin(t)
                    - r*np.sin(((R+r)/r)*t)
                ),
                t_range=[0, TAU],
                color=EASY_COLORS[5],
                stroke_width=4
            )

            base = Circle(
                radius=R,
                color=GRAY_A,
                stroke_width=2
            )

            rolling = Circle(
                radius=r,
                color=YELLOW,
                stroke_width=2
            )

            rolling.move_to(RIGHT*(R+r))

            g = VGroup(
                base,
                epicycloid,
                rolling
            )

            g.add(
                dot(0, 0, WHITE, 0.07)
            )

            return g


        # ==========================================
        # EASY 7
        # HYPOCYCLOID
        # ==========================================

        def easy7():

            R = 2.0
            r = 0.5

            hypocycloid = ParametricFunction(
                lambda t: P(
                    (R-r)*np.cos(t)
                    + r*np.cos(((R-r)/r)*t),

                    (R-r)*np.sin(t)
                    - r*np.sin(((R-r)/r)*t)
                ),
                t_range=[0, TAU],
                color=EASY_COLORS[6],
                stroke_width=4
            )

            outer = Circle(
                radius=R,
                color=GRAY_A,
                stroke_width=2
            )

            inner = Circle(
                radius=r,
                color=YELLOW,
                stroke_width=2
            )

            inner.move_to(RIGHT*(R-r))

            g = VGroup(
                outer,
                hypocycloid,
                inner,
                dot(0, 0, WHITE, 0.07)
            )

            return g


        # ==========================================
        # EASY REVEAL
        # ==========================================

        easy_graphs = [

            (
                r"\text{Circle Geometry}",
                easy1
            ),

            (
                r"\text{Archimedean Spiral}",
                easy2
            ),

            (
                r"\text{Rose Curves}",
                easy3
            ),

            (
                r"\text{Cardioid Geometry}",
                easy4
            ),

            (
                r"\text{Cycloid Geometry}",
                easy5
            ),

            (
                r"\text{Epicycloid}",
                easy6
            ),

            (
                r"\text{Hypocycloid}",
                easy7
            )
        ]

        for i, (subtitle, builder) in enumerate(easy_graphs):

            create_diagram(
                "Math Geometry | EASY",
                subtitle,
                builder(),
                EASY_COLORS[i % len(EASY_COLORS)]
            )
        # ==========================================
        # TRANSITION
        # ==========================================

        words = [
            ("Now", 46, GREEN),
            ("Ready", 50, BLUE),
            ("To Face", 57, YELLOW),
            ("Real", 65, PINK),
            ("Math Geometry", 50, RED)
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
                run_time=0.2999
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
        # LISSAJOUS CURVES
        # ==========================================

        def hard1():

            g = VGroup()

            for i, color in enumerate(HARD_COLORS[:8]):

                A = 2.0
                B = 2.0
                delta = i * PI/8

                curve = axes.plot_parametric_curve(
                    lambda t, delta=delta: np.array([
                        A*np.sin(3*t + delta),
                        B*np.sin(4*t),
                        0
                    ]),
                    t_range=[0, TAU],
                    color=color,
                    stroke_width=3
                )

                g.add(curve)

            g.add(
                dot(0, 0, WHITE, 0.07),
                label(0, 0, "O", DL)
            )

            return g


        # ==========================================
        # HARD 2
        # DELTOID AND ASTROID
        # ==========================================

        def hard2():

            g = VGroup()

            deltoid = axes.plot_parametric_curve(
                lambda t: np.array([
                    2*np.cos(t)+np.cos(2*t),
                    2*np.sin(t)-np.sin(2*t),
                    0
                ]),
                t_range=[0, TAU],
                color=HARD_COLORS[1],
                stroke_width=4
            )

            astroid = axes.plot_parametric_curve(
                lambda t: np.array([
                    2.2*np.cos(t)**3,
                    2.2*np.sin(t)**3,
                    0
                ]),
                t_range=[0, TAU],
                color=YELLOW,
                stroke_width=4
            )

            g.add(deltoid, astroid)

            for t in np.linspace(0, TAU, 12, endpoint=False):

                g.add(
                    dot(
                        2.2*np.cos(t)**3,
                        2.2*np.sin(t)**3,
                        WHITE,
                        0.035
                    )
                )

            return g


        # ==========================================
        # HARD 3
        # STEINER CHAIN
        # ==========================================

        def hard3():

            R = 2.5

            n = 8

            ratio = np.sin(PI/n)

            r = R*(1-ratio)/(1+ratio)

            d = (R+r)/2

            small_r = (R-r)/2

            g = VGroup(
                Circle(
                    radius=R*axes.x_axis.unit_size,
                    color=HARD_COLORS[2],
                    stroke_width=4
                ).move_to(P(0, 0)),

                Circle(
                    radius=r*axes.x_axis.unit_size,
                    color=YELLOW,
                    stroke_width=3
                ).move_to(P(0, 0))
            )

            for i in range(n):

                t = TAU*i/n

                x = d*np.cos(t)
                y = d*np.sin(t)

                circle = Circle(
                    radius=small_r*axes.x_axis.unit_size,
                    color=HARD_COLORS[i],
                    stroke_width=3
                ).move_to(P(x, y))

                g.add(
                    circle,
                    dot(x, y, WHITE, 0.045)
                )

            g.add(dot(0, 0, WHITE, 0.07))

            return g


        # ==========================================
        # HARD 4
        # PONCELET PORISM
        # ==========================================

        def hard4():

            n = 7

            R = 2.5

            r = R*np.cos(PI/n)

            outer = Circle(
                radius=R*axes.x_axis.unit_size,
                color=HARD_COLORS[3],
                stroke_width=4
            ).move_to(P(0, 0))

            inner = Circle(
                radius=r*axes.x_axis.unit_size,
                color=YELLOW,
                stroke_width=3
            ).move_to(P(0, 0))

            vertices = []

            for i in range(n):

                t = TAU*i/n

                vertices.append((
                    R*np.cos(t),
                    R*np.sin(t)
                ))

            g = VGroup(outer, inner)

            for i in range(n):

                A = vertices[i]
                B = vertices[(i+1) % n]

                g.add(
                    segment(
                        A, B,
                        HARD_COLORS[i],
                        4
                    ),

                    dot(
                        *A,
                        WHITE,
                        0.065
                    )
                )

            return g


        # ==========================================
        # HARD 5
        # INVERSION GEOMETRY
        # ==========================================

        def hard5():

            R = 1.5

            inversion_circle = Circle(
                radius=R*axes.x_axis.unit_size,
                color=YELLOW,
                stroke_width=3
            ).move_to(P(0, 0))

            original = Circle(
                radius=0.65*axes.x_axis.unit_size,
                color=BLUE,
                stroke_width=3
            ).move_to(P(2.0, 0.5))

            def inverted(t):

                x = 2.0+0.65*np.cos(t)
                y = 0.5+0.65*np.sin(t)

                d = x*x+y*y

                return np.array([
                    R*R*x/d,
                    R*R*y/d,
                    0
                ])

            inverse_curve = axes.plot_parametric_curve(
                inverted,
                t_range=[0, TAU],
                color=HARD_COLORS[4],
                stroke_width=4
            )

            g = VGroup(
                inversion_circle,
                original,
                inverse_curve,
                dot(0, 0, WHITE, 0.08),
                label(0, 0, "O", DL)
            )

            for t in np.linspace(0, TAU, 8, endpoint=False):

                x = 2.0+0.65*np.cos(t)
                y = 0.5+0.65*np.sin(t)

                d = x*x+y*y

                X = (x, y)
                Y = (R*R*x/d, R*R*y/d)

                g.add(
                    segment(X, Y, GRAY_A, 1.5),
                    dot(*Y, YELLOW, 0.04)
                )

            return g


        # ==========================================
        # HARD 6
        # SIERPINSKI FRACTAL GEOMETRY
        # ==========================================

        def hard6():

            g = VGroup()

            A = np.array([-3.0, -2.2])
            B = np.array([3.0, -2.2])
            C = np.array([0.0, 3.0])

            def add_triangle(A, B, C, depth):

                if depth == 0:

                    triangle = Polygon(
                        P(*A),
                        P(*B),
                        P(*C),
                        stroke_color=HARD_COLORS[5],
                        stroke_width=1.5,
                        fill_color=HARD_COLORS[5],
                        fill_opacity=0.12
                    )

                    g.add(triangle)

                    return

                AB = (A+B)/2
                BC = (B+C)/2
                CA = (C+A)/2

                add_triangle(A, AB, CA, depth-1)
                add_triangle(AB, B, BC, depth-1)
                add_triangle(CA, BC, C, depth-1)

            add_triangle(A, B, C, 4)

            return g


        # ==========================================
        # HARD 7
        # CAUSTIC CURVES
        # ==========================================

        def hard7():

            g = VGroup()

            R = 1.0

            # Nephroid: parallel-ray caustic
            nephroid = axes.plot_parametric_curve(
                lambda t: np.array([
                    R*(3*np.cos(t)-np.cos(3*t)),
                    R*(3*np.sin(t)-np.sin(3*t)),
                    0
                ]),
                t_range=[0, TAU],
                color=HARD_COLORS[6],
                stroke_width=4
            )

            # Secondary caustic pattern
            inner_curve = axes.plot_parametric_curve(
                lambda t: np.array([
                    1.2*np.cos(t)**3,
                    1.2*np.sin(t)**3,
                    0
                ]),
                t_range=[0, TAU],
                color=YELLOW,
                stroke_width=3
            )

            g.add(
                Circle(
                    radius=R*axes.x_axis.unit_size,
                    color=GRAY_A,
                    stroke_width=2
                ).move_to(P(0, 0)),

                nephroid,
                inner_curve
            )

            for t in np.linspace(0, TAU, 16, endpoint=False):

                x = R*np.cos(t)
                y = R*np.sin(t)

                g.add(
                    segment(
                        (x, y),
                        (
                            1.5*np.cos(t),
                            1.5*np.sin(t)
                        ),
                        BLUE,
                        1
                    )
                )

            return g


        # ==========================================
        # HARD 8
        # CONIC INTERSECTIONS
        # ==========================================

        def hard8():

            g = VGroup()

            # Ellipse
            ellipse_curve = axes.plot_parametric_curve(
                lambda t: np.array([
                    2.5*np.cos(t),
                    1.5*np.sin(t),
                    0
                ]),
                t_range=[0, TAU],
                color=HARD_COLORS[7],
                stroke_width=4
            )

            # Hyperbola
            hyperbola1 = axes.plot_parametric_curve(
                lambda t: np.array([
                    1.2*np.cosh(t),
                    0.8*np.sinh(t),
                    0
                ]),
                t_range=[-1.6, 1.6],
                color=RED,
                stroke_width=3
            )

            hyperbola2 = axes.plot_parametric_curve(
                lambda t: np.array([
                    -1.2*np.cosh(t),
                    0.8*np.sinh(t),
                    0
                ]),
                t_range=[-1.6, 1.6],
                color=BLUE,
                stroke_width=3
            )

            # Parabola
            parabola = axes.plot_parametric_curve(
                lambda t: np.array([
                    t,
                    0.35*t*t-1,
                    0
                ]),
                t_range=[-2.5, 2.5],
                color=GREEN,
                stroke_width=3
            )

            g.add(
                ellipse_curve,
                hyperbola1,
                hyperbola2,
                parabola
            )

            return g


        # ==========================================
        # HARD 9
        # CLIFFORD CIRCLE PATTERN
        # ==========================================

        def hard9():

            g = VGroup()

            radius = 0.85

            # Horizontal circle families
            for i in range(-2, 3):

                for j in range(-2, 3):

                    x = i*1.15
                    y = j*1.15

                    color = HARD_COLORS[
                        (i+j+8) % len(HARD_COLORS)
                    ]

                    circle = Circle(
                        radius=radius*axes.x_axis.unit_size,
                        color=color,
                        stroke_width=2.5
                    ).move_to(P(x, y))

                    g.add(circle)

            # Central highlighted circles
            for t in np.linspace(0, TAU, 12, endpoint=False):

                x = 1.15*np.cos(t)
                y = 1.15*np.sin(t)

                g.add(
                    dot(x, y, WHITE, 0.05)
                )

            return g


        # ==========================================
        # HARD 10
        # HYPOTROCHOID SUPERPOSITION
        # ==========================================

        def hard10():

            g = VGroup()

            R = 2.0
            r = 0.5

            d_values = [0.3, 0.7, 1.0, 1.3]

            for i, d in enumerate(d_values):

                curve = axes.plot_parametric_curve(
                    lambda t, d=d: np.array([
                        (R-r)*np.cos(t)
                        + d*np.cos(((R-r)/r)*t),

                        (R-r)*np.sin(t)
                        - d*np.sin(((R-r)/r)*t),

                        0
                    ]),
                    t_range=[0, 2*TAU],
                    color=HARD_COLORS[i],
                    stroke_width=3
                )

                g.add(curve)

            g.add(
                dot(0, 0, WHITE, 0.07),
                label(0, 0, "O", DL)
            )

            return g


        # ==========================================
        # HARD REVEAL
        # ==========================================

        hard_graphs = [

            (
                r"\text{Lissajous Curves}",
                hard1
            ),

            (
                r"\text{Deltoid and Astroid}",
                hard2
            ),

            (
                r"\text{Steiner Chain}",
                hard3
            ),

            (
                r"\text{Poncelet Porism}",
                hard4
            ),

            (
                r"\text{Inversion Geometry}",
                hard5
            ),

            (
                r"\text{Sierpinski Fractal}",
                hard6
            ),

            (
                r"\text{Caustic Curves}",
                hard7
            ),

            (
                r"\text{Conic Intersections}",
                hard8
            ),

            (
                r"\text{Clifford Circle Pattern}",
                hard9
            ),

            (
                r"\text{Hypotrochoid Superposition}",
                hard10
            )

        ]

        for i, (subtitle, builder) in enumerate(hard_graphs):

            create_diagram(
                "Real Math Geometry",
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