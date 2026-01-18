from pygame import *

init()

window = display.set_mode((700, 500))
display.set_caption("Ping-Pong")
fps = time.Clock()

bg = transform.scale(image.load("bg.png"), (700, 500))

font_game = font.Font(None, 80)

class GameSprite(sprite.Sprite):
    def __init__(self, img, x, y, speed):
        super().__init__()
        self.image = transform.scale(image.load(img), (65, 120))
        self.speed = speed
        self.rect = self.image.get_rect(topleft=(x, y))

    def reset(self):
        window.blit(self.image, self.rect)

class Player1(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.bottom < 500:
            self.rect.y += self.speed

class Player2(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.bottom < 500:
            self.rect.y += self.speed

class Ball(GameSprite):
    def __init__(self, img, x, y, speed_x, speed_y):
        super().__init__(img, x, y, 0)
        self.image = transform.scale(image.load(img), (50, 50))
        self.rect = self.image.get_rect(center=(x, y))
        self.speed_x = speed_x
        self.speed_y = speed_y

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if self.rect.top <= 0 or self.rect.bottom >= 500:
            self.speed_y *= -1


player1 = Player1("shield.png", 30, 200, 5)
player2 = Player2("shield.png", 600, 200, 5)
ball = Ball("ball.png", 350, 250, 4, 2)

game_over = False
winner_text = ""

run = True
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False

    window.blit(bg, (0, 0))

    if not game_over:
        player1.update()
        player2.update()
        ball.update()

        if sprite.collide_rect(ball, player1) or sprite.collide_rect(ball, player2):
            ball.speed_x *= -1

        # ===== CEK MENANG / KALAH =====
        if ball.rect.left <= 0:
            winner_text = "PLAYER 2 WINS!"
            game_over = True

        if ball.rect.right >= 700:
            winner_text = "PLAYER 1 WINS!"
            game_over = True

    player1.reset()
    player2.reset()
    ball.reset()

    # ===== TAMPILKAN TEKS =====
    if game_over:
        text = font_game.render(winner_text, True, (255, 255, 255))
        window.blit(text, (180, 220))

    display.update()
    fps.tick(60)

quit()









# from pygame import *

# init()

# window = display.set_mode((700, 500))
# display.set_caption("Ping-Pong")
# fps = time.Clock()

# bg = transform.scale(image.load("bg.png"), (700, 500))

# class GameSprite(sprite.Sprite):
#     def __init__(self, img, x, y, speed):
#         super().__init__()
#         self.image = transform.scale(image.load(img), (65, 120))
#         self.speed = speed
#         self.rect = self.image.get_rect(topleft=(x, y))

#     def reset(self):
#         window.blit(self.image, self.rect)

# class Player1(GameSprite):
#     def update(self):
#         keys = key.get_pressed()
#         if keys[K_UP] and self.rect.top > 0:
#             self.rect.y -= self.speed
#         if keys[K_DOWN] and self.rect.bottom < 500:
#             self.rect.y += self.speed

# class Player2(GameSprite):
#     def update(self):
#         keys = key.get_pressed()
#         if keys[K_w] and self.rect.top > 0:
#             self.rect.y -= self.speed
#         if keys[K_s] and self.rect.bottom < 500:
#             self.rect.y += self.speed

# player1 = Player1("shield.png", 30, 200, 5)
# player2 = Player2("shield.png", 600, 200, 5)

# run = True
# while run:
#     for e in event.get():
#         if e.type == QUIT:
#             run = False

#     window.blit(bg, (0, 0))

#     player1.update()
#     player2.update()
#     player1.reset()
#     player2.reset()

#     display.update()
#     fps.tick(60)

# quit()









