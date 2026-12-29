# Testing

## Automatic tests

    uv run pytest

- `tests/test_board.py`: legal plays, bearing off, gammons and the levels
- `tests/test_game.py`: turns, the cube, matches, the practice, and the keys
  and words
- `tests/test_shell.py`, `tests/test_menu.py` and
  `tests/test_sound_switches.py`: menus, settings, speech, stopping, high
  scores and missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- All legal plays, compared with a second and simple search in 250 positions
- Both dice, the higher die, the bar, blocked points and bearing off
- Gammon and backgammon, the cube up to 64, and the Crawford game
- That men never get lost, in whole matches
- That a higher level wins more often
- That each puzzle can be solved
- That the words agree with the board, for both players

## Tests that need a person

None of these had been done when version 1.0.0 was made.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] A Monarch or another braille display
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured.
- The installer is not signed.
- Linux and macOS have not been tried.
- The computer is a good opponent for a beginner or an average player, but no
  master. Its review is only its own opinion.
