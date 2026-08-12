import pygame
import random
import math
import json
import os

pygame.init()

WIDTH = 1100
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Baby Unicorn World")

clock = pygame.time.Clock()

TITLE = pygame.font.Font(None, 64)
FONT = pygame.font.Font(None, 32)
SMALL = pygame.font.Font(None, 24)

WHITE = (255, 255, 255)
BLACK = (35, 35, 45)

SKY = (180, 225, 255)
NIGHT = (35, 45, 90)

GRASS = (110, 200, 120)
DARK_GRASS = (70, 150, 90)

PINK = (255, 150, 205)
PURPLE = (190, 140, 255)
BLUE = (100, 180, 255)
YELLOW = (255, 225, 80)
GREEN = (100, 210, 120)
BROWN = (150, 100, 70)
ORANGE = (255, 170, 90)

name = ""
started = False
location = "home"

happiness = 10
energy = 10
hunger = 5
health = 10
magic = 5

coins = 30
gems = 0

level = 1
xp = 0

day = 1

inventory = {
    "apple": 3,
    "cake": 0,
    "magic_potion": 0,
    "toy": 0
}

decorations = []

unicorn_x = 550
unicorn_y = 390

velocity_x = 0
velocity_y = 0

jumping = False

animation = 0

particles = []

animals = []

SAVE_FILE = "unicorn_save.json"

class Button:

    def __init__(self, x, y, width, height, text):

        self.rect = pygame.Rect(
            x,
            y,
            width,
            height
        )

        self.text = text

    def draw(self):

        pygame.draw.rect(
            screen,
            WHITE,
            self.rect,
            border_radius=15
        )

        pygame.draw.rect(
            screen,
            PURPLE,
            self.rect,
            3,
            border_radius=15
        )

        text = FONT.render(
            self.text,
            True,
            BLACK
        )

        screen.blit(
            text,
            (
                self.rect.centerx - text.get_width() // 2,
                self.rect.centery - text.get_height() // 2
            )
        )

    def clicked(self, position):

        return self.rect.collidepoint(position)

    def sparkle(x, y):

        for i in range(20):

            particles.append([
                x + random.randint(-50, 50),
                y + random.randint(-50, 50),
                random.randint(3, 8),
                random.randint(30, 70)
        ])


def update_particles():

    for particle in particles[:]:

        particle[1] -= 1
        particle[3] -= 1

        if particle[3] <= 0:

            particles.remove(particle)


def draw_particles():

    for particle in particles:

        pygame.draw.circle(
            screen,
            YELLOW,
            (
                int(particle[0]),
                int(particle[1])
            ),
            particle[2]
        )

def draw_unicorn(x, y):

    bounce = math.sin(animation * 4) * 5

    y += bounce

    tail_wave = math.sin(animation * 6) * 20

    # Tail

    pygame.draw.lines(
        screen,
        PURPLE,
        False,
        [
            (x - 80, y - 10),
            (x - 125, y - 35 + tail_wave),
            (x - 160, y - 10),
            (x - 195, y - 50 + tail_wave)
        ],
        20
    )

    pygame.draw.lines(
        screen,
        PINK,
        False,
        [
            (x - 85, y),
            (x - 130, y - 20 + tail_wave),
            (x - 170, y - 5)
        ],
        8
    )

    # Body

    pygame.draw.ellipse(
        screen,
        WHITE,
        (
            x - 110,
            y - 50,
            220,
            110
        )
    )

    # Walking legs

    leg = math.sin(animation * 8) * 10

    pygame.draw.rect(
        screen,
        WHITE,
        (
            x - 65,
            y + 30 + leg,
            25,
            85
        ),
        border_radius=10
    )

    pygame.draw.rect(
        screen,
        WHITE,
        (
            x + 35,
            y + 30 - leg,
            25,
            85
        ),
        border_radius=10
    )

    # Neck

    pygame.draw.ellipse(
        screen,
        WHITE,
        (
            x + 55,
            y - 115,
            75,
            130
        )
    )

    # Head

    pygame.draw.circle(
        screen,
        WHITE,
        (
            x + 110,
            y - 110
        ),
        65
    )

    # Ear

    pygame.draw.polygon(
        screen,
        PINK,
        [
            (x + 70, y - 150),
            (x + 65, y - 210),
            (x + 100, y - 160)
        ]
    )

    # Horn

    pygame.draw.polygon(
        screen,
        YELLOW,
        [
            (x + 120, y - 155),
            (x + 145, y - 230),
            (x + 155, y - 150)
        ]
    )

    # Mane

    for i in range(8):

        pygame.draw.circle(
            screen,
            PURPLE if i % 2 == 0 else PINK,
            (
                int(x + 40 + i * 17),
                int(
                    y - 160
                    + math.sin(animation * 5 + i) * 6
                )
            ),
            21
        )

    # Eye

    pygame.draw.circle(
        screen,
        BLACK,
        (
            x + 135,
            y - 110
        ),
        9
    )

    # Eye shine

    pygame.draw.circle(
        screen,
        WHITE,
        (
            x + 138,
            y - 113
        ),
        3
    )


