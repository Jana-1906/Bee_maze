from pygame import *
window = display.set_mode((1200, 700))
back = (119, 210, 223)
display.set_caption('Laberinto abejitas')
picture = transform.scale(image.load('fondo_laberinto.jpg'), (1200, 700))

class Pic(sprite.Sprite):
    def __init__(self, picture, width, height, x, y):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(picture), (width, height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def draw_bee(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
        
class Player(Pic):
    def __init__(self, picture, width, height, x, y, speed_x, speed_y):
        Pic.__init__(self, picture, width, height, x, y)
        self.x_speed = speed_x
        self.y_speed = speed_y
    def update(self):
        if little_bee.rect.x <= 1150 and little_bee.x_speed > 0 or little_bee.rect.x >= 0 and little_bee.x_speed < 0:
            self.rect.x += self.x_speed
            walls_toucher = sprite.spritecollide(self, bee_walls, False)
            if self.x_speed > 0:
                for p in walls_toucher:
                    self.rect.right = min(self.rect.right, p.rect.left)
            elif self.x_speed < 0:
                for p in walls_toucher:
                    self.rect.left = max(self.rect.left, p.rect.right)
                
        if little_bee.rect.y <= 650 and little_bee.y_speed > 0 or little_bee.rect.y >= 0 and little_bee.y_speed < 0:
            self.rect.y+= self.y_speed
            walls_toucher = sprite.spritecollide(self, bee_walls, False)
            if self.y_speed > 0:
                for p in walls_toucher:
                    self.rect.bottom = min(self.rect.bottom, p.rect.top)
            if self.y_speed < 0:
                for p in walls_toucher:
                    self.rect.top = max(self.rect.top, p.rect.bottom)
                    
class Enemy(Pic):
    side = 'Left'
    def __init__(self, picture, width, height, x, y, speed):
        Pic.__init__(self, picture, width, height, x, y)
        self.speed = speed
    def enemy_update(self):
        if self.rect.x <= 800:
            self.side = "Right"
        if self.rect.x >= 1100:
            self.side = "Left"
        if self.side == "Left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed
        
little_bee = Player('abejita.png', 110, 200, 10, 100, 0, 0)
wasp = Enemy('Avispa.png', 180, 280, 800, 100, 5)
honey_pot = Pic('Honey_pot.png', 95, 170, 800, 550)
bee_walls_1 = Pic('muro_laberinto_1.png', 170, 360, 600, 200)
bee_walls_2 = Pic('muro_laberinto_2.png', 360, 170, 350, 500)
bee_walls = sprite.Group()
bee_walls.add(bee_walls_1, bee_walls_2)
finish = False
run = True
while run:
    time.delay(50)
    
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_LEFT:
                little_bee.x_speed = -10
            elif e.key == K_RIGHT:
                little_bee.x_speed = 10
            elif e.key == K_UP:
                little_bee.y_speed = -10
            elif e.key == K_DOWN:
                little_bee.y_speed = 10
        elif e.type == KEYUP:
            if e.key == K_LEFT:
                little_bee.x_speed = 0
            elif e.key == K_RIGHT:
                little_bee.x_speed = 0
            elif e.key == K_UP:
                little_bee.y_speed = 0
            elif e.key == K_DOWN:
                little_bee.y_speed = 0
    if not finish:
        window.fill(back)
        bee_walls.draw(window)
        little_bee.draw_bee()
        little_bee.update()
        wasp.draw_bee()
        wasp.enemy_update()
        honey_pot.draw_bee()
        if sprite.collide_rect(little_bee, wasp):
            finish = True
            img = image.load('Game_over.jpeg')
            d = img.get_width()//img.get_height()
            window.fill((255, 255, 255))
            window.blit(transform.scale(img, (1200 *d, 1200)), (0, -200))
        if sprite.collide_rect(little_bee, honey_pot):
            finish = True
            img = image.load('Winner.jpeg')
            d = img.get_width()//img.get_height()
            window.fill((255, 255, 255))
            window.blit(transform.scale(img, (1200 *d, 1200)), (0, -200))
    display.update()