"""The moves of backgammon."""
import itertools
import random

import pytest
import helpers  # noqa: F401, so that the game is found

from board import (BAR, OFF, START, all_first_steps, can_move, chance,
                   is_race, move, pips, plays, side_of, worth)
from game import choose, four


def at(mine, its=None):
    """A position with these men, the rest is off."""
    def full(men):
        men = dict(men or {})
        men[OFF] = 15 - sum(men.values())
        return side_of(men)
    return full(mine), full(its)


def test_the_start():
    for side in START:
        assert sum(side) == 15 and pips(side) == 167
    # nobody shares a point
    assert not any(START[0][p] and START[1][25 - p] for p in range(1, 25))


def test_open_blocked_and_hit():
    position = at({13: 2}, {25 - 8: 1, 25 - 10: 2, 1: 1})
    assert can_move(position, 0, 13, 5)
    assert not can_move(position, 0, 13, 3)
    assert not can_move(position, 0, 12, 1)
    new, hit = move(position, 0, 13, 5)
    assert hit and new[1][BAR] == 1 and new[1][17] == 0
    assert new[0][8] == 1 and new[0][13] == 1
    assert sum(new[1]) == 15


def test_the_bar_comes_first():
    position = at({BAR: 1, 13: 2}, {6: 2, 1: 1})
    assert not can_move(position, 0, 13, 1)
    assert can_move(position, 0, BAR, 1)
    assert not can_move(position, 0, BAR, 6)     # its point 6
    assert all(steps[0][0] == BAR for steps in plays(
        position, 0, (1, 2)).values())
    shut = at({BAR: 1, 13: 2}, {p: 2 for p in range(1, 7)})
    assert plays(shut, 0, (3, 4)) == {}


def test_bearing_off():
    position = at({6: 1, 4: 2, 2: 1}, {24: 1})
    assert can_move(position, 0, 6, 6) and can_move(position, 0, 4, 4)
    assert not can_move(position, 0, 4, 5)       # there is one farther
    assert not can_move(position, 0, 2, 6)
    position = at({4: 2, 2: 1}, {24: 1})
    assert can_move(position, 0, 4, 6)
    assert not can_move(position, 0, 2, 3)
    assert not can_move(at({7: 1, 2: 1}, {24: 1}), 0, 2, 2)
    new, _ = move(position, 0, 4, 6)
    assert new[0][OFF] == position[0][OFF] + 1


def test_both_dice_must_be_used():
    """20 to 14 would leave no 5, so only 20 to 15 and 10 to 4 is left."""
    position = at({20: 1, 10: 1}, {25 - 9: 2, 25 - 5: 2})
    found = plays(position, 0, (6, 5))
    assert [set(steps) for steps in found.values()] == [{(20, 5), (10, 6)}]
    assert all_first_steps(position, 0, (6, 5)) == {(20, 5), (10, 6)}


def test_the_higher_die_if_only_one_can_be_used():
    # 13 to 7 or 13 to 8, but from there nothing goes on
    position = at({13: 1}, {25 - 2: 2, 1: 1})
    found = plays(position, 0, (6, 5))
    assert [*found.values()] == [((13, 6),)]
    # only the lower one is possible
    position = at({13: 1}, {25 - 2: 2, 25 - 7: 2})
    assert [*plays(position, 0, (6, 5)).values()] == [((13, 5),)]


def test_doubles_move_four_times():
    found = plays(START, 0, (1, 1, 1, 1))
    assert found and all(len(steps) == 4 for steps in found.values())


def brute(position, side, dice):
    """All plays, made in the most simple way."""
    found = {}
    for order in set(itertools.permutations(dice)):
        stack = [(position, 0, ())]
        while stack:
            now, i, steps = stack.pop()
            found.setdefault(len(steps), {}).setdefault(
                now, set()).add(tuple(d for _, d in steps))
            if i < len(order):
                for start in range(1, 26):
                    if can_move(now, side, start, order[i]):
                        stack.append((move(now, side, start, order[i])[0],
                                      i + 1, (*steps, (start, order[i]))))
    most = max(found)
    if not most:
        return set()
    if most == 1 and len(set(dice)) == 2:
        high = {p for p, d in found[1].items() if (max(dice),) in d}
        return high or set(found[1])
    return set(found[most])


def test_plays_against_a_simple_search():
    dice = random.Random(5)
    position, side = START, 0
    for i in range(250):
        roll = dice.randint(1, 6), dice.randint(1, 6)
        if roll[0] == roll[1]:
            roll = roll[0], roll[0] % 6 + 1
        found = plays(position, side, roll)
        assert set(found) == brute(position, side, roll)
        for new, steps in found.items():     # and the steps lead there
            now = position
            for start, die in steps:
                assert can_move(now, side, start, die)
                now, _ = move(now, side, start, die)
            assert now == new and sum(new[0]) == sum(new[1]) == 15
        firsts = {s[0] for s in found.values()}
        assert firsts <= all_first_steps(position, side, roll)
        if found:
            position = dice.choice([*found])
        if position[side][OFF] == 15:
            position = START
        side = 1 - side


def test_first_steps_always_lead_to_a_full_play():
    dice = random.Random(8)
    position, side = START, 0
    for _ in range(60):
        roll = four(dice.randint(1, 6), dice.randint(1, 6))
        found = plays(position, side, roll)
        for start, die in all_first_steps(position, side, roll):
            rest = list(roll)
            rest.remove(die)
            new = move(position, side, start, die)[0]
            more = plays(new, side, rest) if rest else {}
            assert set(more or {new: ()}) & set(found)
        if found:
            position = dice.choice([*found])
        side = 1 - side


@pytest.mark.parametrize("loser, value", [
    ({6: 14}, 1), ({6: 15}, 2), ({19: 1, 6: 14}, 3), ({BAR: 1, 6: 14}, 3),
    ({18: 1, 6: 14}, 2)])
def test_gammon_and_backgammon(loser, value):
    assert worth(at({}, loser), 0) == value


def test_chances():
    assert chance(at({}, {1: 1}), 0) == 1 and chance(at({}, {1: 1}), 1) == 0
    ahead = at({1: 2}, {6: 10})
    assert is_race(ahead) and chance(ahead, 0) > 0.95 > 0.05 > \
        chance(ahead, 1)
    assert 0.35 < chance(START, 0) < 0.55        # the other side rolls


@pytest.mark.parametrize("level", range(1, 7))
def test_every_level_plays_legally(level):
    dice, position, side = random.Random(level), START, 0
    for turn in range(16 if level == 6 else 80):
        roll = four(dice.randint(1, 6), dice.randint(1, 6))
        steps = choose(position, side, roll, level, turn)
        found = plays(position, side, roll)
        for step in steps:
            position, _ = move(position, side, *step)
        assert not found and not steps or position in found
        if position[side][OFF] == 15:
            break
        side = 1 - side


def test_higher_levels_win_more():
    wins = 0
    for seed in range(40):
        dice, position, side = random.Random(seed), START, seed % 2
        while True:
            roll = four(dice.randint(1, 6), dice.randint(1, 6))
            for step in choose(position, side, roll, (5, 1)[side],
                               dice.randrange(10 ** 6)):
                position, _ = move(position, side, *step)
            if position[side][OFF] == 15:
                break
            side = 1 - side
        wins += side == 0
    assert wins >= 28
