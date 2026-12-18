import pygame
from game.config import WIDTH, HEIGHT, FPS
from game.logic import Game


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Танчики (вариант 6)")
    clock = pygame.time.Clock()
    game = Game()

    running = True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game.player_shoot()

        keys = pygame.key.get_pressed()
        game.update(keys)
        game.draw(screen)

        if not game.running:
            font = pygame.font.SysFont("Arial", 40)
            text = font.render("GAME OVER", True, (255, 80, 80))
            screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - 20))
            pygame.display.flip()
            pygame.time.delay(2000)
            running = False
            continue

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()