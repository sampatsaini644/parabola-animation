from manim import *
import numpy as np


# ==================================================
# CONFIGURATION
# ==================================================

config.pixel_width = 1080
config.pixel_height = 1920

config.frame_width = 9
config.frame_height = 16

config.frame_rate = 30
config.renderer = "cairo"


# ==================================================
# BACKGROUND COLORS
# ==================================================

BG_DARK = "#020817"
BG_CENTER = "#123D75"
BG_GLOW = "#1B5BA0"


# ==================================================
# CATEGORY COLORS (41–60)
# ==================================================

CATEGORY_COLORS={

    "Highly Composite Numbers": "#FF69B4",

    "Abundant Numbers": "#9B59FF",

    "Deficient Numbers": "#00D9FF",

    "Perfect Numbers": "#39FF85",

    "Mersenne Numbers": "#FFD700",

    "Fermat Numbers": "#FF4D8D",

    "Lucas Numbers": "#40E0D0",

    "Pell Numbers": "#FF9D42",

    "Padovan Numbers": "#A78BFA",

    "Catalan Numbers": "#F97316",

    "Bell Numbers": "#00FFFF",

    "Motzkin Numbers": "#E879F9",

    "Lazy Caterer's Numbers": "#A3E635",

    "Centered Triangular Numbers": "#398DFF",

    "Tetrahedral Numbers": "#FB7185",

    "Octagonal Numbers": "#FACC15",

    "Heptagonal Numbers": "#22C55E",

    "Nonagonal Numbers": "#C084FC",

    "Decagonal Numbers": "#FF7256",

    "Star Numbers": "#38BDF8",

}

# ==================================================
# RADIAL GLOW BACKGROUND
# ==================================================

def create_background():

    # Permanent dark background

    bg = Rectangle(
        width=config.frame_width + 1,
        height=config.frame_height + 1,
        stroke_width=0,
        fill_color=BG_DARK,
        fill_opacity=1
    )

    # Radial glow circles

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


# ==================================================
# NUMBER CLASSIFICATION (41–60)
# ==================================================

from math import comb, isqrt


def divisors_sum(n):

    if n <= 1:
        return 0

    return sum(
        i for i in range(1, n)
        if n % i == 0
    )


# 41. HIGHLY COMPOSITE NUMBERS

def divisor_count(n):

    return sum(
        1 for i in range(1, n + 1)
        if n % i == 0
    )


def is_highly_composite(n):

    if n < 1:
        return False

    count = divisor_count(n)

    return all(
        divisor_count(i) < count
        for i in range(1, n)
    )


# 42. ABUNDANT NUMBERS

def is_abundant(n):

    return n > 0 and divisors_sum(n) > n


# 43. DEFICIENT NUMBERS

def is_deficient(n):

    return n > 0 and divisors_sum(n) < n


# 44. PERFECT NUMBERS

def is_perfect(n):

    return n > 0 and divisors_sum(n) == n


# 45. MERSENNE NUMBERS

def is_mersenne(n):

    if n < 1:
        return False

    return (n + 1) & n == 0


# 46. FERMAT NUMBERS

def is_fermat(n):

    if n < 3:
        return False

    return n in [3, 5, 17]

# 47. LUCAS NUMBERS

def is_lucas(n):

    a, b = 2, 1

    while a < n:
        a, b = b, a + b

    return n in (a, b)


# 48. PELL NUMBERS

def is_pell(n):

    a, b = 0, 1

    while a < n:
        a, b = b, 2 * b + a

    return a == n


# 49. PADOVAN NUMBERS

def is_padovan(n):

    sequence = [1, 1, 1]

    while sequence[-1] < n:

        sequence.append(
            sequence[-2] + sequence[-3]
        )

    return n in sequence


# 50. CATALAN NUMBERS

def is_catalan(n):

    value = 1
    k = 0

    while value < n:

        value = (
            value * 2 * (2 * k + 1)
        ) // (k + 2)

        k += 1

    return value == n


# 51. BELL NUMBERS

def is_bell(n):

    row = [1]

    while row[-1] < n:

        new_row = [row[-1]]

        for i in range(len(row)):
            new_row.append(
                new_row[-1] + row[i]
            )

        row = new_row

    return row[0] == n


# 52. MOTZKIN NUMBERS

def is_motzkin(n):

    sequence = [1, 1]

    while sequence[-1] < n:

        k = len(sequence) - 1

        next_value = (
            (2 * k + 1) * sequence[-1]
            + (3 * k - 3) * sequence[-2]
        ) // (k + 2)

        sequence.append(next_value)

    return n in sequence


# 53. LAZY CATERER'S NUMBERS

def is_lazy_caterer(n):

    if n < 1:
        return False

    k = 0

    while True:

        value = k * (k + 1) // 2 + 1

        if value == n:
            return True

        if value > n:
            return False

        k += 1


# 54. CENTERED TRIANGULAR NUMBERS

