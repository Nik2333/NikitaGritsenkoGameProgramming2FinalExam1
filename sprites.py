import pygame, random, math
from settings import *

class Player(pygame.sprite.Sprite):
    "The player is a white square"
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.rect = self.image.get_rect(center=(WIDTH//2, HEIGHT - 50))
        self.time = 0

    def update(self):
        # Movement controls (Left / Right)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:  self.rect.x -= 5
        if keys[pygame.K_RIGHT]: self.rect.x += 5
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

        # Minimal animation: change color using a sine wave
        self.time += 0.1
        color_val = int(155 + math.sin(self.time) * 100)
        self.image.fill((color_val, color_val, color_val))

class Faller(pygame.sprite.Sprite):
    "An object falling from somewhere"
    def __init__(self, color, is_enemy):
        super().__init__()
        self.is_enemy = is_enemy
        self.image = pygame.Surface((20, 20))
        self.image.fill(color)
        self.rect = self.image.get_rect(x=random.randint(0, WIDTH-20), y=random.randint(-100, -20))

    def update(self):
        self.rect.y += 4
        if self.rect.top > HEIGHT: # If it leaves the screen, reset it back to the top
            self.rect.y = random.randint(-100, -20)
            self.rect.x = random.randint(0, WIDTH-20)
