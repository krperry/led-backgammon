"""Draws LED Backgammon: the handheld with its grey glass, and a board."""
import pygame

from board import BAR, OFF
from device import AMBER, CYAN, GREY, Device
from game import DONE, ME, MOVE, OFFER, OTHER, ROLL
from panel import BLACK, RED, WHITE, YELLOW
from players import OVER

INK, GLASS, FAINT = (24, 30, 26), (176, 190, 170), (164, 178, 158)
SPOTS = {1: (4,), 2: (0, 8), 3: (0, 4, 8), 4: (0, 2, 6, 8),
         5: (0, 2, 4, 6, 8), 6: (0, 2, 3, 5, 6, 8)}


def column(spot: int) -> tuple[int, int]:
    """The place of a printed point: the row, 0 far, and the column."""
    return (0, 24 - spot) if spot > 12 else (1, spot - 1)


class Board(Device):
    CASE, TRIM = (60, 62, 74), (200, 205, 215)

    def die(self, surface, rect, value, ink, ground) -> None:
        rect = pygame.Rect(rect)
        pygame.draw.rect(surface, ground, rect, border_radius=5)
        pygame.draw.rect(surface, ink, rect, 2, border_radius=5)
        for spot in SPOTS.get(value, ()):
            x = rect.x + rect.w * (1 + spot % 3) // 4
            y = rect.y + rect.h * (1 + spot // 3) // 4
            pygame.draw.circle(surface, ink, (x, y), max(3, rect.w // 11))

    # ---- the original ----------------------------------------------------
    def handheld(self, surface, game, cursor) -> None:
        self.body(surface, (110, 140, 980, 520), (188, 188, 182), radius=24)
        pygame.draw.rect(surface, BLACK if self.contrast else (232, 232,
                         226), (140, 176, 890, 350), border_radius=16)
        self.text(surface, "COMPUTER", (240, 565), 20,
                  WHITE if self.contrast else BLACK)
        self.text(surface, "LED BACKGAMMON", (330, 600), 32,
                  WHITE if self.contrast else BLACK)
        if self.contrast:
            ink, glass, faint = WHITE, BLACK, BLACK
        else:
            ink, glass, faint = INK, GLASS, FAINT
        left, top = 215, 200
        pygame.draw.rect(surface, glass, (152, 188, 520, 320),
                         border_radius=10)
        pygame.draw.rect(surface, ink, (152, 188, 520, 320), 3,
                         border_radius=10)
        wide, blink = 31, game.ticks // 30 % 2 == 0
        for spot in range(1, 25):
            row, col = column(spot)
            x = left + col * wide + (14 if col > 5 else 0)
            y = top if row == 0 else top + 272
            dark = spot % 2 == 0
            pygame.draw.rect(surface, ink if dark else glass,
                             (x, y, wide, 22))
            pygame.draw.rect(surface, ink, (x, y, wide, 22), 1)
            self.text(surface, str(spot), (x + wide // 2, y + 11), 15,
                      glass if dark else ink)
            base = top + 40 if row == 0 else top + 254
            tip = base + (96 if row == 0 else -96)
            middle = x + wide // 2
            pygame.draw.lines(surface, ink, False, (
                (x + 1, base), (middle, tip), (x + wide - 1, base)), 1)
            mine, its = game.position[ME][spot], game.position[OTHER][
                25 - spot]
            way = 1 if row == 0 else -1
            for i in range(min(5, mine or its)):
                pygame.draw.rect(surface, ink, (
                    middle - 4, base + way * (9 + i * 15) - 4, 9, 9))
            if mine + its > 5:
                self.text(surface, str(mine or its), (
                    middle, tip + way * 8), 16, ink)
            if mine:                     # the pointer; it blinks for you
                y = base - way * 9
                if spot != cursor or blink or game.state != MOVE:
                    pygame.draw.polygon(surface, ink, (
                        (middle - 10, y - 4 * way), (middle + 10, y - 4
                                                     * way),
                        (middle + 10, y + way), (middle, y + 6 * way),
                        (middle - 10, y + way)))
        bar = left + 6 * wide + 7
        pygame.draw.line(surface, ink, (bar, top), (bar, top + 294), 3)
        for side, y in ((OTHER, top + 118), (ME, top + 176)):
            for i in range(game.position[side][BAR]):
                pygame.draw.rect(surface, ink, (
                    bar - 5, y + (-13 if side else 13) * i, 10, 10))
        for i, value in enumerate((2, 4, 8, 16, 32, 64)):
            on = game.use_cube and game.cube == value
            self.text(surface, str(value), (184, 228 + i * 38), 20,
                      ink if on else faint)
        mine = game.use_cube and game.owner in (None, ME)
        if mine and (game.state != OFFER or blink):
            pygame.draw.polygon(surface, ink, (
                (172, 466), (196, 466), (196, 472), (184, 480), (172, 472)))
        # the upper die is the computer's, for the first roll
        for i, value in enumerate(game.dice or (0, 0)):
            self.die(surface, (620, 280 + i * 64, 40, 40), value, ink,
                     glass)
        self.keypad(surface)

    def keypad(self, surface) -> None:
        ink = WHITE if self.contrast else BLACK
        pygame.draw.rect(surface, BLACK if self.contrast else
                         (206, 206, 198), (774, 260, 246, 256),
                         border_radius=10)
        rows = ((("CUBE", pygame.K_k), ("DBL", pygame.K_x),
                 ("CSR", pygame.K_LEFT), ("CSR", pygame.K_RIGHT)),
                (("PASS", pygame.K_p), ("4", pygame.K_4),
                 ("5", pygame.K_5), ("6", pygame.K_6)),
                (("CLEAR", pygame.K_c), ("1", pygame.K_1),
                 ("2", pygame.K_2), ("3", pygame.K_3)),
                (("MOVE", pygame.K_RETURN), ("ROLL", pygame.K_SPACE),
                 ("DICE", pygame.K_d), ("LEVEL", None)))
        for r, row in enumerate(rows):
            for c, (name, key) in enumerate(row):
                x, y = 700 + c * 82, 212 + r * 80
                self.key(surface, (x, y, 62, 44), "", key,
                         (150, 152, 150) if r == 0 or c == 0
                         else (246, 246, 240))
                self.text(surface, name, (x + 31, y - 12), 17, ink)

    # ---- the new board ---------------------------------------------------
    def modern(self, surface, game, cursor, near, marks) -> None:
        left, top, wide, high = 220, 158, 54, 500
        plain = self.contrast
        pygame.draw.rect(surface, BLACK if plain else (30, 60, 48),
                         (left - 8, top - 8, 13 * wide + 16, high + 16),
                         border_radius=8)
        pygame.draw.rect(surface, WHITE if plain else (120, 90, 50),
                         (left - 8, top - 8, 13 * wide + 16, high + 16), 4,
                         border_radius=8)
        colors = (self.lit(RED), self.lit(CYAN))

        def place(spot):
            row, col = column(spot)
            return row, left + (col + (col > 5)) * wide + wide // 2
        for spot in range(1, 25):
            row, x = place(spot)
            base = top + 24 if row == 0 else top + high - 24
            way = 1 if row == 0 else -1
            shade = (92, 70, 40) if spot % 2 else (54, 96, 78)
            points = ((x - 24, base), (x, base + way * 190), (x + 24, base))
            if plain:
                pygame.draw.lines(surface, WHITE, False, points, 1)
            else:
                pygame.draw.polygon(surface, shade, points)
            self.text(surface, str(spot), (x, base - way * 13), 18)
            mine = game.position[ME][spot]
            its = game.position[OTHER][25 - spot]
            count, side = (mine, ME) if mine else (its, OTHER)
            for i in range(min(5, count)):
                self.man(surface, (x, base + way * (20 + i * 36)), side,
                         colors)
            if count > 5:
                self.text(surface, str(count), (x, base + way * 20), 22,
                          BLACK)
            if spot == (cursor if near == ME else 25 - cursor):
                pygame.draw.rect(surface, YELLOW, (
                    x - 25, min(base, base + way * 200), 50, 200), 3)
            if spot in {g if near == ME else 25 - g for g in marks if g}:
                pygame.draw.circle(surface, YELLOW, (x, base + way * 212), 8)
        bar = left + 6 * wide + wide // 2
        pygame.draw.rect(surface, BLACK if plain else (74, 54, 30),
                         (bar - 26, top, 52, high))
        for side, start, way in ((OTHER, top + high // 2 - 40, -1),
                                 (ME, top + high // 2 + 40, 1)):
            for i in range(game.position[side][BAR]):
                self.man(surface, (bar, start + way * i * 36), side, colors)
        for side, y in ((OTHER, 230), (ME, 560)):
            off = game.position[side][OFF]
            self.text(surface, "OFF", (985, y - 34), 20)
            self.segments_at(surface, (985, y), f"{off:>2}", 20,
                             (RED, CYAN)[side])
        dice = getattr(game, "dice", ())
        if isinstance(dice, tuple) and dice:
            who = game.who
            left_ = list(game.left)
            for i, value in enumerate(dice):
                used = game.state == MOVE and value not in left_
                self.die(surface, (1016 + i * 58, 350, 48, 48), value,
                         BLACK if not used else GREY,
                         (RED, CYAN)[who] if not used else (30, 30, 34))
        if getattr(game, "use_cube", False):
            y = {None: 420, ME: 600, OTHER: 190}[game.owner]
            pygame.draw.rect(surface, WHITE, (80, y - 30, 60, 60),
                             border_radius=8)
            self.text(surface, str(64 if game.cube == 1 else game.cube),
                      (110, y), 32, BLACK)
        if getattr(game, "target", 0):
            for side, y in ((OTHER, 290), (ME, 500)):
                self.segments_at(surface, (110, y),
                                 f"{game.points[side]:>2}", 22, AMBER)
        state = getattr(game, "state", OVER)
        for i, (name, key, on) in enumerate((
                ("ROLL", pygame.K_SPACE, state in (ROLL, DONE)),
                ("END", pygame.K_RETURN, state == MOVE))):
            self.key(surface, (1002 + i * 68, 430, 62, 44), name, key,
                     size=17, lit=on)

    def man(self, surface, center, side, colors) -> None:
        """Yours are full, and the other ones have a hole."""
        pygame.draw.circle(surface, colors[side], center, 17)
        if side == OTHER:
            pygame.draw.circle(surface, BLACK, center, 8)
        pygame.draw.circle(surface, WHITE, center, 17, 1)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (30, 60, 48), (0, 0, 1024, 1024),
                     border_radius=180)
    for i in range(4):
        x = 130 + i * 200
        pygame.draw.polygon(big, (190, 140, 70) if i % 2 else BLACK, (
            (x, 960), (x + 82, 330), (x + 164, 960)))
    for i in range(3):
        pygame.draw.circle(big, RED, (612, 870 - i * 170), 82)
    pygame.draw.circle(big, CYAN, (212, 870), 82)
    pygame.draw.circle(big, BLACK, (212, 870), 38)
    rect = pygame.Rect(200, 90, 230, 230)
    pygame.draw.rect(big, WHITE, rect, border_radius=40)
    for spot in SPOTS[5]:
        pygame.draw.circle(big, BLACK, (
            rect.x + rect.w * (1 + spot % 3) // 4,
            rect.y + rect.h * (1 + spot // 3) // 4), 24)
