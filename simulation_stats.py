"""Live statistics overlay for the simulation."""

import pygame


class StatsMonitor:
    def __init__(self):
        self.font = pygame.font.Font(None, 24)
        self.elapsed = 0.0
        self.visible = True

    def update(self, dt):
        self.elapsed += dt

    def draw(self, surface, world, fps):
        if not self.visible:
            return

        energies = [creature.energy for creature in world.creatures]
        average = f"{sum(energies) / len(energies):.1f}" if energies else "--"
        energy_range = (
            f"{min(energies):.1f} / {max(energies):.1f}" if energies else "-- / --"
        )
        minutes, seconds = divmod(int(self.elapsed), 60)
        lines = [
            "SIMULATION STATS",
            f"Simulation time: {minutes:02d}:{seconds:02d}",
            f"FPS: {fps:.1f}",
            f"Creatures: {len(world.creatures)}",
            f"Food available: {len(world.foods)}",
            f"Average energy: {average}",
            f"Energy min / max: {energy_range}",
            "Tab: hide / show stats",
        ]
        rendered = [self.font.render(line, True, (225, 235, 245)) for line in lines]
        padding, line_height = 14, 27
        panel = pygame.Surface(
            (max(text.get_width() for text in rendered) + padding * 2,
             len(lines) * line_height + padding * 2),
            pygame.SRCALPHA,
        )
        panel.fill((20, 28, 38, 225))
        for index, text in enumerate(rendered):
            panel.blit(text, (padding, padding + index * line_height))
        surface.blit(panel, (12, 12))
