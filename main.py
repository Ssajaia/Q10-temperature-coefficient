import math
import sys
import pygame

from constants import WIDTH, HEIGHT, SIM_W, PANEL_W, FPS, BG_COLOR, T_MIN, T_MAX
from simulation import Simulation
from renderer import draw_simulation_box, draw_panel


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Kerkhof's Law - Physics Simulation")
    clock = pygame.time.Clock()

    font_lg = pygame.font.SysFont("monospace", 22, bold=True)
    font_md = pygame.font.SysFont("monospace", 16)
    font_sm = pygame.font.SysFont("monospace", 12)
    font_xl = pygame.font.SysFont("monospace", 32, bold=True)
    fonts = (font_lg, font_md, font_sm, font_xl)

    sim = Simulation()

    PANEL_X = SIM_W
    slider_rect = (PANEL_X + 20, HEIGHT - 90, PANEL_W - 40, 30)
    dragging_slider = False

    running = True
    while running:
        dt_ms = clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_q, pygame.K_ESCAPE):
                    running = False
                elif event.key == pygame.K_r:
                    sim.reset()
                elif event.key == pygame.K_UP:
                    sim.set_temperature(sim.temperature + 1)
                elif event.key == pygame.K_DOWN:
                    sim.set_temperature(sim.temperature - 1)
                elif event.key in (pygame.K_PLUS, pygame.K_EQUALS, pygame.K_KP_PLUS):
                    sim.add_particles(10)
                elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    sim.remove_particles(10)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                sx, sy, sw, sh = slider_rect
                frac = (sim.temperature - T_MIN) / (T_MAX - T_MIN)
                tx = sx + int(sw * frac)
                ty = sy + sh // 2
                if math.hypot(mx - tx, my - ty) < 18:
                    dragging_slider = True
            elif event.type == pygame.MOUSEBUTTONUP:
                dragging_slider = False
            elif event.type == pygame.MOUSEMOTION and dragging_slider:
                mx, _ = event.pos
                sx, _, sw, _ = slider_rect
                frac = max(0.0, min(1.0, (mx - sx) / sw))
                sim.set_temperature(T_MIN + frac * (T_MAX - T_MIN))

        sim.update(dt_ms)

        screen.fill(BG_COLOR)
        draw_simulation_box(screen, sim)
        draw_panel(screen, sim, fonts, slider_rect, PANEL_X)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
