"""Turns, the cube, matches, the practice, and all of it with keys."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

import board
from board import BAR, OFF, START, side_of
from drills import CanMove, Puzzle
from game import (DONE, ME, MOVE, OFFER, OTHER, ROLL, Backgammon)
from main import App
from players import OVER, Turns

MATE = side_of({1: 1, OFF: 14}), side_of({24: 2, 6: 13})


@pytest.fixture(autouse=True)
def at_once(monkeypatch):
    monkeypatch.setattr(Turns, "AT_ONCE", True)


def ready(**how):
    """The player may roll, after the opening."""
    game = Backgammon(**how)
    game.first = False
    game.take_events()
    return game


def wait(game):
    for _ in range(400):
        if not game.moving:
            return
        game.update(0.1)
    raise AssertionError("it does not end")


def test_the_opening():
    game = Backgammon(1)
    game.roll((3, 3))
    assert game.first and game.state == ROLL
    game.roll((2, 5))                            # the computer's die first
    assert game.who == ME and game.state == MOVE and game.left == (5, 2)
    game = Backgammon(1)
    game.roll((6, 1))
    assert game.who == OTHER and game.moving
    wait(game)
    assert game.who == ME and game.state == ROLL
    assert game.position[1] != START[1]


def test_a_turn():
    game = ready()
    game.roll((3, 1))
    assert not game.step_man(8, 5) and not game.step_man(7, 1)
    assert game.step_man(8, 3) and game.left == (1,)
    assert not game.finish()                     # a move is left
    assert game.clear() and game.position == START and game.left == (3, 1)
    game.step_man(8, 3), game.step_man(6, 1)
    assert game.position[ME][5] == 2 and not game.more
    assert game.finish() and game.who == OTHER


def test_the_original_does_not_force_both_dice():
    game = ready(strict=False)
    game.roll((3, 1))
    game.step_man(8, 3)
    assert game.finish()


def test_no_step_that_wastes_a_die():
    position = (side_of({13: 1, OFF: 14}),
                side_of({23: 2, 1: 1, OFF: 12}))
    game = ready()
    game.position = position
    game.roll((6, 5))
    assert game.can(13, 5) == "both dice" and game.can(13, 6) == ""


def test_no_play_passes():
    game = ready(people=2)
    game.position = (side_of({BAR: 1, 6: 14}),
                     side_of({p: 2 for p in range(1, 7)} | {8: 3}))
    game.roll((3, 4))
    assert ("no play", ME) in game.events and game.moving
    wait(game)
    assert game.who == OTHER and game.state == ROLL


def test_winning():
    for loser, times in (({6: 15}, 2), ({24: 1, 6: 14}, 3)):
        game = ready()
        game.cube = 2
        game.position = MATE[0], side_of(loser)
        game.roll((2, 1))
        game.step_man(1, 1)
        assert game.state == OVER and game.winner == ME
        assert game.points == [2 * times, 0]


def test_the_cube():
    game = Backgammon(people=2)
    assert not game.double()                     # before the first roll
    game = ready(people=2)
    assert game.double() and game.state == OFFER and not game.roll()
    assert game.answer(True)
    assert (game.cube, game.owner, game.state) == (2, OTHER, ROLL)
    assert not game.may_double()                 # it belongs to the other
    game.roll((3, 1)), game.step_man(8, 3), game.step_man(6, 1)
    game.finish()
    assert game.may_double() and game.double() and game.answer(False)
    assert game.state == OVER and game.points == [0, 2]


def test_the_highest_cube_and_no_cube():
    game = ready(people=2)
    game.cube = 64
    assert not game.may_double()
    assert not ready(people=2, cube=False).may_double()


def test_the_computer_answers_doubles():
    game = ready()                               # equal: it takes
    game.double(), wait(game)
    assert game.cube == 2 and game.state == ROLL
    game = ready()
    game.position = MATE                         # hopeless: it passes
    game.double(), wait(game)
    assert game.state == OVER and game.points == [1, 0]


def test_the_computer_doubles_when_it_is_ahead():
    game = ready()
    game.position = (side_of({6: 5, 5: 5, 4: 5}),
                     side_of({5: 2, 3: 4, 2: 4, 1: 3, OFF: 2}))
    game.roll((2, 1)), game.step_man(6, 2), game.step_man(6, 1)
    now = game.before_roll(OTHER)
    game.finish(), wait(game)
    assert (game.state == OFFER) == (0.70 <= now <= 0.90)


def test_a_match_with_the_crawford_game():
    game = Backgammon(target=3, people=2)
    game.won(ME, 2)
    assert game.state == DONE and game.next_game()
    assert game.crawford
    game.first = False
    assert not game.may_double()
    game.won(OTHER, 1)
    game.next_game()
    assert not game.crawford                     # only one such game
    game.first = False
    assert game.may_double()
    game.won(OTHER, 2)
    assert game.state == OVER and game.points == [2, 3]


@pytest.mark.parametrize("target", [0, 5])
def test_whole_matches(target):
    """The player moves at random. Men never get lost."""
    for seed in range(6):
        game, dice = Backgammon(seed, 4, target=target), random.Random(seed)
        for _ in range(9000):
            if game.state == OVER:
                break
            assert sum(game.position[0]) == sum(game.position[1]) == 15
            if game.moving:
                game.update(0.5)
            elif game.state == DONE:
                game.next_game()
            elif game.state == ROLL:
                game.roll()
            elif game.state == OFFER:
                game.answer(dice.random() < 0.7)
            elif game.more:
                game.step_man(*dice.choice(sorted(board.all_first_steps(
                    game.position, ME, game.left))))
            else:
                assert game.finish()
        assert game.state == OVER
        if target:
            assert max(game.points) >= 5 > min(game.points)


def test_the_dice_are_fair_and_do_not_depend_on_the_level():
    rolls = []
    for level in (1, 5):
        game = Backgammon(9, level)
        rolls.append([game.one() for _ in range(6000)])
    assert rolls[0] == rolls[1]
    assert all(850 < rolls[0].count(n) < 1150 for n in range(1, 7))


def test_puzzles_can_be_solved():
    for seed in range(12):
        game = Puzzle(1, seed)
        found = board.plays(game.position, ME, game.left)
        good = [new for new in found if game.reached(game.goal, new)]
        assert 0 < len(good) < len(found)
        steps = found[good[0]]
        for step in steps:
            if game.state != OVER:
                assert game.step_man(*step)
        if game.state != OVER:
            game.finish()
        assert game.good == 1 and game.state == OVER


def test_can_he_move_has_right_answers():
    game = CanMove(10, 3)
    answers = []
    while game.state != OVER:
        answers.append(game.answer)
        game.reply(board.can_move(game.position, ME, game.start, game.die))
    assert game.good == 10 and 0 < sum(answers) < 10


def test_can_he_move_goes_on_when_no_man_is_on_the_board():
    game = CanMove(10, 135)              # it found such a position
    while game.state != OVER:
        assert game.position[ME][game.start]
        game.reply(True)


# ---- with sounds and keys ------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "original")
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 1, 0.05)
    app.draw()
    for key in (pygame.K_SPACE, pygame.K_RIGHT, pygame.K_UP, pygame.K_3,
                pygame.K_n, pygame.K_x):
        app.key(key)
        run_for(app, 1, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game"


def test_a_turn_of_the_original(app):
    app.start_play("The original game", 3)
    run_for(app, 1)
    assert "Space rolls" in app.spoken[-1]
    app.key(pygame.K_d), app.key(pygame.K_1), app.key(pygame.K_3)
    run_for(app, 2)
    assert "You 3, the computer 1. You begin." in app.spoken[-1]
    assert heard(app, "roll") and app.now.cursor == 24
    app.key(pygame.K_RIGHT), app.key(pygame.K_RIGHT)
    assert app.spoken[-1] == "8, 3 men."
    app.key(pygame.K_3)
    run_for(app, 1)
    assert "8 to 5. Left: 1." in app.spoken[-1] and heard(app, "moved")
    app.key(pygame.K_RIGHT), app.key(pygame.K_RIGHT), app.key(pygame.K_RIGHT)
    assert app.spoken[-1] == "6, 5 men."
    app.key(pygame.K_1)
    run_for(app, 1)
    assert "Space ends your turn" in app.spoken[-1]
    assert not app.now.RECORD                    # the dice were chosen
    app.key(pygame.K_SPACE)
    run_for(app, 12, 0.05)
    assert "The computer rolled" in app.spoken[-1]
    assert app.game.state in (ROLL, OFFER)


def test_the_words_agree_with_the_board(app):
    app.start_play("The original game", 3)
    run_for(app, 1)
    assert app.now.men_text(ME) == \
        "You: 2 on 24, 5 on 13, 3 on 8, 5 on 6."
    assert app.now.men_text(OTHER) == \
        "The computer: 2 on 1, 5 on 12, 3 on 17, 5 on 19."
    app.now.eye = 11
    app.key(pygame.K_UP)
    assert app.spoken[-1] == "12, 5 computer."
    app.key(pygame.K_UP)
    assert app.spoken[-1] == "13, 5 yours."
    app.key(pygame.K_b)
    assert "You: 167 pips" in app.spoken[-1]


def test_the_cube_with_keys(app):
    app.start_play("The original game", 3)
    app.key(pygame.K_k)
    assert "off" in app.spoken[-1] and not app.game.use_cube
    app.key(pygame.K_k)
    app.game.first = False
    app.key(pygame.K_x)
    run_for(app, 4, 0.05)
    assert "You double to 2. The computer takes it." in app.spoken[-1]
    app.game.who, app.game.state = OTHER, ROLL
    app.game.owner = OTHER
    app.game.double()
    run_for(app, 1)
    assert "X takes it, P gives the game up" in app.spoken[-1]
    app.key(pygame.K_p)
    run_for(app, 3)
    assert "You pass. The computer wins, 2 points." in app.spoken[-1]


def test_winning_is_told_and_kept(app):
    app.start_play("The original game", 3)
    app.game.first = False
    app.game.position = MATE[0], side_of({24: 1, 6: 14})
    app.game.roll((1, 2))
    run_for(app, 1)
    app.key(pygame.K_1)
    run_for(app, 5)
    assert "You win with a backgammon, 3 points." in app.spoken[-1]
    assert app.records["original"] == 3
    assert heard(app, "victory")[-1][2] == 3


def test_move_help_and_the_list_of_moves(app):
    app.start_play("Classic game", 3)
    app.game.first = False
    app.game.roll((3, 1))
    run_for(app, 1)
    app.now.cursor = 8
    app.key(pygame.K_l)
    assert app.spoken[-1] == "From 8: 3 to 5, 1 to 7."
    app.set_option("Move help", "on")
    assert "3 to 5" in app.now.cursor_text()
    app.set_option("Move help", "off")
    assert app.now.cursor_text() == "8, 3 men."


def test_the_review(app):
    app.start_play("Classic game", 3)
    app.game.first = False
    app.game.position = START[0], side_of({24: 2, 13: 5, 8: 3, 6: 5})
    app.game.roll((3, 1))
    app.key(pygame.K_v)
    assert "after the game" in app.spoken[-1]
    app.game.step_man(24, 3), app.game.step_man(6, 1)
    app.game.finish()
    app.game.won(OTHER, 1)
    app.key(pygame.K_v)
    assert "you played 24 to 21, 6 to 5. Better was" in app.spoken[-1]


def test_player_two_uses_the_printed_numbers(app):
    app.start_play("Two players", 3)
    app.game.first = False
    app.game.who = OTHER
    app.game.roll((6, 5))
    run_for(app, 1)
    app.key(pygame.K_RIGHT)
    assert app.spoken[-1] == "12, 5 men."
    app.key(pygame.K_6)
    run_for(app, 1)
    assert "12 to 18." in app.spoken[-1]
    app.draw()


def test_the_same_dice_again(app):
    app.start_play("Classic game", 77)
    app.key(pygame.K_SPACE)
    dice = app.game.dice
    app.key(pygame.K_HOME), app.key(pygame.K_HOME)
    app.key(pygame.K_SPACE)
    assert app.game.dice == dice