def is_centered_triangular(n):

    if n < 1:
        return False

    k = 0

    while True:

        value = 3 * k * (k + 1) // 2 + 1

        if value == n:
            return True

        if value > n:
            return False

        k += 1


# 55. TETRAHEDRAL NUMBERS

def is_tetrahedral(n):

    if n < 0:
        return False

    k = 0

    while True:

        value = k * (k + 1) * (k + 2) // 6

        if value == n:
            return True

        if value > n:
            return False

        k += 1


# 56. OCTAGONAL NUMBERS

def is_octagonal(n):

    if n < 0:
        return False

    k = 0

    while True:

        value = k * (3 * k - 2)

        if value == n:
            return True

        if value > n:
            return False

        k += 1


# 57. HEPTAGONAL NUMBERS

def is_heptagonal(n):

    if n < 0:
        return False

    k = 0

    while True:

        value = k * (5 * k - 3) // 2

        if value == n:
            return True

        if value > n:
            return False

        k += 1


# 58. NONAGONAL NUMBERS

def is_nonagonal(n):

    if n < 0:
        return False

    k = 0

    while True:

        value = k * (7 * k - 5) // 2

        if value == n:
            return True

        if value > n:
            return False

        k += 1


# 59. DECAGONAL NUMBERS

def is_decagonal(n):

    if n < 0:
        return False

    k = 0

    while True:

        value = k * (4 * k - 3)

        if value == n:
            return True

        if value > n:
            return False

        k += 1


# 60. STAR NUMBERS

def is_star(n):

    if n < 1:
        return False

    k = 1

    while True:

        value = 6 * k * (k - 1) + 1

        if value == n:
            return True

        if value > n:
            return False

        k += 1


# ==================================================
# GET NUMBER CATEGORIES (41–60)
# ==================================================

def get_numbers():

    categories = {}

    categories["Highly Composite Numbers"] = [
        n for n in range(100)
        if is_highly_composite(n)
    ]

    categories["Abundant Numbers"] = [
        n for n in range(100)
        if is_abundant(n)
    ]

    categories["Deficient Numbers"] = [
        n for n in range(100)
        if is_deficient(n)
    ]

    categories["Perfect Numbers"] = [
        n for n in range(100)
        if is_perfect(n)
    ]

    categories["Mersenne Numbers"] = [
        n for n in range(100)
        if is_mersenne(n)
    ]

    categories["Fermat Numbers"] = [
        n for n in range(100)
        if is_fermat(n)
    ]

    categories["Lucas Numbers"] = [
        n for n in range(100)
        if is_lucas(n)
    ]

    categories["Pell Numbers"] = [
        n for n in range(100)
        if is_pell(n)
    ]

    categories["Padovan Numbers"] = [
        n for n in range(100)
        if is_padovan(n)
    ]

    categories["Catalan Numbers"] = [
        n for n in range(100)
        if is_catalan(n)
    ]

    categories["Bell Numbers"] = [
        n for n in range(100)
        if is_bell(n)
    ]

    categories["Motzkin Numbers"] = [
        n for n in range(100)
        if is_motzkin(n)
    ]

    categories["Lazy Caterer's Numbers"] = [
        n for n in range(100)
        if is_lazy_caterer(n)
    ]

    categories["Centered Triangular Numbers"] = [
        n for n in range(100)
        if is_centered_triangular(n)
    ]

    categories["Tetrahedral Numbers"] = [
        n for n in range(100)
        if is_tetrahedral(n)
    ]

    categories["Octagonal Numbers"] = [
        n for n in range(100)
        if is_octagonal(n)
    ]

    categories["Heptagonal Numbers"] = [
        n for n in range(100)
        if is_heptagonal(n)
    ]

    categories["Nonagonal Numbers"] = [
        n for n in range(100)
        if is_nonagonal(n)
    ]

    categories["Decagonal Numbers"] = [
        n for n in range(100)
        if is_decagonal(n)
    ]

    categories["Star Numbers"] = [
        n for n in range(100)
        if is_star(n)
    ]

    return categories

# ==================================================
# SPIRAL GRID
# ==================================================

def generate_spiral():

    visited = []

    row = 4
    col = 4

    visited.append((row, col))

    directions = [
        (0, 1),
        (1, 0),
        (0, -1),
        (-1, 0)
    ]

    step = 1
    direction = 0

    while len(visited) < 100:

        for _ in range(2):

            dr, dc = directions[direction]

            for _ in range(step):

                row += dr
                col += dc

                if 0 <= row < 10 and 0 <= col < 10:

                    if (row, col) not in visited:
                        visited.append((row, col))

            direction = (direction + 1) % 4

        step += 1

    return visited[:100]


# ==================================================
# MAIN SCENE
# ==================================================

