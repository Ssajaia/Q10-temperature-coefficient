import pygame
from constants import (
    SIM_W, HEIGHT, PANEL_W, WIDTH,
    SIM_BG, GRID_COLOR, PANEL_BG,
    TEXT_COLOR, DIM_TEXT, REACTANT_COLOR, PRODUCT_COLOR,
    GRAPH_LINE, GRAPH_DOT, SLIDER_BG, SLIDER_FG,
    T_MIN, T_MAX, T0, R0, Q10
)
from physics import kerkhof_rate


def temperature_to_color(T):
    frac = (T - T_MIN) / (T_MAX - T_MIN)
    r = int(60 + 195 * frac)
    g = int(130 - 80 * frac)
    b = int(255 - 195 * frac)
    return (r, g, b)


def draw_text(surf, text, x, y, font, color=TEXT_COLOR, center=False):
    img = font.render(text, True, color)
    rect = img.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    surf.blit(img, rect)


def draw_rate_graph(surf, sim, rect, font_sm):
    rx, ry, rw, rh = rect
    pygame.draw.rect(surf, (25, 28, 45), (rx, ry, rw, rh), border_radius=8)
    pygame.draw.rect(surf, (50, 55, 80), (rx, ry, rw, rh), 1, border_radius=8)

    pad = 14
    gx, gy = rx + pad, ry + pad
    gw, gh = rw - 2 * pad, rh - 2 * pad

    pygame.draw.line(surf, DIM_TEXT, (gx, gy + gh), (gx + gw, gy + gh), 1)
    pygame.draw.line(surf, DIM_TEXT, (gx, gy), (gx, gy + gh), 1)

    r_max = kerkhof_rate(T_MAX)
    pts = []
    for i in range(gw):
        T = T_MIN + (T_MAX - T_MIN) * i / gw
        r = kerkhof_rate(T)
        py_ = gy + gh - int(gh * r / r_max)
        pts.append((gx + i, py_))
    if len(pts) > 1:
        pygame.draw.lines(surf, GRAPH_LINE, False, pts, 2)

    T = sim.temperature
    r = kerkhof_rate(T)
    dot_x = gx + int(gw * (T - T_MIN) / (T_MAX - T_MIN))
    dot_y = gy + gh - int(gh * r / r_max)
    pygame.draw.circle(surf, GRAPH_DOT, (dot_x, dot_y), 6)
    pygame.draw.circle(surf, (255, 255, 255), (dot_x, dot_y), 3)

    draw_text(surf, f"{T_MIN:.0f}°C", gx - 4, gy + gh + 3, font_sm, DIM_TEXT)
    draw_text(surf, f"{T_MAX:.0f}°C", gx + gw - 20, gy + gh + 3, font_sm, DIM_TEXT)
    draw_text(surf, "T", gx + gw // 2 - 4, gy + gh + 3, font_sm, DIM_TEXT)
    draw_text(surf, "R(T)", gx - pad, gy - 2, font_sm, DIM_TEXT)


def draw_rate_history(surf, sim, rect, font_sm):
    rx, ry, rw, rh = rect
    pygame.draw.rect(surf, (25, 28, 45), (rx, ry, rw, rh), border_radius=8)
    pygame.draw.rect(surf, (50, 55, 80), (rx, ry, rw, rh), 1, border_radius=8)

    pad = 14
    gx, gy = rx + pad, ry + pad
    gw, gh = rw - 2 * pad, rh - 2 * pad

    pygame.draw.line(surf, DIM_TEXT, (gx, gy + gh), (gx + gw, gy + gh), 1)
    pygame.draw.line(surf, DIM_TEXT, (gx, gy), (gx, gy + gh), 1)

    hist = list(sim.rate_history)
    if len(hist) > 1:
        max_r = max(hist) if max(hist) > 0 else 1
        pts = []
        for i, val in enumerate(hist):
            px = gx + int(gw * i / max(len(hist) - 1, 1))
            py_ = gy + gh - int(gh * val / max_r)
            pts.append((px, py_))
        pygame.draw.lines(surf, (255, 200, 60), False, pts, 2)

    draw_text(surf, "Reaction rate over time", rx + rw // 2, ry - 10, font_sm, DIM_TEXT, center=True)


def draw_slider(surf, rect, value, vmin, vmax):
    sx, sy, sw, sh = rect
    pygame.draw.rect(surf, SLIDER_BG, (sx, sy + sh // 2 - 4, sw, 8), border_radius=4)
    frac = (value - vmin) / (vmax - vmin)
    fw = int(sw * frac)
    if fw > 0:
        pygame.draw.rect(surf, SLIDER_FG, (sx, sy + sh // 2 - 4, fw, 8), border_radius=4)
    tx = sx + fw
    pygame.draw.circle(surf, (200, 210, 255), (tx, sy + sh // 2), 10)
    pygame.draw.circle(surf, SLIDER_FG, (tx, sy + sh // 2), 7)
    return tx, sy + sh // 2


def draw_simulation_box(screen, sim):
    pygame.draw.rect(screen, SIM_BG, (0, 0, SIM_W, HEIGHT))
    for gx in range(0, SIM_W, 60):
        pygame.draw.line(screen, GRID_COLOR, (gx, 0), (gx, HEIGHT))
    for gy in range(0, HEIGHT, 60):
        pygame.draw.line(screen, GRID_COLOR, (0, gy), (SIM_W, gy))
    t_color = temperature_to_color(sim.temperature)
    pygame.draw.rect(screen, t_color, (8, 8, SIM_W - 16, HEIGHT - 16), 2, border_radius=6)
    for p in sim.particles:
        p.draw(screen)


def draw_panel(screen, sim, fonts, slider_rect, PANEL_X):
    font_lg, font_md, font_sm, font_xl = fonts

    pygame.draw.rect(screen, PANEL_BG, (PANEL_X, 0, PANEL_W, HEIGHT))
    pygame.draw.line(screen, (50, 55, 80), (PANEL_X, 0), (PANEL_X, HEIGHT), 2)

    px = PANEL_X + 10
    py = 15

    draw_text(screen, "KERKHOF'S LAW", px, py, font_lg, TEXT_COLOR)
    py += 28
    draw_text(screen, "R(T)=R0*Q10^((T-T0)/10)", px, py, font_sm, DIM_TEXT)
    py += 30

    pygame.draw.line(screen, (50, 55, 80), (px, py), (px + PANEL_W - 20, py))
    py += 12

    T = sim.temperature
    tc = temperature_to_color(T)
    draw_text(screen, "TEMPERATURE", px, py, font_sm, DIM_TEXT)
    py += 18
    draw_text(screen, f"{T:5.1f} C", px, py, font_xl, tc)
    py += 44

    kerkhof_r = kerkhof_rate(T)
    draw_text(screen, "KERKHOF RATE  R(T)", px, py, font_sm, DIM_TEXT)
    py += 18
    draw_text(screen, f"{kerkhof_r:.4f}", px, py, font_lg, GRAPH_LINE)
    py += 30

    multiplier = kerkhof_r / R0
    draw_text(screen, f"x {multiplier:.2f}  (vs. reference)", px, py, font_sm, DIM_TEXT)
    py += 28

    pygame.draw.line(screen, (50, 55, 80), (px, py), (px + PANEL_W - 20, py))
    py += 12

    draw_text(screen, f"PARTICLES   {len(sim.particles):4d} total", px, py, font_sm, DIM_TEXT)
    py += 18
    draw_text(screen, f"Reactants   {sim.n_reactants:4d}", px, py, font_md, REACTANT_COLOR)
    py += 22
    draw_text(screen, f"Products    {sim.n_products:4d}", px, py, font_md, PRODUCT_COLOR)
    py += 22
    draw_text(screen, f"Reactions   {sim.reactions:6d}", px, py, font_md, TEXT_COLOR)
    py += 30

    pygame.draw.line(screen, (50, 55, 80), (px, py), (px + PANEL_W - 20, py))
    py += 12

    graph_h = 110
    draw_text(screen, "R(T) vs Temperature", px, py, font_sm, DIM_TEXT)
    py += 15
    draw_rate_graph(screen, sim, (px, py, PANEL_W - 20, graph_h), font_sm)
    py += graph_h + 18

    history_h = 90
    draw_rate_history(screen, sim, (px, py, PANEL_W - 20, history_h), font_sm)
    py += history_h + 18

    draw_text(screen, "PARAMETERS", px, py, font_sm, DIM_TEXT)
    py += 16
    draw_text(screen, f"  T0  = {T0:.0f} C  (reference)", px, py, font_sm, DIM_TEXT)
    py += 14
    draw_text(screen, f"  R0  = {R0:.3f}  (base prob.)", px, py, font_sm, DIM_TEXT)
    py += 14
    draw_text(screen, f"  Q10 = {Q10:.1f}  (doubling coeff)", px, py, font_sm, DIM_TEXT)
    py += 22

    pygame.draw.line(screen, (50, 55, 80), (px, py), (px + PANEL_W - 20, py))
    py += 10
    for line in ["up/down  temperature", "+/-  particles", "R    reset", "Q    quit"]:
        draw_text(screen, line, px, py, font_sm, DIM_TEXT)
        py += 14

    draw_text(screen, "DRAG to set temperature:", PANEL_X + 20, HEIGHT - 115, font_sm, DIM_TEXT)
    draw_slider(screen, slider_rect, sim.temperature, T_MIN, T_MAX)
    draw_text(screen, f"{T_MIN:.0f}C", PANEL_X + 20, HEIGHT - 58, font_sm, DIM_TEXT)
    draw_text(screen, f"{T_MAX:.0f}C", PANEL_X + PANEL_W - 48, HEIGHT - 58, font_sm, DIM_TEXT)
