from pygame import *
class Game_playe(sprite.Sprite):
    def __init__(self, play_image, play_x, play_y, player_speed, x_player, y_player):
        super().__init__()
        self.image = transform.scale(image.load(play_image), (x_player, y_player))        
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = play_x
        self.rect.y = play_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(Game_playe):
    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < 1000 - 100:
            self.rect.y += self.speed
    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 1000 - 100:
            self.rect.y += self.speed
window = display.set_mode((1000, 800))
display.set_caption('')
clock = time.Clock()
real_score = 0 
font.init()
font1 = font.Font(None, 36)
lost = 0
FPS = 77
background = transform.scale(image.load('galaxy.jpg'), (1000, 800))
mixer.init()
mixer.music. load('space.ogg')
mixer.music.play()
mixer.music.set_volume(0.3)
l_wall = Player('player.png', 10, 400, 5,20,200)
r_wall = Player('player.png', 980, 400, 5,20,200)
ball = Player('ball.png', 500, 400, 7, 30,30)
speed_x = 3
speed_y = 3 
lose1 = font1.render('PLAYER 1 LOSE!', True, (180,0,0))
lose2 = font1.render('PLAYER 2 LOSE!', True, (180,0,0))
game = True
while game:
    window.blit(background, (0, 0))
    for e in event.get():
        if e.type == QUIT:
            game = False
    l_wall.update_l()
    r_wall.update_r()
    l_wall.reset()
    r_wall.reset()
    ball.reset()
    ball.rect.x += speed_x
    ball.rect.y += speed_y
    if ball.rect.y < 0 or ball.rect.y > 800-30:
        speed_y*= -1
    if sprite.collide_rect(l_wall,ball) or sprite.collide_rect(r_wall,ball):
        speed_x *= -1
    if ball.rect.x < 0:
        window.blit(lose1, (200,200))
        ssgame = False
    if ball.rect.x > 1000:
        window.blit(lose2,(200,200))
        game = False
    display.update()
    clock.tick(FPS)
