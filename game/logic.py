import random
import pygame
from .config import *
from .entities import Tank, Bullet


class Game:
    def __init__(self):
        self.field = pygame.Rect(0, 0, WIDTH, HEIGHT)
        self.player = Tank(WIDTH // 2 - CELL // 2, HEIGHT - CELL * 2, PLAYER_COLOR)
        self.enemies = []
        self.bullets = []
        self.score = 0
        self.spawn_timer = 0
        self.running = True

    def spawn_enemy(self):
        x = random.randint(0, WIDTH - CELL)
        self.enemies.append(Tank(x, 0, ENEMY_COLOR))

    def player_shoot(self):
        cx, cy = self.player.rect.center
        if self.player.dir == "up":
            b = Bullet(cx, self.player.rect.top - 6, 0, -BULLET_SPEED, "player")
        elif self.player.dir == "down":
            b = Bullet(cx, self.player.rect.bottom, 0, BULLET_SPEED, "player")
        elif self.player.dir == "left":
            b = Bullet(self.player.rect.left - 6, cy, -BULLET_SPEED, 0, "player")
        else:
            b = Bullet(self.player.rect.right, cy, BULLET_SPEED, 0, "player")
        self.bullets.append(b)

    def update(self, keys):
        # движение игрока
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.player.dir = "left"; self.player.move(-PLAYER_SPEED, 0, self.field)
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.player.dir = "right"; self.player.move(PLAYER_SPEED, 0, self.field)
        elif keys[pygame.K_UP] or keys[pygame.K_w]:
            self.player.dir = "up"; self.player.move(0, -PLAYER_SPEED, self.field)
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.player.dir = "down"; self.player.move(0, PLAYER_SPEED, self.field)

        # спавн врагов
        self.spawn_timer += 1
        if self.spawn_timer >= 90:
            self.spawn_timer = 0
            self.spawn_enemy()

        # движение врагов вниз
        for e in self.enemies:
            e.dir = "down"
            e.move(0, ENEMY_SPEED, self.field)

        # обновление пуль и проверка попаданий
        for b in self.bullets[:]:
            b.update()
            if not self.field.contains(b.rect):
                self.bullets.remove(b)
                continue
            if b.owner == "player":
                for e in self.enemies[:]:
                    if e.alive and b.rect.colliderect(e.rect):
                        e.alive = False
                        self.enemies.remove(e)
                        self.bullets.remove(b)
                        self.score += 1
                        break

        # враги дошли до базы/игрока — поражение
        for e in self.enemies:
            if e.rect.colliderect(self.player.rect):
                self.running = False

    def draw(self, surface):
        surface.fill(BG_COLOR)
        # сетка поля
        for x in range(0, WIDTH, CELL):
            pygame.draw.line(surface, (40, 40, 40), (x, 0), (x, HEIGHT))
        for y in range(0, HEIGHT, CELL):
            pygame.draw.line(surface, (40, 40, 40), (0, y), (WIDTH, y))

        self.player.draw(surface)
        for e in self.enemies:
            e.draw(surface)
        for b in self.bullets:
            b.draw(surface)

        font = pygame.font.SysFont("Arial", 20)
        score_text = font.render(f"Score: {self.score}", True, (255, 255, 255))
        surface.blit(score_text, (10, 10))