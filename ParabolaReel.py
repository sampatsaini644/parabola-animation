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


class ParabolaGeometryReveal1(Scene):

    def construct(self):

        self.camera.background_color = BLACK

        a = 0.5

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
            "#19CADE"
        ]

        HARD_COLORS = [
            RED, YELLOW, GREEN, BLUE, PURPLE,
            ORANGE, "#19CADE", "#C5247A",
            "#8DC91E", "#C05B13"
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

        axes_group = VGroup(axes, x_labels, y_labels)

        self.add(axes_group)

        # ==========================================
        # COORDINATE HELPERS
        # ==========================================

        def P(x, y):
            return axes.c2p(x, y)

        # ==========================================
        # CLIPPED INFINITE LINE
        # ==========================================

        def clipped_line(point_xy, direction, color=WHITE, width=4):

            x0, y0 = point_xy
            dx, dy = direction

            xmin, xmax = -4.6, 4.6
            ymin, ymax = -4.6, 4.6

            intersections = []

            if abs(dx) > 1e-8:

                for x in [xmin, xmax]:

                    s = (x - x0) / dx
                    y = y0 + s * dy

                    if ymin - 1e-8 <= y <= ymax + 1e-8:
                        intersections.append((x, np.clip(y, ymin, ymax)))

            if abs(dy) > 1e-8:

                for y in [ymin, ymax]:

                    s = (y - y0) / dy
                    x = x0 + s * dx

                    if xmin - 1e-8 <= x <= xmax + 1e-8:
                        intersections.append((np.clip(x, xmin, xmax), y))

            # Remove duplicate intersection points.

            unique = []

            for point in intersections:

                if not any(
                    np.linalg.norm(np.array(point) - np.array(old)) < 1e-7
                    for old in unique
                ):
                    unique.append(point)

            if len(unique) < 2:
                return VGroup()

            # Sort points along line direction.

            unique.sort(
                key=lambda q: (q[0] - x0) * dx + (q[1] - y0) * dy
            )

            A = unique[0]
            B = unique[-1]

            return Line(
                P(*A),
                P(*B),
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

            t.next_to(d, direction, buff=0.12)

            return VGroup(d, t)

        # ==========================================
        # CURVE
        # ==========================================

        def curve(func, color, t_range=(-3.1, 3.1)):

            return axes.plot_parametric_curve(
                func,
                t_range=t_range,
                color=color,
                stroke_width=5
            )

        # ==========================================
        # FOUR PARABOLAS
        # ==========================================

        def right_parabola(color):

            return curve(
                lambda t: np.array([
                    a*t*t,
                    2*a*t,
                    0
                ]),
                color
            )

        def left_parabola(color):

            return curve(
                lambda t: np.array([
                    -a*t*t,
                    2*a*t,
                    0
                ]),
                color
            )

        def up_parabola(color):

            return curve(
                lambda t: np.array([
                    2*a*t,
                    a*t*t,
                    0
                ]),
                color
            )

        def down_parabola(color):

            return curve(
                lambda t: np.array([
                    2*a*t,
                    -a*t*t,
                    0
                ]),
                color
            )

        # ==========================================
        # PARAMETRIC POINTS
        # ==========================================

        def RP(t):
            return (a*t*t, 2*a*t)

        def LP(t):
            return (-a*t*t, 2*a*t)

        # Renamed UP(t) to avoid Manim's UP constant.

        def up_point(t):
            return (2*a*t, a*t*t)

        def DP(t):
            return (2*a*t, -a*t*t)

        # ==========================================
        # TANGENTS
        # ==========================================

        # y² = 4ax

        def RT(t, color=YELLOW):

            Q = RP(t)

            return clipped_line(
                Q,
                (t, 1),
                color,
                5
            )

        # y² = -4ax

        def LT(t, color=YELLOW):

            Q = LP(t)

            return clipped_line(
                Q,
                (t, -1),
                color,
                5
            )

        # x² = 4ay

        def UT(t, color=YELLOW):

            Q = up_point(t)

            return clipped_line(
                Q,
                (1, t),
                color,
                5
            )

        # x² = -4ay

        def DT(t, color=YELLOW):

            Q = DP(t)

            return clipped_line(
                Q,
                (1, -t),
                color,
                5
            )

        # ==========================================
        # NORMALS
        # ==========================================

        # y² = 4ax
        # Normal direction = (1,-t)

        def RN(t, color=RED):

            Q = RP(t)

            return clipped_line(
                Q,
                (1, -t),
                color,
                5
            )

        # y² = -4ax
        # Normal direction = (1,t)

        def LN(t, color=RED):

            Q = LP(t)

            return clipped_line(
                Q,
                (1, t),
                color,
                5
            )

        # x² = 4ay
        # Normal direction = (t,-1)

        def UN(t, color=RED):

            Q = up_point(t)

            return clipped_line(
                Q,
                (t, -1),
                color,
                5
            )

        # x² = -4ay
        # Normal direction = (t,1)

        def DN(t, color=RED):

            Q = DP(t)

            return clipped_line(
                Q,
                (t, 1),
                color,
                5
            )

        # ==========================================
        # TITLE SYSTEM
        # ==========================================

        def create_diagram(title, subtitle, diagram, color):

            heading = Text(
                title,
                font_size=37,
                weight=BOLD,
                color=color
            )

            heading.move_to(UP * 3.65)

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
        # TWO TANGENTS FROM EXTERNAL POINT
        # ==========================================

        def easy1():

            g = VGroup()

            external = (-1, 0.5)

            roots = np.roots([
                a,
                -external[1],
                external[0]
            ])

            t1, t2 = sorted(roots)

            Q = RP(t1)
            R = RP(t2)

            g.add(
                right_parabola(EASY_COLORS[0]),
                RT(t1, YELLOW),
                RT(t2, GREEN),
                segment(Q, R, RED, 5),
                label(*external, "P", UL),
                label(*Q, "Q", DL),
                label(*R, "R", UR),
                label(0, 0, "O", DL)
            )

            return g

        # ==========================================
        # EASY 2
        # TANGENT AND NORMAL
        # y² = 4ax
        # ==========================================

        def easy2():

            t = 1.3
            Q = RP(t)

            return VGroup(
                right_parabola(EASY_COLORS[1]),
                RT(t, YELLOW),
                RN(t, RED),
                label(*Q, "P", UR),
                label(0, 0, "O", DL)
            )

        # ==========================================
        # EASY 3
        # TANGENT AND NORMAL
        # x² = 4ay
        # ==========================================

        def easy3():

            t = 1.3
            Q = up_point(t)

            return VGroup(
                up_parabola(EASY_COLORS[2]),
                UT(t, YELLOW),
                UN(t, RED),
                label(*Q, "P", UR),
                label(0, 0, "O", DL)
            )

        # ==========================================
        # EASY 4
        # THREE NORMALS MEETING AT R
        # x² = -4ay
        # ==========================================

        def easy4():

            g = VGroup()

            t1 = 0.5
            t2 = 1

            t3 = -(t1 + t2)

            # Common point of three normals.

            R = (
                a*t1*t2*t3,
                a*(t1*t2 + t2*t3 + t3*t1 - 2)
            )

            Q1 = DP(t1)
            Q2 = DP(t2)
            Q3 = DP(t3)

            g.add(
                down_parabola(EASY_COLORS[3]),

                DN(t1, YELLOW),
                DN(t2, GREEN),
                DN(t3, BLUE),

                label(*Q1, "P", UL),
                label(*Q2, "Q", UR),
                label(*Q3, "T", DL),

                label(*R, "R", UL)
            )

            return g

        # ==========================================
        # EASY 5
        # THREE NORMALS FROM ONE INTERNAL POINT
        # x² = 4ay
        # ==========================================

        def easy5():

            g = VGroup()

            P0 = (0, 3*a)

            roots = [-1, 0, 1]

            g.add(
                up_parabola(EASY_COLORS[4]),
                label(*P0, "P", UR)
            )

            colors = [RED, YELLOW, GREEN]

            for i, t in enumerate(roots):

                Q = up_point(t)

                g.add(
                    UN(t, colors[i]),
                    label(
                        *Q,
                        f"Q_{i+1}",
                        UR if t >= 0 else UL
                    )
                )

            return g

        # ==========================================
        # EASY 6
        # THREE NORMALS FROM ONE INTERNAL POINT
        # y² = -4ax
        # ==========================================

        def easy6():

            g = VGroup()

            P0 = (-3*a, 0)

            roots = [-1, 0, 1]

            g.add(
                left_parabola(EASY_COLORS[5]),
                label(*P0, "P", UL)
            )

            colors = [RED, YELLOW, GREEN]

            for i, t in enumerate(roots):

                Q = LP(t)

                g.add(
                    LN(t, colors[i]),
                    label(
                        *Q,
                        f"Q_{i+1}",
                        UR if t >= 0 else UL
                    )
                )

            return g

        # ==========================================
        # EASY REVEAL
        # ==========================================

        easy_graphs = [

            (
                r"\text{Two Tangents from External Point}",
                easy1
            ),

            (
                r"\text{Tangent and Normal}",
                easy2
            ),

            (
                r"\text{Tangent and Normal}",
                easy3
            ),

            (
                r"\text{Three Normals Meeting at }R",
                easy4
            ),

            (
                r"\text{Three Normals from Internal Point}",
                easy5
            ),

            (
                r"\text{Three Normals from Internal Point}",
                easy6
            )
        ]

        for i, (subtitle, builder) in enumerate(easy_graphs):

            create_diagram(
                "Parabola Geometry | EASY",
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
            ("Parabola Geometry", 50, RED)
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
        # VARIABLE TANGENT AND MIDPOINT LOCUS
        # ==========================================

        def hard1():

            g = VGroup()

            g.add(right_parabola(HARD_COLORS[0]))

            locus = curve(
                lambda t: np.array([
                    -a*t*t/2,
                    a*t/2,
                    0
                ]),
                HARD_COLORS[0],
                (-3, 3)
            )

            g.add(locus)

            for t in [-2, -1.5, -1, -0.5,
                      0.5, 1, 1.5, 2]:

                A = (-a*t*t, 0)
                B = (0, a*t)

                M = (
                    -a*t*t/2,
                    a*t/2
                )

                g.add(
                    RT(t, YELLOW),
                    segment(A, B, GREEN, 3),
                    dot(*A, RED),
                    dot(*B, BLUE),
                    dot(*M, WHITE)
                )

            return g

        # ==========================================
        # HARD 2
        # CHORD OF CONTACT
        # ==========================================

        def hard2():

            g = VGroup()

            t1 = 2
            t2 = -2

            P0 = (-4*a, 0)

            Q = RP(t1)
            R = RP(t2)

            g.add(
                right_parabola(HARD_COLORS[1]),

                RT(t1, YELLOW),
                RT(t2, GREEN),

                segment(Q, R, RED, 5),

                # Correct chord of contact: x = 4a

                clipped_line(
                    (4*a, 0),
                    (0, 1),
                    BLUE,
                    3
                ),

                label(*P0, "P", DL),
                label(*Q, "Q", UR),
                label(*R, "R", DR),
                label(0, 0, "O", DL)
            )

            return g

        # ==========================================
        # HARD 3
        # TANGENT AND PERPENDICULAR
        # y² = -4ax
        # ==========================================

        def hard3():

            g = VGroup()

            t = 2

            O = (0, 0)
            A = LP(t)

            # Tangent intersects y-axis at P.

            P0 = (0, a*t)

            # Correct foot of perpendicular from P to OA.

            M = (
                -2*a*t*t/(t*t+4),
                4*a*t/(t*t+4)
            )

            g.add(
                left_parabola(HARD_COLORS[2]),

                LT(t, YELLOW),

                segment(O, A, BLUE, 5),

                segment(P0, M, RED, 5),

                label(*P0, "P", UR),
                label(*O, "O", DL),
                label(*A, "A", UL),
                label(*M, "M", DR)
            )

            return g

        # ==========================================
        # HARD 4
        # CIRCLE TANGENT TO PARABOLA AT P
        # AND PASSING THROUGH FOCUS
        # ==========================================

        def hard4():

            g = VGroup()

            g.add(
                up_parabola(HARD_COLORS[3])
            )

            F = (0, a)

            g.add(
                label(*F, "S", UL)
            )

            centers = []

            for t in np.linspace(-1.5, 1.5, 25):

                Q = up_point(t)

                # Circle centre lies on normal.
                # C = P + lambda*(-t,1)
                # lambda = a(1+t²)/2

                lam = a*(1+t*t)/2

                C = (
                    2*a*t - lam*t,
                    a*t*t + lam
                )

                centers.append(C)

                radius = np.linalg.norm(
                    np.array(C) - np.array(Q)
                )

                circle_obj = Circle(
                    radius=radius*axes.x_axis.unit_size,
                    color=YELLOW,
                    stroke_width=2
                ).move_to(P(*C))

                g.add(
                    circle_obj,
                    dot(*Q, GREEN, 0.045),
                    dot(*C, WHITE, 0.04)
                )

            locus = VMobject(
                color=HARD_COLORS[3],
                stroke_width=5
            )

            locus.set_points_smoothly([
                P(*C) for C in centers
            ])

            g.add(locus)

            return g

        # ==========================================
        # PARALLEL CHORDS
        # ==========================================

        def parallel_chords(kind, color):

            g = VGroup()

            m = 0.7

            # Parallel chords ke beech distance
            spacing = 0.65
            
            dc = spacing * np.sqrt(1 + m**2)
            
            offsets = [
                -2.5*dc,
                -1.5*dc,
                -0.5*dc,
                 0.5*dc,
                 1.5*dc,
                 2.5*dc
            ]

            chord_colors = [
                RED, YELLOW, GREEN,
                BLUE, ORANGE, PINK
            ]

            for i, c in enumerate(offsets):

                # ==================================
                # x² = 4ay
                # ==================================

                if kind == "up":

                    roots = np.roots([
                        1,
                        -4*a*m,
                        -4*a*c
                    ])

                    xs = sorted(np.real_if_close(roots))

                    A = (float(xs[0]), m*float(xs[0])+c)
                    B = (float(xs[1]), m*float(xs[1])+c)

                    M = (
                        (A[0]+B[0])/2,
                        (A[1]+B[1])/2
                    )

                    g.add(
                        segment(A, B, chord_colors[i], 4),
                        dot(*M)
                    )

                # ==================================
                # x² = -4ay
                # ==================================

                elif kind == "down":

                    roots = np.roots([
                        1,
                        4*a*m,
                        4*a*c
                    ])

                    xs = sorted(np.real_if_close(roots))

                    A = (float(xs[0]), m*float(xs[0])+c)
                    B = (float(xs[1]), m*float(xs[1])+c)

                    M = (
                        (A[0]+B[0])/2,
                        (A[1]+B[1])/2
                    )

                    g.add(
                        segment(A, B, chord_colors[i], 4),
                        dot(*M)
                    )

                # ==================================
                # y² = 4ax
                # ==================================

                elif kind == "right":

                    roots = np.roots([
                        m,
                        -4*a,
                        4*a*c
                    ])

                    ys = sorted(np.real_if_close(roots))

                    A = (
                        (float(ys[0])-c)/m,
                        float(ys[0])
                    )

                    B = (
                        (float(ys[1])-c)/m,
                        float(ys[1])
                    )

                    M = (
                        (A[0]+B[0])/2,
                        (A[1]+B[1])/2
                    )

                    g.add(
                        segment(A, B, chord_colors[i], 4),
                        dot(*M)
                    )

                # ==================================
                # y² = -4ax
                # ==================================

                else:

                    roots = np.roots([
                        m,
                        4*a,
                        -4*a*c
                    ])

                    ys = sorted(np.real_if_close(roots))

                    A = (
                        -float(ys[0])**2/(4*a),
                        float(ys[0])
                    )

                    B = (
                        -float(ys[1])**2/(4*a),
                        float(ys[1])
                    )

                    M = (
                        (A[0]+B[0])/2,
                        (A[1]+B[1])/2
                    )

                    g.add(
                        segment(A, B, chord_colors[i], 4),
                        dot(*M)
                    )

            # ======================================
            # DIAMETER: LOCUS OF MIDPOINTS
            # ======================================

            if kind == "up":

                x0 = 2*a*m

                diameter = clipped_line(
                    (x0, 0),
                    (0, 1),
                    color,
                    5
                )

            elif kind == "down":

                x0 = -2*a*m

                diameter = clipped_line(
                    (x0, 0),
                    (0, 1),
                    color,
                    5
                )

            elif kind == "right":

                y0 = 2*a/m

                diameter = clipped_line(
                    (0, y0),
                    (1, 0),
                    color,
                    5
                )

            else:

                y0 = -2*a/m

                diameter = clipped_line(
                    (0, y0),
                    (1, 0),
                    color,
                    5
                )

            g.add(diameter)

            return g

        # ==========================================
        # HARD 5
        # DIAMETER OF x² = 4ay
        # ==========================================

        def hard5():

            return VGroup(
                up_parabola(HARD_COLORS[4]),
                parallel_chords("up", YELLOW),
                label(0, 0, "O", DL)
            )

        # ==========================================
        # HARD 6
        # DIAMETER OF x² = -4ay
        # ==========================================

        def hard6():

            return VGroup(
                down_parabola(HARD_COLORS[5]),
                parallel_chords("down", YELLOW),
                label(0, 0, "O", DL)
            )

        # ==========================================
        # HARD 7
        # DIAMETER OF y² = 4ax
        # ==========================================

        def hard7():

            return VGroup(
                right_parabola(HARD_COLORS[6]),
                parallel_chords("right", YELLOW),
                label(0, 0, "O", DL)
            )

        # ==========================================
        # HARD 8
        # DIAMETER OF y² = -4ax
        # ==========================================

        def hard8():

            return VGroup(
                left_parabola(HARD_COLORS[7]),
                parallel_chords("left", YELLOW),
                label(0, 0, "O", DL)
            )

        # ==========================================
        # HARD 9
        # REFLECTION PROPERTY
        # y² = 4ax
        # ==========================================

        def hard9():

            t = 1.25

            S = (a, 0)
            Q = RP(t)

            g = VGroup(
                right_parabola(HARD_COLORS[8]),

                clipped_line(
                    (0, 0),
                    (1, 0),
                    GRAY_A,
                    2
                ),

                segment(S, Q, RED, 5),

                RT(t, BLUE),
                RN(t, GREEN),

                clipped_line(
                    Q,
                    (1, 0),
                    YELLOW,
                    6
                ),

                label(*S, "S", DL),
                label(*Q, "P", UR)
            )

            return g

        # ==========================================
        # HARD 10
        # REFLECTION PROPERTY
        # y² = -4ax
        # ==========================================

        def hard10():

            t = 1.25

            S = (-a, 0)
            Q = LP(t)

            g = VGroup(
                left_parabola(HARD_COLORS[9]),

                clipped_line(
                    (0, 0),
                    (1, 0),
                    GRAY_A,
                    2
                ),

                segment(S, Q, RED, 5),

                LT(t, BLUE),
                LN(t, GREEN),

                clipped_line(
                    Q,
                    (-1, 0),
                    YELLOW,
                    6
                ),

                label(*S, "S", DL),
                label(*Q, "P", UR)
            )

            return g

        # ==========================================
        # HARD REVEAL
        # ==========================================

        hard_graphs = [

            (
                r"\text{Variable Tangent and Locus}",
                hard1
            ),

            (
                r"\text{Chord of Contact}",
                hard2
            ),

            (
                r"\text{Tangent and Perpendicular}",
                hard3
            ),

            (
                r"\text{Circle Centre Locus}",
                hard4
            ),

            (
                r"\text{Diameter: }x^2=4ay",
                hard5
            ),

            (
                r"\text{Diameter: }x^2=-4ay",
                hard6
            ),

            (
                r"\text{Diameter: }y^2=4ax",
                hard7
            ),

            (
                r"\text{Diameter: }y^2=-4ax",
                hard8
            ),

            (
                r"\text{Reflection Property}",
                hard9
            ),

            (
                r"\text{Reflection Property}",
                hard10
            )
        ]

        for i, (subtitle, builder) in enumerate(hard_graphs):

            create_diagram(
                "Real Parabola Geometry",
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