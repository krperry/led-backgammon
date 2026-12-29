# Research

The original is Computer Backgammon by Mattel Electronics. Its manual shows
the handheld, its keys and the board, and explains the levels, the cursor, the
cube and all sounds. It had a board of liquid crystal, not lights, so the
picture is grey with dark marks. Electronic backgammon began about 1978 with
table sets such as Fidelity's Backgammon Challenger.

## Sources

Read in December 2026:

- **Manual:** the rules of [Mattel Computer
  Backgammon](https://archive.org/details/manuals-handheld-games-Mattel-Backgammon)
  at the Internet Archive
- **Rules:** the [rules of backgammon](https://www.bkgm.com/rules.html) at
  Backgammon Galore, for dice that must be used, bearing off, the cube and the
  Crawford rule
- **Period:** [Elementary Electronics, May
  1978](https://www.worldradiohistory.com/Archive-Elementary-Electronics/1970/Elementary-Electronics-1978-05-06.pdf#page=60)

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Board | points 1 to 12 near you and 13 to 24 behind, your home at the left | manual |
| Keys | CUBE, DBL, two CSR, PASS, CLEAR, 1 to 6, MOVE, ROLL, DICE, LEVEL | manual |
| Levels | 1 to 6, and it starts with 1 | manual |
| Cursor | jumps to your men, and starts at the last one | manual |
| Dice | you may set them, for both sides | manual |
| Both dice | the handheld does not make sure that you use them | manual |
| Cube | on at the start, up to 64 | manual |
| Sounds | for the dice, a hit, a buzz, beeps, victory and defeat | manual |
| High stacks | more than five men are shown as a number | manual |

## Guesses and choices

- How the computer thinks, and how strong each level is. This one learned by
  playing against itself.
- When it doubles and when it takes a double.
- The exact tones. The manual gives only how many there are and that they
  rise.
- One key, Space, does the work of both ROLL and MOVE. In the picture both can
  be clicked.

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- Spoken points, dice and moves
- Up and Down Arrow to read the board, and tones for the place of a point
- The questions G, O, B, W and U
- The computer needs less than a second for a move. The handheld needed up to
  two minutes.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
