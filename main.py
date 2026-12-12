import pygame
from game.manager import GameManager
from game.settings import WIDTH, HEIGHT


def main():
    pygame.init()
    pygame.display.set_caption("Кристальный страж — учебный платформер")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    game = GameManager(screen)
    running = True
    while running:
        dt = min(clock.tick(60) / 1000, 0.033)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            game.handle_event(event)
        game.update(dt)
        game.draw()
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()
