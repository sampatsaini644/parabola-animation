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
# CATEGORY COLORS
# ==================================================

CATEGORY_COLORS = {

    "Natural Numbers": "#FF69B4",
    "Whole Numbers": "#FF1493",
    "Even Numbers": "#9B59FF",
    "Odd Numbers": "#FF4D8D",
    "Prime Numbers": "#00D9FF",
    "Composite Numbers": "#FF4545",
    "Perfect Squares": "#39FF85",
    "Perfect Cubes": "#FFD700",
    "Fibonacci Numbers": "#FF9D42",
    "Triangular Numbers": "#398DFF",
    "Palindrome Numbers": "#E879F9",
    "Multiples of 5": "#FFFF00",
    "Multiples of 3": "#40E0D0",
    "Multiples of 7": "#FF7256",
    "Power of 2": "#A78BFA",
    "Power of 3": "#A3E635",
    "Factorial Numbers": "#FFB347",
    "Harshad Numbers": "#38BDF8",
    "Automorphic Numbers": "#FB7185",
    "Smith Numbers": "#F97316",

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
# NUMBER CLASSIFICATION
# ==================================================

def prime(n):

    if n < 2:
        return False

    for i in range(2, int(n**0.5) + 1):

        if n % i == 0:
            return False

    return True


def divisors_sum(n):

    if n <= 1:
        return 0

    return sum(
        i for i in range(1, n)
        if n % i == 0
    )


def is_perfect_square(n):

    return int(n**0.5)**2 == n


def is_perfect_cube(n):

    return round(n**(1/3))**3 == n


def is_fibonacci(n):

    return (
        is_perfect_square(5*n*n + 4)
        or is_perfect_square(5*n*n - 4)
    )


def is_triangular(n):

    return is_perfect_square(8*n + 1)


def is_harshad(n):

    if n == 0:
        return False

    digit_sum = sum(int(d) for d in str(n))

    return n % digit_sum == 0


def is_automorphic(n):

    return str(n*n).endswith(str(n))


def is_smith(n):

    if n < 4 or prime(n):
        return False

    original_sum = sum(int(d) for d in str(n))

    factor_sum = 0
    temp = n
    divisor = 2

    while temp > 1:

        while temp % divisor == 0:

            factor_sum += sum(
                int(d) for d in str(divisor)
            )

            temp //= divisor

        divisor += 1

    return original_sum == factor_sum


def is_abundant(n):

    return divisors_sum(n) > n


def is_deficient(n):

    return divisors_sum(n) < n


def is_composite(n):

    return n > 1 and not prime(n)


# ==================================================
# GET NUMBER CATEGORIES
# ==================================================

def get_numbers():

    categories = {}

    categories["Natural Numbers"] = [
        n for n in range(100) if n >= 1
    ]

    categories["Whole Numbers"] = list(range(100))

    categories["Even Numbers"] = [
        n for n in range(100) if n % 2 == 0
    ]

    categories["Odd Numbers"] = [
        n for n in range(100) if n % 2 != 0
    ]

    categories["Prime Numbers"] = [
        n for n in range(100) if prime(n)
    ]

    categories["Composite Numbers"] = [
        n for n in range(100) if is_composite(n)
    ]

    categories["Perfect Squares"] = [
        n for n in range(100) if is_perfect_square(n)
    ]

    categories["Perfect Cubes"] = [
        n for n in range(100) if is_perfect_cube(n)
    ]

    categories["Fibonacci Numbers"] = [
        n for n in range(100) if is_fibonacci(n)
    ]

    categories["Triangular Numbers"] = [
        n for n in range(100) if is_triangular(n)
    ]

    categories["Palindrome Numbers"] = [
        n for n in range(100)
        if str(n) == str(n)[::-1]
    ]

    categories["Multiples of 5"] = [
        n for n in range(100) if n % 5 == 0
    ]

    categories["Multiples of 3"] = [
        n for n in range(100) if n % 3 == 0
    ]

    categories["Multiples of 7"] = [
        n for n in range(100) if n % 7 == 0
    ]

    categories["Power of 2"] = [
        n for n in range(100)
        if n in [1, 2, 4, 8, 16, 32, 64]
    ]

    categories["Power of 3"] = [
        n for n in range(100)
        if n in [1, 3, 9, 27, 81]
    ]

    categories["Factorial Numbers"] = [
        1, 2, 6, 24
    ]

    categories["Harshad Numbers"] = [
        n for n in range(100) if is_harshad(n)
    ]

    categories["Automorphic Numbers"] = [
        n for n in range(100) if is_automorphic(n)
    ]

    categories["Smith Numbers"] = [
        n for n in range(100) if is_smith(n)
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

class NumberUniverse(ThreeDScene):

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

        categories = get_numbers()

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
            width=6.5,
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