def draw_home():

    screen.fill(SKY)

    pygame.draw.circle(
        screen,
        YELLOW,
        (900, 90),
        55
    )

    pygame.draw.rect(
        screen,
        GRASS,
        (
            0,
            450,
            WIDTH,
            250
        )
    )

    # House

    pygame.draw.rect(
        screen,
        PINK,
        (
            80,
            210,
            300,
            240
        )
    )

    # Roof

    pygame.draw.polygon(
        screen,
        PURPLE,
        [
            (50, 220),
            (230, 70),
            (410, 220)
        ]
    )

    # Door

    pygame.draw.rect(
        screen,
        BROWN,
        (
            195,
            330,
            70,
            120
        )
    )

    # Windows

    pygame.draw.rect(
        screen,
        BLUE,
        (
            115,
            280,
            60,
            60
        )
    )

    pygame.draw.rect(
        screen,
        BLUE,
        (
            285,
            280,
            60,
            60
        )
    )

    title = TITLE.render(
        name + "'s Home",
        True,
        PURPLE
    )

    screen.blit(
        title,
        (30, 30)
    )


def draw_forest():

    screen.fill(
        (155, 215, 175)
    )

    pygame.draw.rect(
        screen,
        DARK_GRASS,
        (
            0,
            420,
            WIDTH,
            280
        )
    )

    # Trees

    for x in range(50, WIDTH, 170):

        pygame.draw.rect(
            screen,
            BROWN,
            (
                x,
                260,
                45,
                180
            )
        )

        pygame.draw.circle(
            screen,
            GREEN,
            (
                x + 20,
                230
            ),
            75
        )

    title = TITLE.render(
        "Magical Forest",
        True,
        WHITE
    )

    screen.blit(
        title,
        (30, 30)
    )


def draw_rainbow():

    screen.fill(SKY)

    colors = [
        (255, 80, 80),
        (255, 160, 70),
        (255, 230, 70),
        (100, 210, 120),
        (100, 170, 255),
        (180, 120, 255)
    ]

    for i, color in enumerate(colors):

        pygame.draw.arc(
            screen,
            color,
            (
                150 + i * 18,
                100 + i * 18,
                800 - i * 36,
                550 - i * 36
            ),
            math.pi,
            math.pi * 2,
            18
        )

    title = TITLE.render(
        "Rainbow Valley",
        True,
        PURPLE
    )

    screen.blit(
        title,
        (30, 30)
    )


def draw_castle():

    screen.fill(
        (210, 200, 255)
    )

    pygame.draw.rect(
        screen,
        WHITE,
        (
            350,
            200,
            400,
            300
        )
    )

    pygame.draw.rect(
        screen,
        WHITE,
        (
            270,
            150,
            100,
            350
        )
    )

    pygame.draw.rect(
        screen,
        WHITE,
        (
            730,
            150,
            100,
            350
        )
    )

    pygame.draw.polygon(
        screen,
        PURPLE,
        [
            (260, 160),
            (320, 70),
            (380, 160)
        ]
    )

    pygame.draw.polygon(
        screen,
        PURPLE,
        [
            (720, 160),
            (780, 70),
            (840, 160)
        ]
    )

    title = TITLE.render(
        "Unicorn Castle",
        True,
        PURPLE
    )

    screen.blit(
        title,
        (30, 30)
    )


