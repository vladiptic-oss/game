import pygame
from .settings import GRAVITY, PLAYER_SPEED, JUMP_SPEED, CYAN, WHITE, RED


class Player:
    """Готовая заготовка: движение, прыжок и столкновения уже реализованы."""

    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 28, 36)
        self.pos = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.on_ground = False
        self.facing = 1
        self.health = 3
        self.cooldown = 0
        self.invuln = 0

    def update(self, dt, keys, solids):
        self.cooldown = max(0, self.cooldown - dt)
        self.invuln = max(0, self.invuln - dt)

        self.velocity.x = 0
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.velocity.x = -PLAYER_SPEED
            self.facing = -1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.velocity.x = PLAYER_SPEED
            self.facing = 1
        if (keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]) and self.on_ground:
            self.velocity.y = -JUMP_SPEED
            self.on_ground = False

        self.velocity.y += GRAVITY * dt

        self.pos.x += self.velocity.x * dt
        self.rect.x = round(self.pos.x)
        for wall in solids:
            if self.rect.colliderect(wall):
                if self.velocity.x > 0:
                    self.rect.right = wall.left
                elif self.velocity.x < 0:
                    self.rect.left = wall.right
                self.pos.x = self.rect.x

        self.pos.y += self.velocity.y * dt
        self.rect.y = round(self.pos.y)
        self.on_ground = False
        for wall in solids:
            if self.rect.colliderect(wall):
                if self.velocity.y > 0:
                    self.rect.bottom = wall.top
                    self.on_ground = True
                elif self.velocity.y < 0:
                    self.rect.top = wall.bottom
                self.velocity.y = 0
                self.pos.y = self.rect.y

    def take_damage(self, source_x):
        """Возвращает True, только если урон действительно прошёл."""
        if self.invuln > 0:
            return False
        self.health -= 1
        self.invuln = 1.0
        self.velocity.y = -260
        self.on_ground = False
        self.facing = 1 if source_x > self.rect.centerx else -1
        return True

    def draw(self, screen,camera):
        r = camera.apply(self.rect)
        color = WHITE if self.invuln > 0 and int(self.invuln * 12) % 2 == 0 else CYAN
        pygame.draw.rect(screen, color, r, border_radius=7)
        pygame.draw.circle(
            screen, (17, 23, 42), (r.centerx + self.facing * 5, r.y + 11), 3
        )
class Enemy:
    def __init__(self,x,y):
        self.rect = pygame.Rect(x,y,30,32)
        self.direction = 1
        self.health = 7


    def update(self,dt,player,solids):
        distance = player.rect.centerx - self.rect.centerx
        if abs(distance) < 400:
            self.direction = 1 if distance> 0 else -1
            speed = 312
        else:
            speed = 275


        step = round(self.direction*speed*dt)
        if step == 0:
            return

        moved = self.rect.move(step,0)
        if any(moved.colliderect(wall) for wall in solids):
            self.direction *= -1
            return

        probe_x = self.rect.centerx+self.direction*(self.rect.width // 2+2)
        floor_ahead = any(wall.collidepoint(probe_x,self.rect.bottom+2) for wall in solids)
        if not floor_ahead:
            self.direction *= -1
            return

        self.rect.x += step

    def draw(self,screen , camera):
        pygame.draw.rect(screen,RED,camera.apply(self.rect),border_radius=6)

class Projectile:
    def __init__(self,x,y,direction,from_player=True):
        self.rect = pygame.Rect(x,y,16,8)
        self.direction = direction
        self.speed = 720
        self.from_player = from_player
        self.life = 0.7

    def update(self,dt):
        self.rect.x += round(self.direction*self.speed*dt)
        self.life -= dt
    def draw(self,screen,camera):
        color = CYAN if self.from_player else GOLD
        pygame.draw.ellipse(screen,color,camera.apply(self.rect))