class NumberUniverse2(ThreeDScene):

    def construct(self):

        # ==========================================
        # BACKGROUND SETUP
        # ==========================================

        self.camera.background_color = BG_DARK

        background = create_background()

        self.add(background)

        # Reference to radial glow circles

        background_glow = background[1]

        # ==================================
        # LOGO FLOWER
        # ==================================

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

            run_time=0.1
        )


        # ==========================================
        # MAIN GLASS GRID
        # ==========================================

        grid, cells, numbers = self.create_grid()

        self.play(
            FadeIn(grid, scale=0.95),
            run_time=0.1
        )

        self.wait(0.2)


        # ==========================================
        # NUMBER CLASSIFICATION
        # ==========================================

        categories =get_numbers()

        for title, selected_numbers in categories.items():

            color = CATEGORY_COLORS[title]

            self.animate_category(
                title,
                selected_numbers,
                color,
                cells,
                numbers,
                background_glow
            )

        self.wait(0.3)


    # ==================================================
    # MAIN GRID CARD
    # ==================================================

    def create_grid(self):

        cell_size = 0.62

        grid_width = cell_size * 10


        # ------------------------------------------
        # GLASS CARD
        # ------------------------------------------

        glass = RoundedRectangle(
            width=grid_width + 0.35,
            height=grid_width + 0.35,
            corner_radius=0.22,
            stroke_color="#FFFFFF",
            stroke_width=1.5,
            fill_color="#FFFFFF",
            fill_opacity=0.10
        )

        glass.move_to(ORIGIN)


        # ------------------------------------------
        # CARD NEON GLOW
        # ------------------------------------------

        glow = RoundedRectangle(
            width=grid_width + 0.5,
            height=grid_width + 0.5,
            corner_radius=0.25,
            stroke_color="#FF69B4",
            stroke_width=5,
            stroke_opacity=0.25,
            fill_opacity=0
        )

        glow.move_to(ORIGIN)


        grid_group = VGroup(
            glass,
            glow
        )


        # ------------------------------------------
        # SPIRAL NUMBERS
        # ------------------------------------------

        spiral = generate_spiral()

        cells = {}
        numbers = {}

        for number, (row, col) in enumerate(spiral):

            x = (col - 4.5) * cell_size

            y = (4.5 - row) * cell_size

            position = np.array([
                x, y, 0
            ])


            # --------------------------------------
            # GRID CELL
            # --------------------------------------

            cell = Square(
                side_length=cell_size,
                stroke_color="#101010",
                stroke_width=0.8,
                fill_opacity=0
            )

            cell.move_to(position)


            # --------------------------------------
            # NUMBER TEXT
            # --------------------------------------

            text = Text(
                str(number),
                font_size=25,
                color=WHITE,
                weight=BOLD
            )

            text.move_to(position)


            cells[number] = cell
            numbers[number] = text

            grid_group.add(
                cell,
                text
            )

        return grid_group, cells, numbers


    # ==================================================
    # TITLE PANEL
    # ==================================================

    def create_title(self, title, color):

        panel = RoundedRectangle(
            width=8,
            height=0.95,
            corner_radius=0.25,
            stroke_color=color,
            stroke_width=2,
            stroke_opacity=0.8,
            fill_color=color,
            fill_opacity=0.16
        )

        panel.move_to(UP * 4.5)


        text = Text(
            title,
            font_size=36,
            color=WHITE,
            weight=BOLD
        )

        text.move_to(panel)


        title_group = VGroup(
            panel,
            text
        )

        return title_group


    # ==================================================
    # CATEGORY ANIMATION
    # ==================================================

    def animate_category(
        self,
        title,
        selected_numbers,
        color,
        cells,
        numbers,
        background_glow
    ):

        # ------------------------------------------
        # CREATE TITLE
        # ------------------------------------------

        title_panel = self.create_title(
            title,
            color
        )


        # ------------------------------------------
        # NUMBER HIGHLIGHT ANIMATIONS
        # ------------------------------------------

        animations = []

        for number in selected_numbers:

            animations.append(
                cells[number].animate.set_fill(
                    color,
                    opacity=0.85
                )
            )


        # ------------------------------------------
        # RADIAL BACKGROUND COLOR TRANSITION
        # ------------------------------------------

        background_animation = []

        for i, circle in enumerate(background_glow):

            opacity = 0.025 * (1 - i / 30)

            background_animation.append(

                circle.animate.set_fill(
                    color,
                    opacity=opacity
                )

            )


        # ------------------------------------------
        # SHOW CATEGORY
        # ------------------------------------------

        self.play(

            FadeIn(title_panel),

            *animations,

            *background_animation,

            run_time=0.2

        )


        # ------------------------------------------
        # CATEGORY HOLD
        # ------------------------------------------

        self.wait(0.4)


        # ------------------------------------------
        # FADE OUT TITLE AND NUMBER COLORS
        # ------------------------------------------

        fade_animations = [

            FadeOut(title_panel)

        ]

        for number in selected_numbers:

            fade_animations.append(

                cells[number].animate.set_fill(
                    opacity=0
                )

            )


        self.play(

            *fade_animations,

            run_time=0.1

        )