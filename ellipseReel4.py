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


class MathGeometryReveal4(Scene):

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
        # INSCRIBED STAR POLYGON
        # ==========================================

        def easy1():

            n = 10

            points = [
                EP(2*PI*i/n)
                for i in range(n)
            ]

            g = VGroup(
                ellipse(EASY_COLORS[0])
            )

            for i in range(n):

                g.add(
                    segment(points[i], points[(i+3) % n],
                            EASY_COLORS[i % len(EASY_COLORS)], 2.5)
                )

                g.add(
                    dot(*points[i], WHITE, 0.055)
                )

            return g


        # ==========================================
        # EASY 2
        # ROTATING CHORD MIDPOINTS
        # ==========================================

        def easy2():

            g = VGroup(
                ellipse(EASY_COLORS[1])
            )

            for i in range(12):

                t = PI*i/12

                P1 = EP(t)
                P2 = EP(t+PI)

                M = (
                    (P1[0]+P2[0])/2,
                    (P1[1]+P2[1])/2
                )

                g.add(
                    segment(P1, P2, BLUE, 2),
                    dot(*P1, YELLOW, 0.055),
                    dot(*P2, YELLOW, 0.055),
                    dot(*M, RED, 0.065)
                )

            return g


        # ==========================================
        # EASY 3
        # FAMILY OF PARALLEL CHORDS
        # ==========================================

        def easy3():

            g = VGroup(
                ellipse(EASY_COLORS[2])
            )

            angle = PI/5

            for d in np.linspace(-0.85, 0.85, 13):

                direction = np.array([
                    np.cos(angle),
                    np.sin(angle)
                ])

                normal_vec = np.array([
                    -np.sin(angle),
                    np.cos(angle)
                ])

                center = d*normal_vec

                A = center - 10*direction
                B = center + 10*direction

                intersections = []

                for t in np.linspace(0, 2*PI, 1000):

                    Q = np.array(EP(t))

                    if abs(np.dot(Q-center, normal_vec)) < 0.015:
                        intersections.append(Q)

                if len(intersections) >= 2:

                    P1 = tuple(intersections[0])
                    P2 = tuple(intersections[-1])

                    g.add(
                        segment(
                            P1, P2,
                            EASY_COLORS[2],
                            2
                        )
                    )

                    g.add(
                        dot(*P1, YELLOW, 0.045),
                        dot(*P2, YELLOW, 0.045)
                    )

            return g


        # ==========================================
        # EASY 4
        # ECCENTRICITY TRANSFORMATION
        # ==========================================

        def easy4():

            g = VGroup()

            for i, ratio in enumerate(
                [1, 0.9, 0.8, 0.7, 0.6, 0.5]
            ):

                temp_b = b*ratio

                curve = axes.plot_parametric_curve(
                    lambda t: np.array([
                        a*np.cos(t),
                        temp_b*np.sin(t),
                        0
                    ]),
                    t_range=[0, 2*PI],
                    color=EASY_COLORS[i],
                    stroke_width=3
                )

                g.add(curve)

                g.add(
                    dot(a, 0, EASY_COLORS[i], 0.045)
                )

            return g


        # ==========================================
        # EASY 5
        # ELLIPSE WITH CONCENTRIC CHORDS
        # ==========================================

        def easy5():

            g = VGroup(
                ellipse(EASY_COLORS[4])
            )

            for i in range(18):

                t1 = 2*PI*i/18
                t2 = t1+PI/3

                P1 = EP(t1)
                P2 = EP(t2)

                g.add(
                    segment(
                        P1, P2,
                        EASY_COLORS[i % len(EASY_COLORS)],
                        2
                    )
                )

                g.add(
                    dot(*P1, WHITE, 0.045),
                    dot(*P2, WHITE, 0.045)
                )

            return g


        # ==========================================
        # EASY 6
        # EQUAL AREA ELLIPSE FAMILY
        # ==========================================

        def easy6():

            g = VGroup()

            area_constant = a*b

            for i, temp_a in enumerate(
                np.linspace(a*0.65, a*1.35, 7)
            ):

                temp_b = area_constant/temp_a

                curve = axes.plot_parametric_curve(
                    lambda t, A=temp_a, B=temp_b: np.array([
                        A*np.cos(t),
                        B*np.sin(t),
                        0
                    ]),
                    t_range=[0, 2*PI],
                    color=EASY_COLORS[i],
                    stroke_width=3
                )

                g.add(curve)

            return g


        # ==========================================
        # EASY 7
        # ELLIPSE INSCRIBED POLYGON NETWORK
        # ==========================================

        def easy7():

            n = 16

            points = [
                EP(2*PI*i/n)
                for i in range(n)
            ]

            g = VGroup(
                ellipse(EASY_COLORS[6])
            )

            for i in range(n):

                for j in range(i+1, n):

                    if (j-i) in [1, 2, 5, 7]:

                        g.add(
                            segment(
                                points[i],
                                points[j],
                                EASY_COLORS[(i+j) % len(EASY_COLORS)],
                                1.5
                            )
                        )

            for q in points:

                g.add(
                    dot(*q, WHITE, 0.045)
                )

            return g


        # ==========================================
        # EASY REVEAL
        # ==========================================

        easy_graphs = [

            (r"\text{Inscribed Star Polygon}", easy1),

            (r"\text{Rotating Chord Midpoints}", easy2),

            (r"\text{Parallel Chord Family}", easy3),

            (r"\text{Eccentricity Transformation}", easy4),

            (r"\text{Concentric Chord Pattern}", easy5),

            (r"\text{Equal Area Ellipses}", easy6),

            (r"\text{Inscribed Polygon Network}", easy7)

        ]

        for i, (subtitle, builder) in enumerate(easy_graphs):

            create_diagram(
                "Ellipse Geometry | EASY",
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
        # PASCAL'S THEOREM
        # ==========================================

        def hard1():

            ts = np.linspace(0, TAU, 6, endpoint=False)
            pts = [EP(t) for t in ts]

            def intersection(A, B, C, D):

                A, B = np.array(A), np.array(B)
                C, D = np.array(C), np.array(D)

                u = B-A
                v = D-C

                cross = lambda x, y: x[0]*y[1]-x[1]*y[0]

                den = cross(u, v)

                if abs(den) < 1e-9:
                    return None

                s = cross(C-A, v)/den

                return A+s*u

            pairs = [
                (0, 1, 3, 4),
                (1, 2, 4, 5),
                (2, 3, 5, 0)
            ]

            intersections = []

            for i, j, k, l in pairs:

                R = intersection(
                    pts[i], pts[j],
                    pts[k], pts[l]
                )

                if R is not None:
                    intersections.append(tuple(R))

            g = VGroup(
                ellipse(HARD_COLORS[0])
            )

            for i in range(6):

                g.add(
                    segment(
                        pts[i],
                        pts[(i+1) % 6],
                        BLUE,
                        3
                    ),
                    dot(*pts[i], WHITE, 0.065),
                    label(*pts[i], f"P_{i+1}", UR)
                )

            for q in intersections:

                g.add(
                    dot(*q, YELLOW, 0.085)
                )

            if len(intersections) == 3:

                g.add(
                    clipped_line(
                        intersections[0],
                        intersections[1],
                        RED,
                        4
                    )
                )

            return g


        # ==========================================
        # HARD 2
        # BRIANCHON'S THEOREM
        # ==========================================

        def hard2():

            ts = np.linspace(0, TAU, 6, endpoint=False)

            def line_intersection(t1, t2):

                n1 = np.array([
                    np.cos(t1)/a,
                    np.sin(t1)/b
                ])

                n2 = np.array([
                    np.cos(t2)/a,
                    np.sin(t2)/b
                ])

                M = np.array([n1, n2])

                if abs(np.linalg.det(M)) < 1e-9:
                    return None

                return np.linalg.solve(M, np.ones(2))

            vertices = []

            g = VGroup(
                ellipse(HARD_COLORS[1])
            )

            for i, t in enumerate(ts):

                g.add(
                    tangent(t, BLUE)
                )

                V = line_intersection(
                    t,
                    ts[(i+1) % 6]
                )

                if V is not None:
                    vertices.append(tuple(V))

            for i, V in enumerate(vertices):

                g.add(
                    dot(*V, WHITE, 0.06),
                    label(*V, f"V_{i+1}", UR)
                )

            if len(vertices) == 6:

                for i in range(3):

                    A = vertices[i]
                    B = vertices[i+3]

                    g.add(
                        clipped_line(
                            A, B,
                            HARD_COLORS[i+2],
                            3
                        )
                    )

                # Three diagonals meet at one point.

                A = np.array(vertices[0])
                B = np.array(vertices[3])

                C = np.array(vertices[1])
                D = np.array(vertices[4])

                u = B-A
                v = D-C

                cross = lambda x, y: x[0]*y[1]-x[1]*y[0]

                den = cross(u, v)

                if abs(den) > 1e-9:

                    s = cross(C-A, v)/den
                    O = A+s*u

                    g.add(
                        dot(*O, YELLOW, 0.09),
                        label(*O, "X", UR)
                    )

            return g


        # ==========================================
        # HARD 3
        # ENVELOPE OF ELLIPSE CHORDS
        # ==========================================

        def hard3():

            delta = PI/4

            envelope = axes.plot_parametric_curve(
                lambda t: np.array([
                    a*np.cos(delta)*np.cos(t),
                    b*np.cos(delta)*np.sin(t),
                    0
                ]),
                t_range=[0, TAU],
                color=YELLOW,
                stroke_width=5
            )

            g = VGroup(
                ellipse(HARD_COLORS[2]),
                envelope
            )

            for t in np.linspace(0, TAU, 36, endpoint=False):

                P1 = EP(t-delta)
                P2 = EP(t+delta)

                g.add(
                    segment(
                        P1, P2,
                        BLUE,
                        1.5
                    )
                )

            return g


        # ==========================================
        # HARD 4
        # INTERSECTION OF TWO ROTATED ELLIPSES
        # ==========================================

        def hard4():

            angle = PI/4

            aa = a*0.9
            bb = b*0.9

            cx, cy = 0.45, 0.2

            def second(t):

                return np.array([
                    cx + aa*np.cos(t)*np.cos(angle)
                    - bb*np.sin(t)*np.sin(angle),

                    cy + aa*np.cos(t)*np.sin(angle)
                    + bb*np.sin(t)*np.cos(angle)
                ])

            def implicit(q):

                x = q[0]-cx
                y = q[1]-cy

                X = x*np.cos(angle)+y*np.sin(angle)
                Y = -x*np.sin(angle)+y*np.cos(angle)

                return X**2/aa**2 + Y**2/bb**2 - 1

            ts = np.linspace(0, TAU, 5000)

            values = [
                implicit(EP(t))
                for t in ts
            ]

            roots = []

            for i in range(len(ts)-1):

                if values[i]*values[i+1] < 0:

                    lo, hi = ts[i], ts[i+1]

                    for _ in range(45):

                        mid = (lo+hi)/2

                        if implicit(EP(lo))*implicit(EP(mid)) <= 0:
                            hi = mid
                        else:
                            lo = mid

                    roots.append((lo+hi)/2)

            second_curve = axes.plot_parametric_curve(
                lambda t: np.array([
                    *second(t), 0
                ]),
                t_range=[0, TAU],
                color=YELLOW,
                stroke_width=4
            )

            g = VGroup(
                ellipse(HARD_COLORS[3]),
                second_curve
            )

            for i, t in enumerate(roots):

                Q = EP(t)

                g.add(
                    dot(*Q, RED, 0.085),
                    label(*Q, f"I_{i+1}", UR)
                )

            return g


        # ==========================================
        # HARD 5
        # POLAR NETWORK OF AN ELLIPSE
        # ==========================================

        def hard5():

            external_points = [
                (a+0.8, 0),
                (-a-0.8, 0),
                (0, b+0.8),
                (0, -b-0.8),
                (3.8, 2.5),
                (-3.8, -2.5)
            ]

            g = VGroup(
                ellipse(HARD_COLORS[4])
            )

            for i, (h, k) in enumerate(external_points):

                # Polar equation:
                # hx/a² + ky/b² = 1

                A = (a*a/h, 0) if abs(h) > 0.01 else (0, b*b/k)
                B = (0, b*b/k) if abs(k) > 0.01 else (a*a/h, 0)

                g.add(
                    clipped_line(
                        A, B,
                        HARD_COLORS[i % len(HARD_COLORS)],
                        2.5
                    ),
                    dot(h, k, WHITE, 0.055)
                )

            return g


        # ==========================================
        # HARD 6
        # TANGENT POLYGON AROUND ELLIPSE
        # ==========================================

        def hard6():

            n = 12

            ts = np.linspace(0, TAU, n, endpoint=False)

            vertices = []

            for i in range(n):

                t1 = ts[i]
                t2 = ts[(i+1) % n]

                n1 = np.array([
                    np.cos(t1)/a,
                    np.sin(t1)/b
                ])

                n2 = np.array([
                    np.cos(t2)/a,
                    np.sin(t2)/b
                ])

                M = np.array([n1, n2])

                V = np.linalg.solve(M, np.ones(2))

                vertices.append(tuple(V))

            g = VGroup(
                ellipse(HARD_COLORS[5])
            )

            for i in range(n):

                A = vertices[i]
                B = vertices[(i+1) % n]

                g.add(
                    segment(
                        A, B,
                        HARD_COLORS[i % len(HARD_COLORS)],
                        3
                    ),
                    dot(*A, WHITE, 0.045)
                )

                g.add(
                    tangent(ts[i], BLUE)
                )

            return g


        # ==========================================
        # HARD 7
        # DENSE CHORD INTERSECTION NETWORK
        # ==========================================

        def hard7():

            n = 18

            pts = [
                EP(2*PI*i/n)
                for i in range(n)
            ]

            def intersection(A, B, C, D):

                A, B = np.array(A), np.array(B)
                C, D = np.array(C), np.array(D)

                u = B-A
                v = D-C

                cross = lambda x, y: x[0]*y[1]-x[1]*y[0]

                den = cross(u, v)

                if abs(den) < 1e-9:
                    return None

                s = cross(C-A, v)/den

                return A+s*u

            g = VGroup(
                ellipse(HARD_COLORS[6])
            )

            chords = []

            for i in range(n):

                for j in range(i+1, n):

                    if (j-i) >= 3:

                        chords.append((i, j))

                        g.add(
                            segment(
                                pts[i],
                                pts[j],
                                HARD_COLORS[(i+j) % len(HARD_COLORS)],
                                1.3
                            )
                        )

            count = 0

            for i in range(len(chords)):

                for j in range(i+1, len(chords)):

                    p, q = chords[i]
                    r, s = chords[j]

                    if len({p, q, r, s}) < 4:
                        continue

                    R = intersection(
                        pts[p], pts[q],
                        pts[r], pts[s]
                    )

                    if R is not None:

                        if (
                            abs(R[0]) < a
                            and abs(R[1]) < b
                        ):

                            g.add(
                                dot(*R, WHITE, 0.025)
                            )

                            count += 1

                            if count >= 100:
                                return g

            return g


        # ==========================================
        # HARD 8
        # CONFOCAL ELLIPSE-HYPERBOLA GRID
        # ==========================================

        def hard8():

            g = VGroup()

            # Confocal ellipses

            for i, aa in enumerate(
                [c+0.25, c+0.6, c+1.0, a]
            ):

                bb = np.sqrt(aa**2-c**2)

                curve = axes.plot_parametric_curve(
                    lambda t, A=aa, B=bb: np.array([
                        A*np.cos(t),
                        B*np.sin(t),
                        0
                    ]),
                    t_range=[0, TAU],
                    color=HARD_COLORS[i],
                    stroke_width=3
                )

                g.add(curve)

            # Confocal hyperbolas

            for i, pp in enumerate(
                [0.5, 1.0, 1.5, 2.0]
            ):

                if pp >= c:
                    continue

                qq = np.sqrt(c*c-pp*pp)

                for sign in [-1, 1]:

                    curve = axes.plot_parametric_curve(
                        lambda u, P0=pp, Q0=qq, S=sign: np.array([
                            S*P0*np.cosh(u),
                            Q0*np.sinh(u),
                            0
                        ]),
                        t_range=[-1.2, 1.2],
                        color=HARD_COLORS[(i+4) % len(HARD_COLORS)],
                        stroke_width=2.5
                    )

                    g.add(curve)

            g.add(
                dot(-c, 0, YELLOW, 0.07),
                dot(c, 0, YELLOW, 0.07)
            )

            return g


        # ==========================================
        # HARD 9
        # ELLIPSE AND CIRCLE INTERSECTION
        # ==========================================

        def hard9():

            R = 2.4

            circle = Circle(
                radius=R*axes.x_axis.unit_size,
                color=YELLOW,
                stroke_width=4
            ).move_to(P(0.6, 0))

            def f(t):

                Q = EP(t)

                return (
                    (Q[0]-0.6)**2 + Q[1]**2 - R**2
                )

            ts = np.linspace(0, TAU, 5000)

            values = [f(t) for t in ts]

            roots = []

            for i in range(len(ts)-1):

                if values[i]*values[i+1] < 0:

                    lo, hi = ts[i], ts[i+1]

                    for _ in range(45):

                        mid = (lo+hi)/2

                        if f(lo)*f(mid) <= 0:
                            hi = mid
                        else:
                            lo = mid

                    roots.append((lo+hi)/2)

            g = VGroup(
                ellipse(HARD_COLORS[8]),
                circle
            )

            for i, t in enumerate(roots):

                Q = EP(t)

                g.add(
                    dot(*Q, RED, 0.085),
                    label(*Q, f"I_{i+1}", UR)
                )

            return g


        # ==========================================
        # HARD 10
        # PONCELET-STYLE CONFocal BILLIARD
        # ==========================================

        def hard10():

            # Outer ellipse

            g = VGroup(
                ellipse(HARD_COLORS[9])
            )

            # Inner confocal caustic

            aa = c+0.5
            bb = np.sqrt(aa*aa-c*c)

            caustic = axes.plot_parametric_curve(
                lambda t: np.array([
                    aa*np.cos(t),
                    bb*np.sin(t),
                    0
                ]),
                t_range=[0, TAU],
                color=YELLOW,
                stroke_width=4
            )

            g.add(caustic)

            # Start from outer ellipse

            Q = np.array([a, 0.0])

            direction = np.array([-1.0, 0.55])
            direction /= np.linalg.norm(direction)

            for i in range(24):

                A = (
                    direction[0]**2/a**2
                    + direction[1]**2/b**2
                )

                B = 2*(
                    Q[0]*direction[0]/a**2
                    + Q[1]*direction[1]/b**2
                )

                s = -B/A

                R = Q+s*direction

                g.add(
                    segment(
                        tuple(Q),
                        tuple(R),
                        HARD_COLORS[i % len(HARD_COLORS)],
                        2.5
                    ),
                    dot(*R, WHITE, 0.035)
                )

                t = np.arctan2(R[1]/b, R[0]/a)

                normal_vec = np.array([
                    np.cos(t)/a,
                    np.sin(t)/b
                ])

                normal_vec /= np.linalg.norm(normal_vec)

                direction = (
                    direction
                    - 2*np.dot(direction, normal_vec)*normal_vec
                )

                Q = R

            return g


        # ==========================================
        # HARD REVEAL
        # ==========================================

        hard_graphs = [

            (r"\text{Pascal's Theorem}", hard1),

            (r"\text{Brianchon's Theorem}", hard2),

            (r"\text{Envelope of Chords}", hard3),

            (r"\text{Intersecting Ellipses}", hard4),

            (r"\text{Polar Network}", hard5),

            (r"\text{Tangent Polygon}", hard6),

            (r"\text{Chord Intersection Network}", hard7),

            (r"\text{Confocal Conics}", hard8),

            (r"\text{Ellipse-Circle Intersection}", hard9),

            (r"\text{Confocal Billiard}", hard10)

        ]

        for i, (subtitle, builder) in enumerate(hard_graphs):

            create_diagram(
                "Real Ellipse Geometry",
                subtitle,
                builder(),
                HARD_COLORS[i % len(HARD_COLORS)]
            )

        # ==========================================
        # ENDING
        # ==========================================

        self.play(
            FadeOut(axes_group),
            run_time=0.1
        )

        self.wait(0.3)