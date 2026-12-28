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
# CATEGORY COLORS (21–40)
# ==================================================

CATEGORY_COLORS={

    "Semiprime Numbers": "#FF69B4",

    "Twin Prime Numbers": "#00D9FF",

    "Cousin Prime Numbers": "#FFD700",

    "Sexy Prime Numbers": "#A78BFA",

    "Repdigit Numbers": "#FF8C42",

    "Happy Numbers": "#39FF85",

    "Unhappy Numbers": "#FF4545",

    "Keith Numbers": "#E879F9",

    "Kaprekar Numbers": "#40E0D0",

    "Pronic Numbers": "#FF1493",

    "Pentagonal Numbers": "#398DFF",

    "Hexagonal Numbers": "#F97316",

    "Centered Square Numbers": "#B8FF00",

    "Centered Hexagonal Numbers": "#FF7256",

    "Circular Prime Numbers": "#00FFFF",

    "Emirp Numbers": "#C084FC",

    "Blum Numbers": "#FB7185",

    "Sphenic Numbers": "#38BDF8",

    "Powerful Numbers": "#FACC15",

    "Achilles Numbers": "#22C55E",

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
# NUMBER CLASSIFICATION (21–40)
# ==================================================

def prime(n):

    if n < 2:
        return False

    for i in range(2, int(n**0.5) + 1):

        if n % i == 0:
            return False

    return True


# 21. SEMIPRIME NUMBERS

def is_semiprime(n):

    if n < 4:
        return False

    count = 0
    divisor = 2

    while n > 1:

        while n % divisor == 0:

            count += 1
            n //= divisor

        divisor += 1

    return count == 2


# 22. TWIN PRIME NUMBERS

def is_twin_prime(n):

    if not prime(n):
        return False

    return (
        prime(n - 2)
        or prime(n + 2)
    )


# 23. COUSIN PRIME NUMBERS

def is_cousin_prime(n):

    if not prime(n):
        return False

    return (
        prime(n - 4)
        or prime(n + 4)
    )


# 24. SEXY PRIME NUMBERS

def is_sexy_prime(n):

    if not prime(n):
        return False

    return (
        prime(n - 6)
        or prime(n + 6)
    )


# 25. REPdigit NUMBERS

def is_repdigit(n):

    digits = str(n)

    return len(set(digits)) == 1


# 26. HAPPY NUMBERS

def is_happy(n):

    seen = set()

    while n != 1 and n not in seen:

        seen.add(n)

        n = sum(
            int(digit)**2
            for digit in str(n)
        )

    return n == 1


# 27. UNHAPPY NUMBERS

def is_unhappy(n):

    return not is_happy(n)


# 28. KEITH NUMBERS

def is_keith(n):

    if n < 10:
        return False

    digits = [
        int(d) for d in str(n)
    ]

    sequence = digits.copy()
    length = len(digits)

    while sequence[-1] < n:

        next_number = sum(
            sequence[-length:]
        )

        sequence.append(next_number)

    return sequence[-1] == n


# 29. KAPREKAR NUMBERS

def is_kaprekar(n):

    if n < 1:
        return False

    square = n * n
    digits = len(str(n))

    right = square % (10**digits)
    left = square // (10**digits)

    return left + right == n


# 30. PRONIC NUMBERS

def is_pronic(n):

    if n < 0:
        return False

    for i in range(n + 1):

        if i * (i + 1) == n:
            return True

    return False


# 31. PENTAGONAL NUMBERS

def is_pentagonal(n):

    if n < 0:
        return False

    for i in range(n + 1):

        if i * (3 * i - 1) // 2 == n:
            return True

    return False


# 32. HEXAGONAL NUMBERS

def is_hexagonal(n):

    if n < 0:
        return False

    for i in range(n + 1):

        if i * (2 * i - 1) == n:
            return True

    return False


# 33. CENTERED SQUARE NUMBERS

def is_centered_square(n):

    if n < 1:
        return False

    for i in range(n + 1):

        if 2 * i * (i + 1) + 1 == n:
            return True

    return False


# 34. CENTERED HEXAGONAL NUMBERS

def is_centered_hexagonal(n):

    if n < 1:
        return False

    for i in range(n + 1):

        if 3 * i * (i - 1) + 1 == n:
            return True

    return False


# 35. CIRCULAR PRIME NUMBERS

def is_circular_prime(n):

    if not prime(n):
        return False

    digits = str(n)

    for i in range(len(digits)):

        rotated = digits[i:] + digits[:i]

        if not prime(int(rotated)):
            return False

    return True


# 36. EMIRP NUMBERS

def is_emirp(n):

    if not prime(n):
        return False

    reversed_number = int(str(n)[::-1])

    return (
        reversed_number != n
        and prime(reversed_number)
    )


# 37. BLUM NUMBERS

def is_blum(n):

    if n < 1:
        return False

    factors = []
    temp = n
    divisor = 2

    while divisor * divisor <= temp:

        if temp % divisor == 0:

            factors.append(divisor)
            temp //= divisor

            if temp % divisor == 0:
                return False

        divisor += 1

    if temp > 1:
        factors.append(temp)

    return (
        len(factors) == 2
        and all(prime(p) and p % 4 == 3 for p in factors)
    )


# 38. SPHENIC NUMBERS

def is_sphenic(n):

    if n < 1:
        return False

    factors = []
    temp = n
    divisor = 2

    while divisor * divisor <= temp:

        if temp % divisor == 0:

            factors.append(divisor)
            temp //= divisor

            if temp % divisor == 0:
                return False

        divisor += 1

    if temp > 1:
        factors.append(temp)

    return len(factors) == 3


# 39. POWERFUL NUMBERS

def is_powerful(n):

    if n < 1:
        return False

    temp = n
    divisor = 2

    while divisor * divisor <= temp:

        if temp % divisor == 0:

            count = 0

            while temp % divisor == 0:

                count += 1
                temp //= divisor

            if count < 2:
                return False

        divisor += 1

    return temp == 1 or temp > 1


# 40. ACHILLES NUMBERS

def is_perfect_power(n):

    if n < 1:
        return False

    for power in range(2, n + 1):

        for base in range(2, n + 1):

            value = base ** power

            if value == n:
                return True

            if value > n:
                break

    return False


def is_achilles(n):

    return (
        is_powerful(n)
        and not is_perfect_power(n)
    )


# ==================================================
# GET NUMBER CATEGORIES (21–40)
# ==================================================

def get_numbers():

    categories = {}

    categories["Semiprime Numbers"] = [
        n for n in range(100) if is_semiprime(n)
    ]

    categories["Twin Prime Numbers"] = [
        n for n in range(100) if is_twin_prime(n)
    ]

    categories["Cousin Prime Numbers"] = [
        n for n in range(100) if is_cousin_prime(n)
    ]

    categories["Sexy Prime Numbers"] = [
        n for n in range(100) if is_sexy_prime(n)
    ]

    categories["Repdigit Numbers"] = [
        n for n in range(100) if is_repdigit(n)
    ]

    categories["Happy Numbers"] = [
        n for n in range(100) if is_happy(n)
    ]

    categories["Unhappy Numbers"] = [
        n for n in range(100) if is_unhappy(n)
    ]

    categories["Keith Numbers"] = [
        n for n in range(100) if is_keith(n)
    ]

    categories["Kaprekar Numbers"] = [
        n for n in range(100) if is_kaprekar(n)
    ]

    categories["Pronic Numbers"] = [
        n for n in range(100) if is_pronic(n)
    ]

    categories["Pentagonal Numbers"] = [
        n for n in range(100) if is_pentagonal(n)
    ]

    categories["Hexagonal Numbers"] = [
        n for n in range(100) if is_hexagonal(n)
    ]

    categories["Centered Square Numbers"] = [
        n for n in range(100) if is_centered_square(n)
    ]

    categories["Centered Hexagonal Numbers"] = [
        n for n in range(100) if is_centered_hexagonal(n)
    ]

    categories["Circular Prime Numbers"] = [
        n for n in range(100) if is_circular_prime(n)
    ]

    categories["Emirp Numbers"] = [
        n for n in range(100) if is_emirp(n)
    ]

    categories["Blum Numbers"] = [
        n for n in range(100) if is_blum(n)
    ]

    categories["Sphenic Numbers"] = [
        n for n in range(100) if is_sphenic(n)
    ]

    categories["Powerful Numbers"] = [
        n for n in range(100) if is_powerful(n)
    ]

    categories["Achilles Numbers"] = [
        n for n in range(100) if is_achilles(n)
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

class NumberUniverse1(ThreeDScene):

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