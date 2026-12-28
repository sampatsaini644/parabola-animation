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


class EllipseGeometryReveal1(Scene):

    def construct(self):

        self.camera.background_color = BLACK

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

            g = VGroup(
                ellipse(EASY_COLORS[0]),

                clipped_line(
                    (-4.5, 0),
                    (1, 0),
                    GRAY_A,
                    2
                ),

                clipped_line(
                    (0, -3.5),
                    (0, 1),
                    GRAY_A,
                    2
                ),

                segment(F1, F2, RED, 4),

                label(0, 0, "O", DL),
                label(*F1, "F_1", DL),
                label(*F2, "F_2", DR),

                label(*A1, "A", DL),
                label(*A2, "A'", DR),

                label(*B1, "B", DL),
                label(*B2, "B'", UL)
            )

            return g

        # ==========================================
        # EASY 2
        # TANGENT AND NORMAL
        # ==========================================

        def easy2():

            t = PI/4
            Q = EP(t)

            return VGroup(
                ellipse(EASY_COLORS[1]),

                tangent(t, YELLOW),
                normal(t, RED),

                segment(F1, Q, BLUE, 3),
                segment(F2, Q, GREEN, 3),

                label(*Q, "P", UR),
                label(*F1, "F_1", DL),
                label(*F2, "F_2", DR),
                label(0, 0, "O", DL)
            )

        # ==========================================
        # EASY 3
        # FOCAL RADII
        # ==========================================

        def easy3():

            t = PI/3

            Q = EP(t)

            return VGroup(
                ellipse(EASY_COLORS[2]),

                segment(F1, Q, RED, 5),
                segment(F2, Q, BLUE, 5),

                label(*F1, "F_1", DL),
                label(*F2, "F_2", DR),
                label(*Q, "P", UR),
                label(0, 0, "O", DL)
            )

        # ==========================================
        # EASY 4
        # CHORD OF CONTACT
        # ==========================================

        def easy4():

            g = VGroup()

            external = (4, 1)

            h, k = external

            # Tangency condition:
            # h*cos(t)/a + k*sin(t)/b = 1

            ts = np.linspace(0, TAU, 2000)

            values = (
                h*np.cos(ts)/a +
                k*np.sin(ts)/b - 1
            )

            roots = []

            for i in range(len(ts)-1):

                if values[i]*values[i+1] < 0:

                    lo = ts[i]
                    hi = ts[i+1]

                    for _ in range(35):

                        mid = (lo+hi)/2

                        fmid = (
                            h*np.cos(mid)/a +
                            k*np.sin(mid)/b - 1
                        )

                        if values[i]*fmid <= 0:
                            hi = mid
                        else:
                            lo = mid

                    roots.append((lo+hi)/2)

            T1, T2 = roots[:2]

            Q = EP(T1)
            R = EP(T2)

            g.add(
                ellipse(EASY_COLORS[3]),

                tangent(T1, YELLOW),
                tangent(T2, GREEN),

                segment(Q, R, RED, 5),

                # Polar / chord of contact:
                # hx/a² + ky/b² = 1

                clipped_line(
                    (
                        h*a*a/(h*h*a*a/(a*a) + k*k*b*b/(b*b)),
                        0
                    ),
                    (0, 1),
                    BLUE,
                    2
                ),

                label(*external, "P", UR),
                label(*Q, "Q", UL),
                label(*R, "R", DR)
            )

            # Correct polar line drawn explicitly.

            g.add(
                clipped_line(
                    (a*a/h, 0),
                    (-k*a*a/(h*b*b), 1),
                    BLUE,
                    4
                )
            )

            return g

        # ==========================================
        # EASY 5
        # AUXILIARY CIRCLE
        # ==========================================

        def easy5():

            t = PI/4

            Q = EP(t)

            H = (
                a*np.cos(t),
                a*np.sin(t)
            )

            return VGroup(
                ellipse(EASY_COLORS[4]),

                auxiliary_circle(BLUE),

                segment((0, 0), Q, GREEN, 3),

                segment(
                    H,
                    Q,
                    YELLOW,
                    4
                ),

                segment(
                    (H[0], 0),
                    H,
                    RED,
                    3
                ),

                dot(*Q, WHITE),
                dot(*H, YELLOW),

                label(0, 0, "O", DL),
                label(*Q, "P", UR),
                label(*H, "Q", UR)
            )

        # ==========================================
        # EASY 6
        # LATUS RECTUM
        # ==========================================

        def easy6():

            g = VGroup(
                ellipse(EASY_COLORS[5]),

                clipped_line(
                    F2,
                    (0, 1),
                    YELLOW,
                    4
                ),

                clipped_line(
                    F1,
                    (0, 1),
                    GREEN,
                    4
                ),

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

            return g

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
                r"\text{Chord of Contact}",
                easy4
            ),

            (
                r"\text{Auxiliary Circle}",
                easy5
            ),

            (
                r"\text{Latus Rectum}",
                easy6
            )
        ]

        for i, (subtitle, builder) in enumerate(easy_graphs):

            create_diagram(
                "Ellipse Geometry | EASY",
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
            ("Ellipse Geometry", 50, RED)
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

            g = VGroup()

            h = 4
            k = 0

            ts = np.linspace(0, TAU, 3000)

            values = (
                h*np.cos(ts)/a +
                k*np.sin(ts)/b - 1
            )

            roots = []

            for i in range(len(ts)-1):

                if values[i]*values[i+1] < 0:

                    lo = ts[i]
                    hi = ts[i+1]

                    for _ in range(30):

                        mid = (lo+hi)/2

                        f = h*np.cos(mid)/a - 1

                        if f*values[i] > 0:
                            lo = mid
                        else:
                            hi = mid

                    roots.append((lo+hi)/2)

            for t in roots[:2]:
                g.add(tangent(t, YELLOW))

            Q = EP(roots[0])
            R = EP(roots[1])

            g.add(
                ellipse(HARD_COLORS[0]),
                segment(Q, R, RED, 5),
                label(h, k, "P", UR),
                label(*Q, "Q", UL),
                label(*R, "R", DL)
            )

            return g

        # ==========================================
        # HARD 2
        # CHORD OF CONTACT
        # ==========================================

        def hard2():

            g = VGroup()

            h = 4
            k = 1

            # Polar equation:
            # hx/a² + ky/b² = 1

            direction = (
                -k*a*a/(h*b*b),
                1
            )

            point = (a*a/h, 0)

            g.add(
                ellipse(HARD_COLORS[1]),

                clipped_line(
                    point,
                    direction,
                    YELLOW,
                    5
                ),

                label(h, k, "P", UR),
                label(0, 0, "O", DL)
            )

            return g

        # ==========================================
        # HARD 3
        # NORMAL AND ITS PROPERTY
        # ==========================================

        def hard3():

            t = PI/3

            Q = EP(t)

            return VGroup(
                ellipse(HARD_COLORS[2]),

                normal(t, RED),

                tangent(t, YELLOW),

                segment(F1, Q, BLUE, 3),
                segment(F2, Q, GREEN, 3),

                label(*Q, "P", UR),
                label(*F1, "F_1", DL),
                label(*F2, "F_2", DR)
            )

        # ==========================================
        # HARD 4
        # DIRECTOR CIRCLE
        # ==========================================

        def hard4():

            director = Circle(
                radius=np.sqrt(a*a+b*b) *
                axes.x_axis.unit_size,
                color=YELLOW,
                stroke_width=4
            ).move_to(P(0, 0))

            g = VGroup(
                ellipse(HARD_COLORS[3]),
                director,
                label(0, 0, "O", DL)
            )

            # Two perpendicular tangents.

            t1 = PI/4
            t2 = t1 + PI/2

            g.add(
                tangent(t1, RED),
                tangent(t2, BLUE)
            )

            return g

        # ==========================================
        # HARD 5
        # CONJUGATE DIAMETERS
        # ==========================================

        def hard5():

            t = PI/4

            P1 = EP(t)
            P2 = EP(t+PI/2)

            return VGroup(
                ellipse(HARD_COLORS[4]),

                segment(
                    (-P1[0], -P1[1]),
                    P1,
                    RED,
                    5
                ),

                segment(
                    (-P2[0], -P2[1]),
                    P2,
                    BLUE,
                    5
                ),

                tangent(t, YELLOW),

                label(*P1, "P", UR),
                label(*P2, "Q", UL),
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

            for i, k in enumerate(offsets):

                # Line y = mx + k
                # Solve ellipse intersection.

                A = b*b/a**2 + m*m
                B = 2*m*k
                C = k*k - b*b

                roots = np.roots([A, B, C])

                xs = sorted(np.real_if_close(roots))

                if np.iscomplexobj(xs):
                    continue

                x1 = float(xs[0])
                x2 = float(xs[1])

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

            # Midpoint locus diameter:
            # y = -(b²/a²m)x

            diameter_slope = -b*b/(a*a*m)

            g.add(
                ellipse(HARD_COLORS[5]),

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
        # FOCAL CHORD
        # ==========================================

        def hard7():

            t = 0

            P1 = EP(t)
            P2 = EP(PI)

            return VGroup(
                ellipse(HARD_COLORS[6]),

                segment(P1, P2, RED, 6),

                segment(F1, F2, YELLOW, 3),

                label(*P1, "A", UR),
                label(*P2, "B", UL),

                label(*F1, "F_1", DL),
                label(*F2, "F_2", DR)
            )

        # ==========================================
        # HARD 8
        # REFLECTION PROPERTY
        # ==========================================

        def hard8():

            t = PI/3

            Q = EP(t)

            # Incoming ray from right focus.
            # Reflected ray is parallel to major axis.

            return VGroup(
                ellipse(HARD_COLORS[7]),

                segment(F2, Q, RED, 5),

                clipped_line(
                    Q,
                    (1, 0),
                    YELLOW,
                    5
                ),

                normal(t, GREEN),

                tangent(t, BLUE),

                label(*F2, "F_2", DR),
                label(*Q, "P", UR)
            )

        # ==========================================
        # HARD 9
        # EVOLUTE OF ELLIPSE
        # ==========================================

        def hard9():

            g = VGroup(
                ellipse(HARD_COLORS[8])
            )

            evolute = axes.plot_parametric_curve(
                lambda t: np.array([
                    (a*a-b*b)/a * np.cos(t)**3,
                    (b*b-a*a)/b * np.sin(t)**3,
                    0
                ]),
                t_range=[0, TAU],
                color=YELLOW,
                stroke_width=5
            )

            g.add(evolute)

            for t in np.linspace(0, TAU, 8)[:-1]:

                Q = EP(t)

                Cx = (
                    (a*a-b*b)/a *
                    np.cos(t)**3
                )

                Cy = (
                    (b*b-a*a)/b *
                    np.sin(t)**3
                )

                g.add(
                    dot(*Q, GREEN, 0.04),
                    dot(Cx, Cy, WHITE, 0.045)
                )

            return g

        # ==========================================
        # HARD 10
        # FOCAL DISTANCE PROPERTY
        # ==========================================

        def hard10():

            t = PI/3

            Q = EP(t)

            d1 = np.linalg.norm(
                np.array(Q)-np.array(F1)
            )

            d2 = np.linalg.norm(
                np.array(Q)-np.array(F2)
            )

            return VGroup(
                ellipse(HARD_COLORS[9]),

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
                r"\text{Chord of Contact}",
                hard2
            ),

            (
                r"\text{Normal and Its Property}",
                hard3
            ),

            (
                r"\text{Director Circle}",
                hard4
            ),

            (
                r"\text{Conjugate Diameters}",
                hard5
            ),

            (
                r"\text{Midpoint Locus}",
                hard6
            ),

            (
                r"\text{Focal Chord}",
                hard7
            ),

            (
                r"\text{Reflection Property}",
                hard8
            ),

            (
                r"\text{Evolute of Ellipse}",
                hard9
            ),

            (
                r"\text{Focal Distance Property}",
                hard10
            )
        ]

        for i, (subtitle, builder) in enumerate(hard_graphs):

            create_diagram(
                "Real Ellipse Geometry",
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