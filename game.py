import pygame, sys
from settings import *
from sprites import Player, Faller
from audio import Audio

class Game:
    """Manages game states (Menu, Play, Game Over, Win)."""
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 24)
        self.state = "MENU"
        self.reset()

    def reset(self):
        self.score = 0
        self.lives = 3
        self.all_sprites = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()

        self.player = Player()
        self.all_sprites.add(self.player)

        # Spawn 2 enemies (Red) and 1 coin (Green)
        for _ in range(2):
            e = Faller(RED, True)
            self.all_sprites.add(e); self.enemies.add(e)
        c = Faller(GREEN, False)
        self.all_sprites.add(c); self.coins.add(c)

    def run(self):
        while True:
            self.events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if self.state == "MENU" and event.key == pygame.K_SPACE:
                    self.state = "PLAY"
                elif self.state in ["WIN", "LOSE"] and event.key == pygame.K_r:
                    self.reset(); self.state = "PLAY"

    def update(self):
        if self.state != "PLAY": return
        self.all_sprites.update()

        # Coin Collision (Win condition: 5 points)
        if pygame.sprite.spritecollide(self.player, self.coins, True):
            self.score += 1
            Audio.play(800) # High-pitched sound
            if self.score >= 5: self.state = "WIN"
            else:
                c = Faller(GREEN, False)
                self.all_sprites.add(c); self.coins.add(c)

        # Enemy Collision (Loss condition: 0 lives)
        if pygame.sprite.spritecollide(self.player, self.enemies, True):
            self.lives -= 1
            Audio.play(200) # Low-pitched sound
            if self.lives <= 0: self.state = "LOSE"
            else:
                e = Faller(RED, True)
                self.all_sprites.add(e); self.enemies.add(e)

    def draw_text(self, text, x, y, color=WHITE):
        img = self.font.render(text, True, color)
        self.screen.blit(img, (x, y))

    def draw(self):
        self.screen.fill(BLACK)
        
        if self.state == "MENU":
            self.draw_text("MINIMAL GAME", 220, 150)
            self.draw_text("Press SPACE to Start", 200, 200)
        elif self.state == "PLAY":
            self.all_sprites.draw(self.screen)
            self.draw_text(f"Score: {self.score}/5", 10, 10)
            self.draw_text(f"Lives: {self.lives}", 500, 10)
        elif self.state == "WIN":
            self.draw_text("YOU WIN!", 250, 150, GREEN)
            self.draw_text("Press R to Restart", 210, 200)
        elif self.state == "LOSE":
            self.draw_text("GAME OVER", 240, 150, RED)
            self.draw_text("Press R to Restart", 210, 200)
            
        pygame.display.flip()
