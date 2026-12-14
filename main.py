"""Run the artificial life simulation."""

import pygame
from world import World
from simulation_stats import StatsMonitor

WIDTH, HEIGHT = 1440, 1200

FPS = 60
BACKGROUND_COLOR = (15, 20, 25)


def main():
    pygame.init()
    try:
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Artificial Life Simulator")
        clock = pygame.time.Clock()
        world = World(WIDTH, HEIGHT)
        stats = StatsMonitor()
        running = True

        ## spawnning
        # spawn creature
        world.spawn_creature()

        while running:
            # Limit large jumps after a pause or while dragging the window.
            dt = min(clock.tick(FPS) / 1000.0, 0.1)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_TAB:
                    stats.visible = not stats.visible
            if not running:
                break
            world.update(dt)
            stats.update(dt)
            screen.fill(BACKGROUND_COLOR)
            world.draw(screen)
            stats.draw(screen, world, clock.get_fps())
            pygame.display.flip()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