def draw_shop():

    screen.fill(
        (255, 220, 240)
    )

    title = TITLE.render(
        "Magic Shop",
        True,
        PURPLE
    )

    screen.blit(
        title,
        (30, 30)
    )

    pygame.draw.rect(
        screen,
        WHITE,
        (
            200,
            140,
            700,
            430
        ),
        border_radius=25
    )

    items = [
        ("Apple", 5),
        ("Cake", 10),
        ("Toy", 15),
        ("Potion", 20)
    ]

    for i, item in enumerate(items):

        x = 250 + (i % 2) * 330
        y = 200 + (i // 2) * 160

        pygame.draw.rect(
            screen,
            PINK,
            (
                x,
                y,
                260,
                120
            ),
            border_radius=20
        )

        text = FONT.render(
            item[0] + " - " + str(item[1]) + " coins",
            True,
            BLACK
        )

        screen.blit(
            text,
            (
                x + 20,
                y + 45
            )
        )


star_x = 550
star_y = 300

star_score = 0


def draw_star(x, y):

    points = []

    for i in range(10):

        angle = math.pi / 2 + i * math.pi / 5

        radius = 30 if i % 2 == 0 else 12

        points.append(
            (
                x + math.cos(angle) * radius,
                y - math.sin(angle) * radius
            )
        )

    pygame.draw.polygon(
        screen,
        YELLOW,
        points
    )


def draw_mini_game():

    screen.fill(
        (30, 40, 90)
    )

    title = TITLE.render(
        "Catch the Stars!",
        True,
        WHITE
    )

    screen.blit(
        title,
        (30, 30)
    )

    score = FONT.render(
        "Stars: " + str(star_score),
        True,
        YELLOW
    )

    screen.blit(
        score,
        (30, 100)
    )

    draw_star(
        star_x,
        star_y
    )


def save_game():

    data = {
        "name": name,
        "happiness": happiness,
        "energy": energy,
        "hunger": hunger,
        "health": health,
        "magic": magic,
        "coins": coins,
        "gems": gems,
        "level": level,
        "xp": xp,
        "day": day,
        "inventory": inventory
    }

    with open(
        SAVE_FILE,
        "w"
    ) as file:

        json.dump(
            data,
            file
        )


def load_game():

    global name
    global happiness
    global energy
    global hunger
    global health
    global magic
    global coins
    global gems
    global level
    global xp
    global day
    global inventory

    if not os.path.exists(
        SAVE_FILE
    ):

        return False

    with open(
        SAVE_FILE,
        "r"
    ) as file:

        data = json.load(
            file
        )

    name = data["name"]
    happiness = data["happiness"]
    energy = data["energy"]
    hunger = data["hunger"]
    health = data["health"]
    magic = data["magic"]
    coins = data["coins"]
    gems = data["gems"]
    level = data["level"]
    xp = data["xp"]
    day = data["day"]
    inventory = data["inventory"]

    return True

def save_game():

    data = {
        "name": name,
        "happiness": happiness,
        "energy": energy,
        "hunger": hunger,
        "health": health,
        "magic": magic,
        "coins": coins,
        "gems": gems,
        "level": level,
        "xp": xp,
        "day": day,
        "inventory": inventory
    }

    with open(
        SAVE_FILE,
        "w"
    ) as file:

        json.dump(
            data,
            file
        )


def load_game():

    global name
    global happiness
    global energy
    global hunger
    global health
    global magic
    global coins
    global gems
    global level
    global xp
    global day
    global inventory

    if not os.path.exists(
        SAVE_FILE
    ):

        return False

    with open(
        SAVE_FILE,
        "r"
    ) as file:

        data = json.load(
            file
        )

    name = data["name"]
    happiness = data["happiness"]
    energy = data["energy"]
    hunger = data["hunger"]
    health = data["health"]
    magic = data["magic"]
    coins = data["coins"]
    gems = data["gems"]
    level = data["level"]
    xp = data["xp"]
    day = data["day"]
    inventory = data["inventory"]

    return True

buttons = [
    Button(20, 620, 140, 55, "HOME"),
    Button(170, 620, 150, 55, "FOREST"),
    Button(330, 620, 140, 55, "SHOP"),
    Button(480, 620, 170, 55, "RAINBOW"),
    Button(660, 620, 150, 55, "CASTLE"),
    Button(820, 620, 160, 55, "GAME")
]


running = True

while running:

    dt = clock.tick(60) / 1000

    animation += dt

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.KEYDOWN:

            if not started:

                if event.key == pygame.K_BACKSPACE:

                    name = name[:-1]

                elif event.key == pygame.K_RETURN:

                    if name.strip():

                        started = True

                else:

                    if len(name) < 18:

                        name += event.unicode

            else:

                if event.key == pygame.K_s:

                    save_game()

                if event.key == pygame.K_SPACE:

                    sparkle(
                        unicorn_x,
                        unicorn_y - 100
                    )

                if event.key == pygame.K_e:

                    if location == "forest":

                        coins += random.randint(
                            1,
                            10
                        )

                        sparkle(
                            unicorn_x,
                            unicorn_y
                        )

        if event.type == pygame.MOUSEBUTTONDOWN:

            pos = event.pos

            if not started:

                if start_button.clicked(pos):

                    if name.strip():

                        started = True

            else:

                if buttons[0].clicked(pos):

                    location = "home"

                elif buttons[1].clicked(pos):

                    location = "forest"

                elif buttons[2].clicked(pos):

                    location = "shop"

                elif buttons[3].clicked(pos):

                    location = "rainbow"

                elif buttons[4].clicked(pos):

                    location = "castle"

                elif buttons[5].clicked(pos):

                    location = "game"

                # Mini-game

                if location == "game":

                    distance = math.hypot(
                        pos[0] - star_x,
                        pos[1] - star_y
                    )

                    if distance < 50:

                        star_score += 1

                        coins += 1

                        star_x = random.randint(
                            100,
                            1000
                        )

                        star_y = random.randint(
                            150,
                            500
                        )

                        sparkle(
                            star_x,
                            star_y
                        )

    # --------------------------------------------------
    # FOREST MOVEMENT
    # --------------------------------------------------

    if started and location == "forest":

        keys = pygame.key.get_pressed()

        speed = 250 * dt

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:

            unicorn_x -= speed

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:

            unicorn_x += speed

        if keys[pygame.K_UP] or keys[pygame.K_w]:

            unicorn_y -= speed

        if keys[pygame.K_DOWN] or keys[pygame.K_s]:

            unicorn_y += speed

        unicorn_x = max(
            100,
            min(
                WIDTH - 100,
                unicorn_x
            )
        )

        unicorn_y = max(
            250,
            min(
                480,
                unicorn_y
            )
        )

    # --------------------------------------------------
    # DRAW
    # --------------------------------------------------

    if not started:

        screen.fill(SKY)

        title = TITLE.render(
            "BABY UNICORN WORLD",
            True,
            PURPLE
        )

        screen.blit(
            title,
            (
                WIDTH // 2 -
                title.get_width() // 2,
                100
            )
        )

        prompt = FONT.render(
            "What is your unicorn's name?",
            True,
            BLACK
        )

        screen.blit(
            prompt,
            (
                WIDTH // 2 -
                prompt.get_width() // 2,
                190
            )
        )

        name_box = pygame.Rect(
            300,
            250,
            500,
            65
        )

        pygame.draw.rect(
            screen,
            WHITE,
            name_box,
            border_radius=15
        )

        pygame.draw.rect(
            screen,
            PURPLE,
            name_box,
            4,
            border_radius=15
        )

        text = FONT.render(
            name if name else "Type a name...",
            True,
            BLACK
        )

        screen.blit(
            text,
            (
                320,
                270
            )
        )

        start_button = Button(
            425,
            360,
            250,
            70,
            "START!"
        )

        start_button.draw()

        info = SMALL.render(
            "Press ENTER or click START",
            True,
            BLACK
        )

        screen.blit(
            info,
            (
                WIDTH // 2 -
                info.get_width() // 2,
                450
            )
        )

    else:

        if location == "home":

            draw_home()

            draw_unicorn(
                unicorn_x,
                unicorn_y
            )

        elif location == "forest":

            draw_forest()

            draw_unicorn(
                unicorn_x,
                unicorn_y
            )

        elif location == "shop":

            draw_shop()

        elif location == "rainbow":

            draw_rainbow()

            draw_unicorn(
                550,
                420
            )

        elif location == "castle":

            draw_castle()

            draw_unicorn(
                550,
                420
            )

        elif location == "game":

            draw_mini_game()

        # Navigation

        for button in buttons:

            button.draw()

        # Stats

        stats = SMALL.render(
            "Coins: "
            + str(coins)
            + "   Gems: "
            + str(gems)
            + "   Level: "
            + str(level),
            True,
            BLACK
        )

        screen.blit(
            stats,
            (20, 190)
        )

    update_particles()

    draw_particles()

    pygame.display.flip()

pygame.quit()