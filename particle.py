import math
import pygame
from constants import RADIUS, REACTANT_COLOR, PRODUCT_COLOR, GLOW_REACT, GLOW_PROD
from physics import maxwell_speed


class Particle:
    def __init__(self, x, y, T):
        self.x, self.y = float(x), float(y)
        self.vx = maxwell_speed(T)
        self.vy = maxwell_speed(T)
        self.is_product = False
        self.glow_timer = 0
        self.radius = RADIUS

    def rescale_velocity(self, T_old, T_new):
        ratio = math.sqrt(max(T_new + 273.15, 10) / max(T_old + 273.15, 10))
        self.vx *= ratio
        self.vy *= ratio

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.glow_timer = max(0, self.glow_timer - 1)

    def bounce_walls(self, left, top, right, bottom):
        if self.x - RADIUS < left:
            self.x = left + RADIUS
            self.vx = abs(self.vx)
        if self.x + RADIUS > right:
            self.x = right - RADIUS
            self.vx = -abs(self.vx)
        if self.y - RADIUS < top:
            self.y = top + RADIUS
            self.vy = abs(self.vy)
        if self.y + RADIUS > bottom:
            self.y = bottom - RADIUS
            self.vy = -abs(self.vy)

    @property
    def color(self):
        if self.glow_timer > 0:
            return GLOW_PROD if self.is_product else GLOW_REACT
        return PRODUCT_COLOR if self.is_product else REACTANT_COLOR

    def draw(self, surf):
        if self.glow_timer > 0:
            alpha = min(255, self.glow_timer * 12)
            glow_surf = pygame.Surface((RADIUS * 4, RADIUS * 4), pygame.SRCALPHA)
            gc = GLOW_PROD if self.is_product else GLOW_REACT
            pygame.draw.circle(glow_surf, (*gc, alpha), (RADIUS * 2, RADIUS * 2), RADIUS * 2)
            surf.blit(glow_surf, (int(self.x) - RADIUS * 2, int(self.y) - RADIUS * 2))
        pygame.draw.circle(surf, self.color, (int(self.x), int(self.y)), RADIUS)
        pygame.draw.circle(surf, (255, 255, 255, 80), (int(self.x) - 2, int(self.y) - 2), max(1, RADIUS // 3))
