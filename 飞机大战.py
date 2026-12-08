import pygame as pg
import random as ra

# 游戏初始化
pg.init()

# 窗口大小
a = 600
b = 800
screen = pg.display.set_mode((a, b))
pg.display.set_caption("飞机大战")

# 帧率大小
clock = pg.time.Clock()

# 背景音乐
pg.mixer.music.load('music/背景音乐.wav')
pg.mixer.music.play()

# 自动开火
AUTO_FIRE_EVENT = pg.USEREVENT + 1
pg.time.set_timer(AUTO_FIRE_EVENT,200)

# 飞机建模
class Player(pg.sprite.Sprite):
    def __init__(self):
        super().__init__()
        original_image = pg.image.load('images/ae4e8052219a3ab0f87be58fbdc7f83f.jpg')
        self.image = pg.transform.rotozoom(original_image,0,0.2)
        self.rect = self.image.get_rect()
        self.rect.centerx = a // 2
        self.rect.bottom = b - 20
        self.speed = 6
    
     # 键盘移动
    def update(self):
        keys = pg.key.get_pressed()
        if keys[pg.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pg.K_RIGHT] and self.rect.right < b:
            self.rect.x += self.speed
        if keys[pg.K_UP] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[pg.K_DOWN] and self.rect.bottom < b:
            self.rect.y += self.speed
    # 射击
    def shoot(self):
        bullet = Bullet(self.rect.centerx, self.rect.top)
        all_sprites.add(bullet)
        bullets.add(bullet)

# 子弹建模
class Bullet(pg.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pg.Surface((6, 18))
        self.image.fill("red")
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed = -10
    #子弹命中
    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0:
            self.kill()

# 敌机
class Enemy(pg.sprite.Sprite):
    def __init__(self):
        super().__init__()
        original_image = pg.image.load('images/ae4e8052219a3ab0f87be58fbdc7f83f.jpg')
        self.image = pg.transform.rotozoom(original_image,180,0.2)
        self.rect = self.image.get_rect()
        self.rect.x = ra.randint(0, a - self.rect.width)
        self.rect.y = ra.randint(-100, -40)
        self.speed = ra.randint(3, 4)

    def update(self):
        self.rect.y += self.speed
        # 飞出屏幕重新生成
        if self.rect.top > b:
            self.rect.x = ra.randint(0, a - self.rect.width)
            self.rect.y = ra.randint(-100, -40)
            self.speed = ra.randint(3, 6)

# 精灵分组
all_sprites = pg.sprite.Group()
bullets = pg.sprite.Group()
enemies = pg.sprite.Group()

player = Player()
all_sprites.add(player)

# 生成敌机
for _ in range(6):
    enemy = Enemy()
    all_sprites.add(enemy)
    enemies.add(enemy)

score = 0
font = pg.font.Font(None, 36)
game_over = False

# 游戏主循环
is_Running = False
while not is_Running:
    clock.tick(60)

    # 事件监听
    for ev in pg.event.get():
        if ev.type == pg.QUIT:
            is_Running = True
        # 自动发射子弹
        if ev.type == AUTO_FIRE_EVENT:
                player.shoot()
                #R键重新开始游戏
                if ev.type == pg.KEYDOWN and ev.key == pg.K_r and game_over:
                    game_over = False
                    score = 0
                    player.rect.centerx = a // 2
                    player.rect.bottom = b - 20

                # 清空旧敌机，重新生成
                    for e in enemies:
                        e.kill()
                    for _ in range(6):
                        e = Enemy()
                        all_sprites.add(e)
                        enemies.add(e)

    if not game_over:
        all_sprites.update()

        # 子弹碰撞敌机
        hit_enemies = pg.sprite.groupcollide(enemies, bullets, True, True)
        for _ in hit_enemies:
            score += 10
            new_enemy = Enemy()
            all_sprites.add(new_enemy)
            enemies.add(new_enemy)

        # 玩家撞上敌机 → 游戏结束
        if pg.sprite.spritecollide(player, enemies, False):
            game_over = True

    # 绘制画面
    img = pg.image.load('images/3a9f7068d811eea35d683d70259aa73d.jpg')
    screen.blit(img,(0,0))
    all_sprites.draw(screen)

    # 绘制分数
    score_surface = font.render(f"Score: {score}", True, "white")
    screen.blit(score_surface, (10, 10))

    # 游戏结束提示
    if game_over:
        over_surface = font.render("GAME OVER! Press R to restart", True, "red")
        screen.blit(over_surface, (a // 2 - 180, b // 2))

    pg.display.flip()

pg.quit()
