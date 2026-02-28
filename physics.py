import math
import random
from constants import R0, Q10, T0, SPEED_SCALE


def kerkhof_rate(T: float) -> float:
    return R0 * Q10 ** ((T - T0) / 10.0)


def maxwell_speed(T_celsius: float) -> float:
    T_kelvin = max(T_celsius + 273.15, 10.0)
    sigma = SPEED_SCALE * math.sqrt(T_kelvin)
    return random.gauss(0, sigma)


def elastic_collide(a, b):
    dx, dy = a.x - b.x, a.y - b.y
    dist = math.hypot(dx, dy)
    if dist == 0:
        return
    nx, ny = dx / dist, dy / dist
    dvx, dvy = a.vx - b.vx, a.vy - b.vy
    dot = dvx * nx + dvy * ny
    if dot > 0:
        return
    a.vx -= dot * nx
    a.vy -= dot * ny
    b.vx += dot * nx
    b.vy += dot * ny
    overlap = 2 * a.radius - dist + 0.5
    a.x += nx * overlap / 2
    a.y += ny * overlap / 2
    b.x -= nx * overlap / 2
    b.y -= ny * overlap / 2
