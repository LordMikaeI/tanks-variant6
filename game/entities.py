import pygame
from .config import *


class Tank:
    def __init__(self, x, y, color):
        self.rect = pygame.Rect(x, y, CELL, CELL)
        self.color = color
        self.dir = "up"
        self.alive = True

    def move(self, dx, dy, bounds):
        self.rect.x += dx
        self.rect.y += dy
        self.rect.clamp_ip(bounds)

    def draw(self, surface):
        if self.alive:
            pygame.draw.rect(surface, self.color, self.rect)
            # «дуло» — маленький прямоугольник по направлению
            nozzle = self.rect.copy()
            if self.dir == "up":
                nozzle = pygame.Rect(self.rect.centerx - 4, self.rect.top - 8, 8, 10)
            elif self.dir == "down":
                nozzle = pygame.Rect(self.rect.centerx - 4, self.rect.bottom - 2, 8, 10)
            elif self.dir == "left":
                nozzle = pygame.Rect(self.rect.left - 8, self.rect.centery - 4, 10, 8)
            elif self.dir == "right":
                nozzle = pygame.Rect(self.rect.right - 2, self.rect.centery - 4, 10, 8)
            pygame.draw.rect(surface, self.color, nozzle)


class Bullet:
    def __init__(self, x, y, dx, dy, owner):
        self.rect = pygame.Rect(x, y, 6, 6)
        self.dx = dx
        self.dy = dy
        self.owner = owner  # 'player' | 'enemy'

    def update(self):
        self.rect.x += self.dx
        self.rect.y += self.dy

    def draw(self, surface):
        pygame.draw.rect(surface, BULLET_COLOR, self.rect)