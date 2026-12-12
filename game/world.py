from pathlib import Path
import pygame
from .settings import TILE, BLOCK, BLOCK_EDGE


class World:
    def __init__(self, path):
        rows = Path(path).read_text(encoding="utf-8").splitlines()
        self.rows = [row.rstrip("\n") for row in rows if row.strip()]
        if not self.rows:
            raise ValueError("Карта пустая")
        width = len(self.rows[0])
        if any(len(row) != width for row in self.rows):
            raise ValueError("Все строки карты должны быть одинаковой длины.")

        self.width = width * TILE
        self.height = len(self.rows) * TILE
        self.solids = []
        self.enemy_spawns=[]
        self.crystals = []
        self.player_spawn = (TILE, TILE)

        for y, row in enumerate(self.rows):
            for x, char in enumerate(row):
                if char == "#":
                    self.solids.append(pygame.Rect(x * TILE, y * TILE, TILE, TILE))
                elif char == "P":
                    self.player_spawn = (x * TILE + 5, y * TILE + 2)
                elif char == "E":
                    self.enemy_spawns.append((x*TILE+5,(y+1)*TILE-32))
                elif char == "c":
                    self.crystals.append(pygame.Rect(x*TILE+10,y*TILE+10,20,20))

    def draw(self, screen,camera):
        view = screen.get_rect()
        for rect in self.solids:
            r = camera.apply(rect)
            if not r.colliderect(view):
                continue
            pygame.draw.rect(screen, BLOCK, r, border_radius=5)
            pygame.draw.rect(screen, BLOCK_EDGE, r, 2, border_radius=5)
            pygame.draw.line(screen, (108, 133, 174), r.topleft, (r.right, r.top), 2)
