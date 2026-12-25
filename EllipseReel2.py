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


class EllipseGeometryReveal2(Scene):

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
                    fill_opacity=0.025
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
        # SYMMETRY OF ELLIPSE
        # ==========================================
        
        def easy1():
        
            t = PI/4
        
            points = [
                EP(t),
                (-EP(t)[0], EP(t)[1]),
                (-EP(t)[0], -EP(t)[1]),
                (EP(t)[0], -EP(t)[1])
            ]
        
            g = VGroup(
                ellipse(EASY_COLORS[0]),
        
                clipped_line((0, 0), (1, 0), GRAY_A, 2),
                clipped_line((0, 0), (0, 1), GRAY_A, 2)
            )
        
            colors = [RED, BLUE, GREEN, YELLOW]
        
            for i, q in enumerate(points):
        
                g.add(
                    segment((0, 0), q, colors[i], 3),
                    dot(*q, colors[i], 0.075)
                )
        
            for i, q in enumerate(points):
        
                g.add(
                    label(*q, f"P_{i+1}", UR)
                )
        
            g.add(label(0, 0, "O", DL))
        
            return g
        
        
        # ==========================================
        # EASY 2
        # DOUBLE ORDINATE
        # ==========================================
        
        def easy2():
        
            h = 1.2
        
            y = b*np.sqrt(1-h**2/a**2)
        
            P1 = (h, y)
            P2 = (h, -y)
        
            return VGroup(
                ellipse(EASY_COLORS[1]),
        
                segment(P1, P2, RED, 6),
        
                clipped_line((h, 0), (0, 1), YELLOW, 3),
        
                segment((0, 0), (h, 0), BLUE, 3),
        
                label(*P1, "P", UR),
                label(*P2, "Q", DR),
                label(h, 0, "M", RIGHT),
                label(0, 0, "O", DL)
            )
        
        
        # ==========================================
        # EASY 3
        # TANGENT INTERCEPTS
        # ==========================================
        
        def easy3():
        
            t = PI/4
        
            Q = EP(t)
        
            X = (a/np.cos(t), 0)
            Y = (0, b/np.sin(t))
        
            g = VGroup(
                ellipse(EASY_COLORS[2]),
        
                tangent(t, YELLOW),
        
                segment(Q, X, RED, 3),
                segment(Q, Y, BLUE, 3),
        
                segment(X, Y, GREEN, 4),
        
                dot(*Q),
                dot(*X, RED),
                dot(*Y, BLUE),
        
                label(*Q, "P", UR),
                label(*X, "A", DR),
                label(*Y, "B", UL),
                label(0, 0, "O", DL)
            )
        
            return g
        
        
        # ==========================================
        # EASY 4
        # DIAMETER
        # ==========================================
        
        def easy4():
        
            t = PI/5
        
            P1 = EP(t)
            P2 = (-P1[0], -P1[1])
        
            return VGroup(
                ellipse(EASY_COLORS[3]),
        
                segment(P1, P2, RED, 6),
        
                segment((0, 0), P1, YELLOW, 3),
                segment((0, 0), P2, BLUE, 3),
        
                label(*P1, "P", UR),
                label(*P2, "Q", DL),
                label(0, 0, "O", UR)
            )
        
        
        # ==========================================
        # EASY 5
        # RECTANGLE OF ELLIPSE
        # ==========================================
        
        def easy5():
        
            A = (-a, b)
            B = (a, b)
            C = (a, -b)
            D = (-a, -b)
        
            return VGroup(
                ellipse(EASY_COLORS[4]),
        
                segment(A, B, RED, 5),
                segment(B, C, YELLOW, 5),
                segment(C, D, GREEN, 5),
                segment(D, A, BLUE, 5),
        
                segment((-a, 0), (a, 0), GRAY_A, 2),
                segment((0, -b), (0, b), GRAY_A, 2),
        
                label(*A, "A", UL),
                label(*B, "B", UR),
                label(*C, "C", DR),
                label(*D, "D", DL)
            )
        
        
        # ==========================================
        # EASY 6
        # CHORD PARALLEL TO MAJOR AXIS
        # ==========================================
        
        def easy6():
        
            k = 1.0
        
            x = a*np.sqrt(1-k**2/b**2)
        
            P1 = (-x, k)
            P2 = (x, k)
        
            return VGroup(
                ellipse(EASY_COLORS[5]),
        
                segment(P1, P2, RED, 6),
        
                segment((0, 0), P1, BLUE, 2),
                segment((0, 0), P2, GREEN, 2),
        
                clipped_line((0, k), (1, 0), GRAY_A, 2),
        
                label(*P1, "P", UL),
                label(*P2, "Q", UR),
                label(0, k, "M", UP),
                label(0, 0, "O", DL)
            )
        
        
        # ==========================================
        # EASY 7
        # ELLIPSE AREA CONSTRUCTION
        # ==========================================
        
        def easy7():
        
            g = VGroup(
                ellipse(EASY_COLORS[6])
            )
        
            sectors = VGroup()
        
            for i in range(12):
        
                t1 = i*TAU/12
                t2 = (i+1)*TAU/12
        
                points = [
                    P(0, 0),
                    P(a*np.cos(t1), b*np.sin(t1))
                ]
        
                for t in np.linspace(t1, t2, 20):
        
                    points.append(
                        P(a*np.cos(t), b*np.sin(t))
                    )
        
                points.append(P(0, 0))
        
                sector = Polygon(
                    *points,
                    stroke_width=1,
                    stroke_color=WHITE,
                    fill_color=EASY_COLORS[i % len(EASY_COLORS)],
                    fill_opacity=0.55
                )
        
                sectors.add(sector)
        
            g.add(sectors)
        
            g.add(
                label(0, 0, "O", DL)
            )
        
            return g

        # ==========================================
        # EASY REVEAL
        # ==========================================

        easy_graphs = [

            (
                r"\text{Symmetry of Ellipse}",
                easy1
            ),

            (
                r"\text{Double Ordinate}",
                easy2
            ),

            (
                r"\text{Tangent Intercepts}",
                easy3
            ),

            (
                r"\text{Diameter}",
                easy4
            ),

            (
                r"\text{Rectangle of Ellipse}",
                easy5
            ),

            (
                r"\text{Parallel Chord}",
                easy6
            ),

            (
                r"\text{Ellipse Area Construction}",
                easy7
            )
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
        # FOUR NORMALS THROUGH EXTERNAL POINT
        # ==========================================
        
        def hard1():
        
            h, k = 4, 2
        
            ts = np.linspace(0, TAU, 4000)
        
            def f(t):
        
                return (
                    a*h*np.sin(t)
                    - b*k*np.cos(t)
                    + (b*b-a*a)*np.sin(t)*np.cos(t)
                )
        
            values = [f(t) for t in ts]
        
            roots = []
        
            for i in range(len(ts)-1):
        
                if values[i]*values[i+1] < 0:
        
                    lo, hi = ts[i], ts[i+1]
        
                    for _ in range(40):
        
                        mid = (lo+hi)/2
        
                        if f(lo)*f(mid) <= 0:
                            hi = mid
                        else:
                            lo = mid
        
                    roots.append((lo+hi)/2)
        
            g = VGroup(
                ellipse(HARD_COLORS[0]),
                dot(h, k, WHITE, 0.09),
                label(h, k, "S", UR)
            )
        
            for i, t in enumerate(roots):
        
                Q = EP(t)
        
                g.add(
                    normal(t, HARD_COLORS[i % len(HARD_COLORS)]),
                    dot(*Q, YELLOW, 0.06)
                )
        
            return g
        
        
        # ==========================================
        # HARD 2
        # CONFOCAL ELLIPSES
        # ==========================================
        
        def hard2():
        
            g = VGroup()
        
            for i, lam in enumerate([-5, -3, -1, 0, 0.5, 1, 2]):
        
                aa = np.sqrt(a*a-lam)
                bb = np.sqrt(b*b-lam)
        
                if aa <= 0 or bb <= 0:
                    continue
        
                curve = axes.plot_parametric_curve(
                    lambda t, aa=aa, bb=bb: np.array([
                        aa*np.cos(t),
                        bb*np.sin(t),
                        0
                    ]),
                    t_range=[0, TAU],
                    color=HARD_COLORS[i],
                    stroke_width=4
                )
        
                g.add(curve)
        
            g.add(
                dot(-c, 0, RED),
                dot(c, 0, RED),
                label(-c, 0, "F_1", DL),
                label(c, 0, "F_2", DR)
            )
        
            return g
        
        
        # ==========================================
        # HARD 3
        # ELLIPTICAL BILLIARD REFLECTION
        # ==========================================
        
        def hard3():
        
            g = VGroup(
                ellipse(HARD_COLORS[2])
            )
        
            t = 0.4
        
            direction = np.array([1.0, 0.35])
        
            for i in range(7):
        
                Q = EP(t)
        
                tangent_vec = np.array([
                    -a*np.sin(t),
                    b*np.cos(t)
                ])
        
                normal_vec = np.array([
                    b*np.cos(t),
                    a*np.sin(t)
                ])
        
                normal_vec = normal_vec/np.linalg.norm(normal_vec)
        
                direction = (
                    direction -
                    2*np.dot(direction, normal_vec)*normal_vec
                )
        
                direction = direction/np.linalg.norm(direction)
        
                # Find next intersection.
        
                def intersection(s):
        
                    x = Q[0] + s*direction[0]
                    y = Q[1] + s*direction[1]
        
                    return x*x/a**2 + y*y/b**2 - 1
        
                lo = 0.001
                hi = 10
        
                for _ in range(50):
        
                    mid = (lo+hi)/2
        
                    if intersection(mid) > 0:
                        hi = mid
                    else:
                        lo = mid
        
                s = (lo+hi)/2
        
                R = (
                    Q[0]+s*direction[0],
                    Q[1]+s*direction[1]
                )
        
                g.add(
                    segment(Q, R, HARD_COLORS[i], 4),
                    dot(*Q, WHITE, 0.045)
                )
        
                t = np.arctan2(R[1]/b, R[0]/a)
        
            return g
        
        
        # ==========================================
        # HARD 4
        # CURVATURE OF ELLIPSE
        # ==========================================
        
        def hard4():
        
            t = PI/4
        
            Q = EP(t)
        
            rho = (
                (a*a*np.sin(t)**2+b*b*np.cos(t)**2)**1.5
                /(a*b)
            )
        
            C = (
                (a*a-b*b)/a*np.cos(t)**3,
                (b*b-a*a)/b*np.sin(t)**3
            )
        
            circle = Circle(
                radius=rho*axes.x_axis.unit_size,
                color=YELLOW,
                stroke_width=4
            ).move_to(P(*C))
        
            return VGroup(
                ellipse(HARD_COLORS[3]),
                circle,
                segment(C, Q, RED, 4),
                dot(*Q, GREEN),
                dot(*C, WHITE),
                label(*Q, "P", UR),
                label(*C, "C", DL)
            )
        
        
        # ==========================================
        # HARD 5
        # OSCULATING CIRCLE
        # ==========================================
        
        def hard5():
        
            t = PI/3
        
            Q = EP(t)
        
            C = (
                (a*a-b*b)/a*np.cos(t)**3,
                (b*b-a*a)/b*np.sin(t)**3
            )
        
            rho = (
                (a*a*np.sin(t)**2+b*b*np.cos(t)**2)**1.5
                /(a*b)
            )
        
            circle = Circle(
                radius=rho*axes.x_axis.unit_size,
                color=YELLOW,
                stroke_width=4
            ).move_to(P(*C))
        
            return VGroup(
                ellipse(HARD_COLORS[4]),
                circle,
                segment(C, Q, RED, 4),
                dot(*Q, GREEN),
                dot(*C, WHITE),
                label(*Q, "P", UR),
                label(*C, "C", DL)
            )
        
        
        # ==========================================
        # HARD 6
        # FOCAL CHORD LENGTH
        # ==========================================
        
        def hard6():
        
            theta = PI/4
        
            direction = np.array([
                np.cos(theta),
                np.sin(theta)
            ])
        
            F = np.array([c, 0])
        
            A = (
                direction[0]**2/a**2
                + direction[1]**2/b**2
            )
        
            B = (
                2*c*direction[0]/a**2
            )
        
            C = c*c/a**2-1
        
            roots = np.roots([A, B, C])
        
            points = []
        
            for s in roots:
        
                points.append(
                    tuple(F+s*direction)
                )
        
            return VGroup(
                ellipse(HARD_COLORS[5]),
        
                segment(points[0], points[1], RED, 6),
        
                segment(tuple(F), points[0], BLUE, 3),
        
                segment(tuple(F), points[1], GREEN, 3),
        
                label(*points[0], "P", UL),
                label(*points[1], "Q", UR),
                label(*tuple(F), "F", DR)
            )
        
        
        # ==========================================
        # HARD 7
        # PEDAL CURVE
        # ==========================================
        
        def hard7():
        
            h, k = 4, 3
        
            def pedal(t):
        
                nx = np.cos(t)/a
                ny = np.sin(t)/b
        
                f = (
                    h*nx+k*ny-1
                )
        
                d = nx*nx+ny*ny
        
                hx = h-f*nx/d
                hy = k-f*ny/d
        
                return np.array([hx, hy, 0])
        
            pedal_curve = axes.plot_parametric_curve(
                pedal,
                t_range=[0, TAU],
                color=YELLOW,
                stroke_width=5
            )
        
            g = VGroup(
                ellipse(HARD_COLORS[6]),
                pedal_curve,
                dot(h, k, WHITE, 0.09),
                label(h, k, "S", UR)
            )
        
            for t in np.linspace(0, TAU, 8):
        
                Q = EP(t)
        
                H = pedal(t)[:2]
        
                g.add(
                    tangent(t, BLUE),
                    segment((h, k), H, RED, 2),
                    dot(*H, GREEN, 0.045)
                )
        
            return g
        
        
        # ==========================================
        # HARD 8
        # AFFINE TRANSFORMATION OF CIRCLE
        # ==========================================
        
        def hard8():
        
            g = VGroup()
        
            circle = Circle(
                radius=1*axes.x_axis.unit_size,
                color=YELLOW,
                stroke_width=5
            ).move_to(P(0, 0))
        
            ellipse_curve = ellipse(HARD_COLORS[7])
        
            g.add(circle)
        
            for t in np.linspace(0, TAU, 12):
        
                Q = (np.cos(t), np.sin(t))
        
                R = (a*np.cos(t), b*np.sin(t))
        
                g.add(
                    segment(Q, R, BLUE, 2),
                    dot(*Q, YELLOW, 0.04),
                    dot(*R, RED, 0.04)
                )
        
            g.add(ellipse_curve)
        
            return g
        
        
        # ==========================================
        # HARD 9
        # NORMAL ENVELOPE / EVOLUTE
        # ==========================================
        
        def hard9():
        
            g = VGroup(
                ellipse(HARD_COLORS[8])
            )
        
            evolute = axes.plot_parametric_curve(
                lambda t: np.array([
                    (a*a-b*b)/a*np.cos(t)**3,
                    (b*b-a*a)/b*np.sin(t)**3,
                    0
                ]),
                t_range=[0, TAU],
                color=YELLOW,
                stroke_width=5
            )
        
            g.add(evolute)
        
            for t in np.linspace(0, TAU, 16, endpoint=False):
        
                Q = EP(t)
        
                C = (
                    (a*a-b*b)/a*np.cos(t)**3,
                    (b*b-a*a)/b*np.sin(t)**3
                )
        
                g.add(
                    normal(t, BLUE),
                    segment(Q, C, RED, 2),
                    dot(*C, WHITE, 0.035)
                )
        
            return g
        
        
        # ==========================================
        # HARD 10
        # ELLIPTICAL CAUSTICS
        # ==========================================
        
        def hard10():
        
            g = VGroup(
                ellipse(HARD_COLORS[9])
            )
        
            # Inner confocal ellipse.
        
            lam = 1
        
            aa = np.sqrt(a*a-lam)
            bb = np.sqrt(b*b-lam)
        
            inner = axes.plot_parametric_curve(
                lambda t: np.array([
                    aa*np.cos(t),
                    bb*np.sin(t),
                    0
                ]),
                t_range=[0, TAU],
                color=YELLOW,
                stroke_width=4
            )
        
            g.add(inner)
        
            # Multiple billiard trajectories.
        
            for j, start in enumerate(np.linspace(0, TAU, 7, endpoint=False)):
        
                t = start
        
                direction = np.array([1.0, 0.4])
        
                trajectory = VGroup()
        
                for i in range(8):
        
                    Q = EP(t)
        
                    normal_vec = np.array([
                        b*np.cos(t),
                        a*np.sin(t)
                    ])
        
                    normal_vec /= np.linalg.norm(normal_vec)
        
                    direction = (
                        direction -
                        2*np.dot(direction, normal_vec)*normal_vec
                    )
        
                    direction /= np.linalg.norm(direction)
        
                    def f(s):
        
                        x = Q[0]+s*direction[0]
                        y = Q[1]+s*direction[1]
        
                        return x*x/a**2+y*y/b**2-1
        
                    lo, hi = 0.001, 10
        
                    for _ in range(45):
        
                        mid = (lo+hi)/2
        
                        if f(mid) > 0:
                            hi = mid
                        else:
                            lo = mid
        
                    s = (lo+hi)/2
        
                    R = (
                        Q[0]+s*direction[0],
                        Q[1]+s*direction[1]
                    )
        
                    trajectory.add(
                        segment(Q, R, HARD_COLORS[j], 2)
                    )
        
                    t = np.arctan2(R[1]/b, R[0]/a)
        
                g.add(trajectory)
        
            return g
        hard_graphs = [
            
                (r"\text{Four Normals}", hard1),
            
                (r"\text{Confocal Conics}", hard2),
            
                (r"\text{Elliptical Billiard}", hard3),
            
                (r"\text{Curvature of Ellipse}", hard4),
            
                (r"\text{Osculating Circle}", hard5),
            
                (r"\text{Focal Chord Length}", hard6),
            
                (r"\text{Pedal Curve}", hard7),
            
                (r"\text{Affine Transformation}", hard8),
            
                (r"\text{Normal Envelope}", hard9),
            
                (r"\text{Elliptical Caustics}", hard10)
            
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