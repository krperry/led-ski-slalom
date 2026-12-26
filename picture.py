"""Draws the slope, the gates and the counters."""
import pygame

import classic
from game import FALLEN, GATE, LANES, ROUGH, ROUGH_LONG, SIGHT, TREE, Game
from panel import BLACK, RED, WHITE, YELLOW, Panel

CYAN, GREEN, PALE = (90, 200, 255), (70, 225, 110), (190, 200, 225)
LEFT, WIDE, TOP, HIGH = 416, 92, 176, 39         # lane 1, and one square
BLUE = (110, 140, 255)


def spot(lane: float, away: float) -> tuple[int, int]:
    """You ski down the picture, so what is ahead is below you."""
    return round(LEFT + lane * WIDE), round(TOP + away * HIGH)


class Slope(Panel):
    CASE = (64, 82, 122)
    TRIM = (214, 228, 250)

    def draw(self, surface, game: Game) -> None:
        if game.endless:
            left = int(game.clock + 0.99)
            self.window(surface, (300, 24), "TIME LEFT", f"{left:3d}")
        elif not game.practice:
            total = int(game.total)
            self.window(surface, (300, 24), "TIME",
                        f"{total // 60}:{total % 60:02d}")
        self.window(surface, (600, 24), "SPEED", f"{int(game.speed):2d}")
        self.window(surface, (900, 24), "SCORE", f"{game.points:4d}")
        self.slope(surface)
        next_gate = game.next_gate()
        for thing in game.in_sight():
            self.thing(surface, game, thing, thing == next_gate)
        self.finish(surface, game)
        me = spot(game.lane, 0)
        if game.state == FALLEN:
            self.light(surface, me, "open diamond", YELLOW, 20)
            self.text(surface, "FALL", (me[0], me[1] - 32), 18)
        else:
            self.light(surface, me, "down", CYAN, 20)
        if game.danger:
            pygame.draw.circle(surface, YELLOW, me, 30, 3)
        self.gauges(surface, game)

    def slope(self, surface) -> None:
        for lane in range(LANES):
            for away in range(SIGHT + 1):
                self.light(surface, spot(lane, away), "off")
            self.text(surface, str(lane + 1), (spot(lane, 0)[0], 146), 16)
        for x in (spot(-0.6, 0)[0], spot(LANES - 0.4, 0)[0]):
            pygame.draw.line(surface, WHITE, (x, 142), (x, 688), 3)

    def thing(self, surface, game, thing, is_next) -> None:
        if thing.kind == ROUGH:
            for step in range(ROUGH_LONG + 1):
                away = round(thing.at + step - game.far)
                if 0 <= away <= SIGHT:
                    self.light(surface, spot(thing.lane, away), "bars", PALE,
                               14)
            return
        x, y = spot(thing.lane, round(thing.at - game.far))
        if thing.kind == TREE:
            self.light(surface, (x, y), "up", GREEN, 17)
            pygame.draw.rect(surface, self.lit(GREEN), (x - 4, y + 15, 8, 6))
        elif thing.kind == GATE:             # two poles, and a light between
            color = RED if is_next else BLUE
            for side in (-1, 1):
                self.light(surface, (x + 32 * side, y), "square", color, 6)
            if is_next:
                self.light(surface, (x, y), "ring", color, 13)

    def finish(self, surface, game) -> None:
        if game.course.finish is None:
            return
        away = game.course.finish - game.far
        if 0 <= away <= SIGHT:
            left, y = spot(-0.5, round(away))
            for n in range(23):
                pygame.draw.rect(surface, WHITE if n % 2 else (90, 90, 90),
                                 (left + n * 20, y - 6, 20, 12))
            self.text(surface, "FINISH", (left - 60, y), 20)

    def gauges(self, surface, game) -> None:
        top = int(game.level.top * game.snow.top / 5)
        self.bar(surface, (130, 200, 60, 440), int(game.speed / 5), top, (),
                 "SPEED")
        done = f"{game.tally.passed}"
        if game.rules.gates:
            done += f" of {game.rules.gates}"
        lines = [("GATES", done), ("MISSED", str(game.tally.missed)),
                 ("FALLS", str(game.tally.falls))]
        if not game.practice and not game.endless:
            lines.append(("PENALTY", f"{int(game.penalty)} s"))
        lines.append(("SNOW", game.rules.snow))
        for i, (name, value) in enumerate(lines):
            self.text(surface, name, (1010, 180 + 92 * i), 18)
            self.text(surface, value, (1010, 212 + 92 * i), 32)

    # ---- the original game -----------------------------------------------
    def original(self, surface, game) -> None:
        """Three lanes of seven lights, and two digits."""
        def place(lane, row):
            return 600 + (lane - 1) * 110, 220 + row * 68

        self.window(surface, (600, 24), "SECONDS", f"{game.seconds:2d}", 28)
        for x in (435, 545, 655, 765):
            edge = x in (435, 765)
            pygame.draw.line(surface, WHITE if edge else (110, 110, 110),
                             (x, 190), (x, 680), 4 if edge else 2)
        pygame.draw.line(surface, WHITE, (435, 680), (765, 680), 8)
        for lane in range(classic.LANES):
            for row in range(classic.ROWS):
                self.light(surface, place(lane, row), "off")
        for one in game.others:
            self.light(surface, place(one["lane"], one["row"]), "frame",
                       BLUE, 16)
        self.light(surface, place(game.lane, game.row),
                   "open diamond" if game.pusher else "down", RED, 24)
        self.bar(surface, (190, 260, 60, 340), game.gear, classic.GEARS, (),
                 "CLASS")
        for y, name, value in ((300, "RUNS DONE", f"{game.lap} of "
                                f"{game.rules.laps}"),
                               (420, "FLAGS HIT", str(game.hits))):
            self.text(surface, name, (980, y), 20)
            self.text(surface, value, (980, y + 36), 34)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (64, 82, 122), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (100, 100, 824, 824), border_radius=80)
    for x, y, color in ((640, 250, RED), (250, 480, BLUE), (590, 710, RED)):
        for side in (0, 210):
            pygame.draw.rect(big, color, (x + side - 25, y - 70, 50, 140),
                             border_radius=14)
    pygame.draw.polygon(big, CYAN, ((240, 190), (460, 190), (350, 400)))
