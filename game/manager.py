from pathlib import Path
import pygame
from .settings import BG, WHITE, GOLD, CYAN, RED
from .world import World
from .entities import Player
from .camera import Camera
from .entities import Player,Enemy,Projectile

ROOT = Path(__file__).resolve().parent.parent
MAP_PATH = ROOT / "assets" / "maps" / "level0.txt"


class GameManager:
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"
    VICTORY="victory"

    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 34)
        self.big_font = pygame.font.Font(None, 64)
        self.state = self.MENU
        self.reset_level()

    def is_victory(self):
        return not self.crystals and not self.enemies

    def reset_level(self):
        self.world = World(MAP_PATH)
        self.player = Player(*self.world.player_spawn)
        self.enemies = [Enemy(x,y) for x,y in self.world.enemy_spawns]
        self.crystals = self.world.crystals[:]
        self.total_crystals = len(self.crystals)
        self.projectiles = []
        self.camera = Camera(self.world.width,self.world.height)

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_ESCAPE:
            if self.state == self.PLAYING:
                self.state = self.PAUSED
            elif self.state == self.PAUSED:
                self.state = self.PLAYING
        elif event.key in (pygame.K_RETURN, pygame.K_SPACE) and self.state == self.MENU:
            self.state = self.PLAYING
        elif event.key == pygame.K_RETURN and self.state in(self.GAME_OVER,self.VICTORY):
            self.reset_level()
            self.state = self.PLAYING
        elif event.key == pygame.K_j and self.state == self.PLAYING:
            if self.player.cooldown <= 0:
                self.projectiles.append(
                    Projectile(self.player.rect.centerx, self.player.rect.centery,self.player.facing)

                )
                self.player.cooldown = 0.28
    def update(self, dt):
        if self.state != self.PLAYING:
            return
        self.player.update(dt, pygame.key.get_pressed(), self.world.solids)
        if self.player.rect.top > self.world.height + 100:
            self.player.health = 0
        if self.player.health <= 0:
            self.state = self.GAME_OVER
        elif self.is_victory():
            self.state = self.VICTORY
        for crystal in self.crystals[:]:
            if self.player.rect.colliderect(crystal):
                self.crystals.remove(crystal)
        for enemy in self.enemies:
            enemy.update(dt,self.player,self.world.solids)
            if enemy.rect.colliderect(self.player.rect):
                if self.player.take_damage(enemy.rect.centerx):
                   enemy.direction *= -1
        self.camera.update(self.player.rect, self.screen.get_size())
        for shot in self.projectiles[:]:
            shot.update(dt)
            if shot.life <= 0 or any (shot.rect.colliderect(wall) for wall in self.world.solids):
                self.projectiles.remove(shot)
            if shot.from_player:

                for enemy in self.enemies[:]:
                    if shot.rect.colliderect(enemy.rect):
                        enemy.health -= 1
                        self.projectiles.remove(shot)
                        if enemy.health <= 0:
                            self.enemies.remove(enemy)
                        break
            elif shot.rect.colliderect(self.player.rect):
                self.player.take_damage(shot.rect.centerx)
                self.projectiles.remove(shot)

    def draw_text(self, text, font, color, center):
        image = font.render(text, True, color)
        self.screen.blit(image, image.get_rect(center=center))

    def draw_world(self):
        self.world.draw(self.screen,self.camera)
        for crystal in self.crystals:
            pygame.draw.circle(self.screen,GOLD,self.camera.apply(crystal).center,10)
        self.player.draw(self.screen,self.camera)
        for enemy in self.enemies:
            enemy.draw(self.screen, self.camera)
        self.player.draw(self.screen,self.camera)
        collected = self.total_crystals - len(self.crystals)
        hud = self.font.render(
            f"Жизни: {max(0,self.player.health)} Кристалыыы: {collected}/{self.total_crystals}",
            True,
            WHITE,
        )
        self.screen.blit(hud,(18,14))
        for shot in self.projectiles:
            shot.draw(self.screen,self.camera)

    def draw(self):
        self.screen.fill(BG)
        if self.state == self.MENU:
            self.draw_text("КРИСТАЛЬНЫЙ СТРАЖ", self.big_font, CYAN, (480, 205))
            self.draw_text("Учебный платформер на Python + Pygame", self.font, WHITE, (480, 270))
            self.draw_text("Enter / Space — начать", self.font, GOLD, (480, 345))
            self.draw_text("A/D — движение   Space — прыжок   Esc — пауза", self.font, WHITE, (480, 410))
            return
        elif self.state == self.VICTORY:
            self.draw_text("ПОБЕДААА! ТЫ НЕ РУИНА", self.big_font,CYAN,(480,270))
            self.draw_text("Enter- сыграть еще раз",self.font,WHITE,(480,335))

        self.draw_world()
        if self.state == self.PAUSED:
            self.draw_text("ПАУЗА", self.big_font, GOLD, (480, 280))
            self.draw_text("Нажми Esc, чтобы продолжить", self.font, WHITE, (480, 335))
        elif self.state == self.GAME_OVER:
            self.draw_text("ИГРА ОКОНЧЕНА", self.big_font, RED, (480, 270))
            self.draw_text("Enter — попробовать снова", self.font, WHITE, (480, 335))
