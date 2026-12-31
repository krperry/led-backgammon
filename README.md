# LED Backgammon

Backgammon for blind and sighted players. The original game plays like
Mattel's Computer Backgammon, a handheld with a board of grey glass, six skill
levels and a doubling cube. You can play it entirely by ear, and both kinds of
player play the same game by the same rules.

The extended games have matches, two players, a list of all legal moves, a
review and practice.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-backgammon/releases/latest) and run
it. You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays like Mattel's Computer Backgammon. The points are numbered 1 to 24.
Your 15 men go from 24 down to 1 and then off the board, and the computer's
men go the other way. Your home is 1 to 6, at the left of the row near you.

Space rolls. First each side rolls one die, and the higher one begins with
both dice. Then you move one man by each die. Doubles count four times.

Left and Right Arrow jump from one of your points to the next. Right goes
toward your home. Press the number of a die to move a man from there. Two
short beeps mean that he moved, and a buzz means no.

You may not go to a point with two or more men of the computer. One man alone
is hit and goes to the bar. He must come in again before you move others.

When all your men are at home you may bear them off. The first with all men
off wins. It counts double if the other side has none off, and three times if
it also has a man on the bar or in the winner's home.

C takes your moves back, and Space ends the turn. As on the handheld, nobody
makes sure that you use both dice, though the rules demand it.

The cube is on. Before you roll, X doubles the value of the game, if the cube
is in the middle or yours. If the computer doubles, X takes it and P gives the
game up. K turns the cube off before the first roll.

D and two numbers set your dice, before you roll. After your moves they set
the next dice of the computer. A game with such dice is not kept as a high
score.

| Key | What it does |
|---|---|
| Left and Right Arrow | The cursor jumps to your next men |
| 1 to 6 | Move a man from the cursor by this die |
| Space or Enter | Roll, or end your turn |
| C | Take your moves of this turn back |
| X | Double, or take a double |
| P | Pass: give up after a double |
| K | The cube on or off, before the first roll |
| Up and Down Arrow | Look at all points, one by one |
| G and O | All your men, and all men of the other side |
| W | The dice, and what to do |
| B | Bar, men that are off, and the pip count |
| U | The cube, and the match |
| D and two numbers | Set the dice, as on the handheld |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Skill level:** 1; 2; 3; 4; 5; 6. At first 1. 1 is the easiest and 6 the
  hardest, as on the handheld.
- **Computer speed:** slow; regular; fast. At first regular. How fast the
  computer moves.

### The extended games

- **Classic game:** one game without a cube, by the full rules
- **Match:** several games with the cube and the Crawford rule
- **Two players:** two people at one keyboard

Options:

- **Skill level:** 1; 2; 3; 4; 5; 6. At first 1. 1 is the easiest and 6 the
  hardest, as on the handheld.
- **Match length:** 3; 5; 7; 11. At first 5. Points that win a match.
- **Doubling cube:** on or off. At first on. For matches and two players.
- **Move help:** on or off. At first off. Hear and see where the man at the
  cursor can go.
- **Computer speed:** slow; regular; fast. At first regular. How fast the
  computer moves.
- **Practice:** Can he move?; Five puzzles.

## How to play the extended games

Backgammon by the usual rules. Here the computer makes sure that you use both
dice if you can, and the higher one if only one can be used.

The keys are those of the original: Space rolls and ends a turn, Left and
Right Arrow choose a man, a number moves him, and C takes back. Up and Down
Arrow look at every point.

L tells all moves from the cursor. With the option Move help you hear them at
each step of the cursor, and see them in the picture.

Classic game has no cube. A match goes to 3, 5, 7 or 11 points, with the cube.
When a side needs only one more point, nobody may double in the next game.
This is the Crawford rule.

After a game V tells your three costliest plays and what looked better. This
is the opinion of this program, not of a master.

Two players sit at one keyboard. The numbers of the points are always those
that player 1 sees. Player 2 goes from 1 to 24.

In the first practice you say if a man can move: Y or N. In the puzzles you
look for a play that hits, makes a point, leaves no man alone or bears men
off.

| Key | What it does |
|---|---|
| Left and Right Arrow | The cursor jumps to your next men |
| 1 to 6 | Move a man from the cursor by this die |
| Space or Enter | Roll, or end your turn |
| C | Take your moves of this turn back |
| X | Double, or take a double |
| P | Pass: give up after a double |
| K | The cube on or off, before the first roll |
| Up and Down Arrow | Look at all points, one by one |
| G and O | All your men, and all men of the other side |
| W | The dice, and what to do |
| B | Bar, men that are off, and the pip count |
| U | The cube, and the match |
| L | All moves from the cursor |
| V | After the game: your three costliest plays |
| Home, twice | The same dice from the start |

## Practice

Practice is in Options, when Game type is extended.

- **Can he move?:** ten questions about legal moves
- **Five puzzles:** find a play that hits, makes a point, or is safe

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | The cursor jumps to your next men. |
| Directional pad or left stick, up and down | Look at all points, one by one. |
| A | Roll, or end your turn. |
| B | Take your moves of this turn back. After a double: pass. |
| X | All your men. |
| Y | The dice, and what to do. |
| Left bumper | Move a man from the cursor by the higher die. |
| Right bumper | Move a man from the cursor by the lower die. |
| Left trigger | Double, or take a double. |
| Right trigger | Bar, men that are off, and the pip count. |
| Right stick, left and right | Choose a character. Press the stick to type it. Move a man from the cursor by this die. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The cube on or off, before the first roll; All men of the other side; The cube, and the match; Set the dice, as on the handheld. |

### Classic game, Match, Two players, The new games

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | The cursor jumps to your next men. |
| Directional pad or left stick, up and down | Look at all points, one by one. |
| A | Roll, or end your turn. |
| B | Take your moves of this turn back. After a double: pass. |
| X | All your men. |
| Y | The dice, and what to do. |
| Left bumper | Move a man from the cursor by the higher die. |
| Right bumper | Move a man from the cursor by the lower die. |
| Left trigger | Double, or take a double. |
| Right trigger | Bar, men that are off, and the pip count. |
| Right stick, left and right | Choose a character. Press the stick to type it. Move a man from the cursor by this die. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The cube on or off, before the first roll; All men of the other side; The cube, and the match; All moves from the cursor; After the game: your three costliest plays; The same dice from the start. |

### Can he move?

| Control | What it does |
| --- | --- |
| Directional pad or left stick, up and down | Look at all points, one by one. |
| A | In the first practice: yes. |
| B | In the first practice: no. |
| X | All your men. |
| Y | The question again. |
| Right trigger | Bar, men that are off, and the pip count. |
| Right stick, up and down | Choose one of these, and press the stick to do it: All men of the other side. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Backgammon`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDBackgammonSetup-<version>.exe` with Inno Setup 6. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `board.py`: legal plays, and how good a position is
- `game.py`: turns, the computer, the cube and matches
- `drills.py`: the practice
- `handheld.py`: keys, words and sounds of the original
- `tables.py`: keys, words and sounds of the new games
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Backgammon is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Mattel, and contains no part
of its programs, manuals, recordings or artwork.
