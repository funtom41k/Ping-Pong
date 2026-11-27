from pygame import *
from random import shuffle

w, h = 700, 500

pingWin = display.set_mode((w, h))

display.set_caption('Ping-Pong')

clock = time.Clock()
game = True
finish = False
FPS = 60

table = transform.scale(image.load('table.png'), (w, h))

blue_score = 0
red_score = 0

font.init()
font_score = font.SysFont('Verdana', 60)
font_win = font.SysFont('Verdana', 47)

class GameSprite(sprite.Sprite):
    def __init__(self, file_name, x, y, width, height, speed):
        super().__init__()
        self.image = transform.scale(image.load(file_name), (width, height))
        self.rect = self.image.get_rect()
        self.width = width
        self.height = height
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def reset(self):
        pingWin.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update1(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < h - self.height:
            self.rect.y += self.speed
    def update2(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < h - self.height:
            self.rect.y += self.speed

class Ball(GameSprite):
    def __init__(self, file_name, x, y, width, height, speed):
        super().__init__(file_name, x, y, width, height, speed)
        self.s = [1, -1]
        shuffle(self.s)
        self.speed_x = speed*self.s[0]
        shuffle(self.s)
        self.speed_y = speed*self.s[0]
        self.normal_speed = speed
    def update(self):
        global blue_score, red_score
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        if sprite.collide_rect(self, red):
            self.speed *= 1.1
            self.speed_x = self.speed
        if sprite.collide_rect(self, blue):
            self.speed *= 1.1
            self.speed_x = -self.speed
        if self.rect.y < 0 or self.rect.y > h-self.width:
            self.speed_y *= -1
        if self.rect.x < -self.width:
            blue_score += 1
            self.rect.x, self.rect.y = w//2-ball_size//2, h//2-ball_size//2
            self.speed_x = self.normal_speed
            self.speed = self.normal_speed
        if self.rect.x > w:
            red_score += 1
            self.rect.x, self.rect.y = w//2-ball_size//2, h//2-ball_size//2
            self.speed_x = -self.normal_speed
            self.speed = self.normal_speed

rocket_w, rocket_h = w//25, h//6
ball_size = h//12
red = Player('red.png', rocket_w, h//2-rocket_h//2, rocket_w, rocket_h, h//50)
blue = Player('blue.png', w - rocket_w*2, h//2-rocket_h//2, rocket_w, rocket_h, h//50)
ball = Ball('ball.png', w//2-ball_size//2, h//2-ball_size//2, ball_size, ball_size, h//125)
win_text = font_win.render('', True, (0, 0, 255))
w_t = 0

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    pingWin.blit(table, (0, 0))
    red_text = font_score.render(str(red_score), True, (255, 0, 0))
    blue_text = font_score.render(str(blue_score), True, (0, 0, 255))
    pingWin.blit(red_text, (w//2.4, ball_size//3))
    pingWin.blit(blue_text, (w//1.88, ball_size//3))
    if not finish:
        ball.reset()
        blue.update2()
        red.update1()
        ball.update()
        blue.reset()
        red.reset()
        if red_score == 12:
            win_text = font_win.render('Победила красная ракетка!', True, (255, 0, 0))
            w_t = 12
            finish = True
        if blue_score == 12:
            win_text = font_win.render('Победила синяя ракетка!', True, (0, 0, 255))
            w_t = 41
            finish = True
    else:
        pingWin.blit(win_text, (w_t, h//2-50))

    display.update()
    clock.tick(FPS)