import math
import random
import collections
from constants import T0, T_MIN, T_MAX, N_PARTICLES, RADIUS, SIM_W, HEIGHT
from physics import kerkhof_rate, elastic_collide
from collision import get_collisions
from particle import Particle


class Simulation:
    def __init__(self):
        self.temperature = T0
        self.particles = []
        self.reactions = 0
        self.rate_history = collections.deque(maxlen=300)
        self._reaction_bucket = 0
        self._bucket_timer = 0
        self.box = (10, 10, SIM_W - 10, HEIGHT - 10)
        self._spawn_particles(N_PARTICLES)

    def _spawn_particles(self, n):
        left, top, right, bottom = self.box
        for _ in range(n):
            for _ in range(100):
                x = random.uniform(left + RADIUS + 5, right - RADIUS - 5)
                y = random.uniform(top + RADIUS + 5, bottom - RADIUS - 5)
                if all(math.hypot(x - p.x, y - p.y) > 2 * RADIUS + 2 for p in self.particles):
                    self.particles.append(Particle(x, y, self.temperature))
                    break

    def set_temperature(self, T):
        old_T = self.temperature
        self.temperature = max(T_MIN, min(T_MAX, T))
        for p in self.particles:
            p.rescale_velocity(old_T, self.temperature)

    def add_particles(self, n=10):
        self._spawn_particles(n)

    def remove_particles(self, n=10):
        for _ in range(min(n, len(self.particles))):
            self.particles.pop()

    def reset(self):
        self.particles = []
        self.reactions = 0
        self.rate_history.clear()
        self._reaction_bucket = 0
        self._bucket_timer = 0
        self._spawn_particles(N_PARTICLES)

    def update(self, dt_ms):
        left, top, right, bottom = self.box
        rate = kerkhof_rate(self.temperature)

        for p in self.particles:
            p.update()
            p.bounce_walls(left, top, right, bottom)

        rev_prob = 0.0002
        for p in self.particles:
            if p.is_product and random.random() < rev_prob:
                p.is_product = False
                p.glow_timer = 15

        pairs = get_collisions(self.particles, left, top)
        for a, b in pairs:
            elastic_collide(a, b)
            if a.is_product == b.is_product and not a.is_product:
                if random.random() < rate:
                    target = random.choice([a, b])
                    target.is_product = True
                    target.glow_timer = 25
                    self._reaction_bucket += 1
                    self.reactions += 1

        self._bucket_timer += dt_ms
        if self._bucket_timer >= 1000:
            smoothed = self._reaction_bucket * (1000 / self._bucket_timer)
            self.rate_history.append(smoothed)
            self._reaction_bucket = 0
            self._bucket_timer = 0

    @property
    def n_reactants(self):
        return sum(1 for p in self.particles if not p.is_product)

    @property
    def n_products(self):
        return sum(1 for p in self.particles if p.is_product)

    @property
    def current_rate(self):
        return self.rate_history[-1] if self.rate_history else 0.0
