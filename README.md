# LED Ski Slalom

Mattel's Ski Slalom of 1980, made again for blind and sighted players. You can
play it entirely by ear. Sighted players get a course made of lights. Both
play the same game by the same rules.

Ski four runs in 99 seconds or less, past the flags that come toward you. The
faster the class, the faster they come.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-ski-slalom/releases/latest) and run
it. You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it.

To run from the source code instead, install [uv](https://docs.astral.sh/uv/)
and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

The course has 3 lanes and 7 rows. You start at the top and ski down by
yourself. The flags start at the bottom and come up, one or two at a time.

Press Space to start in the slalom class, the slowest. Down Arrow goes to a
faster class, and Up Arrow to a slower one. There are 4, and the fastest is
gold. The faster you ski, the faster the flags come.

Left and Right Arrow change lanes. Each lane has its own note: low on the
left, high on the right. You hear your new lane.

Each flag that comes has the note of its lane, once for each row. It gets
louder as it comes near. In your own lane it growls. Quick high beeps mean
that it is right before you. Change lanes!

If you hit a flag, it pushes you back toward the start, with a beep for each
row. Change lanes quickly to get away from it.

A soft falling note tells how far you have come. Three bells mean that a run
is done. Then you start at the top again.

To ask: S for the runs and the time, W for your lane, row and class, D for the
flags, and G for everything.

Under 30 seconds you win the gold medal, under 45 silver, and under 55 bronze.
With 75 or more: stay off the slopes!

| Key | What it does |
|---|---|
| Space bar | Start |
| Left and Right Arrow | Change lanes |
| Down Arrow | Faster |
| Up Arrow | Slower |
| S | The time and how far you are |
| W | Your lane, row and speed |
| D | The flags |
| G | Everything about the game |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

## Choose a game

The main menu has these lines, in this order:

1. **Play** starts the chosen game at once.
2. **Game type** is original or extended. Original is the game of the
   handheld. Extended has the newer games.
3. **Extended game** chooses one of the newer games. This line is there only
   when Game type is extended.
4. **Options** has the options of that type.
5. **High scores**, **Settings** and **Help** come last.

The game remembers what you chose, also the next time you start it.

## Options of the original

- **Speed:** regular, half speed, 50 percent faster or super fast
- **Flags at a time:** 2 or 1
- **Runs:** 4, 2 or 8

Only games with the original's own choices, which are named first, count for
its high scores.

The sounds and speech for blind players are on at first. Turn them off in
Settings, under Sounds for blind players, and only the sounds of the handheld
are left.

[RESEARCH.md](RESEARCH.md) says how the original was studied and what is not
known.

## How to play the extended games

Set Game type to extended, and choose one under Extended game. Their practice
is in Options, under Practice.

1. Press the Space bar to start. You glide down by yourself.
2. Turn with Left and Right Arrow until you are in the lane of the next gate.
3. Hold Up Arrow to go faster. Hold Down Arrow to brake.
4. Miss the trees and the rough snow, and reach the finish.

## Keys of the extended games

| Key | What it does |
|---|---|
| Left and Right Arrow | Turn into the next lane. Hold to go on. |
| Up Arrow | Tuck: go faster |
| Down Arrow | Snowplow: brake |
| Space bar | Start |
| P | Before the start: look at the course |
| G | The next gate and everything else in sight |
| S | Score, time and gates |
| W | Your lane |
| V | Your speed |
| K | Numbers of this run |
| R | After the finish: ski the same course again |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game.

## Rules of the extended games

- You see and hear 12 squares ahead. Lanes are numbered 1 to 5 from the left.
  You start in lane 3.
- With no keys you glide at an even speed. If you go faster and let go of Up
  Arrow, you slow down only little by little. The snowplow brakes hard, but
  never stops you.
- The faster you go, the longer it takes before you can turn again: 0.17
  seconds at 10 miles an hour, and 0.37 at 50.
- You pass a gate if you are in its lane when you reach it. It is 10 points. A
  missed gate adds time.
- A tree makes you fall. You lie in the snow for 2 seconds while the clock
  goes on. Then you start slowly beside the tree, and it cannot hit you again.
- Rough snow is 3 squares long. It slows you to 14 miles an hour, and turning
  takes longer in it.
- Every course has a clean way through all its gates, at the course speed in
  the table and at every slower speed. If you go faster, you may have to
  brake.

| Difficulty | Gliding | Top speed | Course speed | Between gates | A missed gate |
|---|---|---|---|---|---|
| Easy | 22 | 45 | 25 | 10 to 13 squares | 2 seconds |
| Standard | 28 | 55 | 32 | 8 to 11 squares | 3 seconds |
| Challenging | 34 | 65 | 40 | 7 to 10 squares | 4 seconds |

Harder courses also have more trees and rough snow. Speeds are in miles an
hour, and 10 of them are one square in a second.

### Snow

- **Packed:** as above.
- **Icy:** you turn more slowly, brake about half as well, and are a little
  faster.
- **Powder:** your top speed is lower and turning takes a little longer, but
  you brake better.

## The extended games

- **Slalom time trial:** 25 gates, standard. The shortest time wins, with the
  seconds for missed gates added.
- **Easy time trial:** the same, easy.
- **Endless downhill:** there is no finish. You have 30 seconds, and each gate
  you pass gives you about 3 more, but less and less, down to 1.5. A missed
  gate gives nothing.
- **Custom run:** choose the difficulty, number of gates, snow and course.
- **Practice:** slow gates, gates only, trees and rough snow, and a whole
  course slowly. There is no clock.

## Options of the extended games

The Custom run uses these. The other runs have settings of their own.

- **Difficulty:** easy; standard; challenging. At first standard.
- **Gates:** 15; 25; 40; until the time is up. At first 25.
- **Snow:** packed; icy; powder. At first packed.
- **Course:** a new one each time; number 1; number 2; number 3; number 4;
  number 5. At first a new one each time.
- **Practice:** Slow gates; Gates only; Trees and rough snow; Everything,
  slowly; Practice guide.

## Looking at the course first

Press P before a time trial starts. Up and Down Arrow go through every gate,
tree and rough patch in order, with their lanes and places, and you hear the
sound of each. There is no clock, and nothing is left out. Escape goes back to
the start.

An endless course cannot be looked at, because it has no end.

## Racing each other

In a custom run, Course offers numbers 1 to 5. The same number with the same
difficulty, gates and snow is the same course on every computer, so you can
compare times. You can also ski any course again from the game menu, or with R
after the finish.

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Change lanes. |
| Directional pad or left stick, down | Faster. |
| Directional pad or left stick, up | Slower. |
| A | Start. |
| X | The flags. |
| Y | Everything about the game. |
| Left bumper | Your lane, row and speed. |
| Right bumper | The time and how far you are. |
| Left trigger | Slower. |
| Right trigger | Faster. |

### The extended games

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Turn into the next lane. Hold to go on. |
| Directional pad or left stick, up | Tuck: go faster. |
| Directional pad or left stick, down | Snowplow: brake. |
| A | Start. |
| B | Your speed. After the finish: the same course again. |
| X | The next gate and everything else in sight. |
| Y | Before the start: look at the course. |
| Left bumper | Your lane. |
| Right bumper | Score, time and gates. |
| Left trigger | Snowplow: brake. |
| Right trigger | Tuck: go faster. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Numbers of this run. |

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

The game remembers your choices and high scores in `%APPDATA%\LED Ski Slalom`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game. When off,
  the sounds for blind players and the opening announcement do not change.
- Announcements: full, short or off
- Speakers: stereo or mono. Mono takes the pan away. The notes still tell the
  five lanes.
- Direction in the gate sound: on or off. When it is off, a gate tells only
  its lane, and you compare that note with your own.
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
goes back. The mouse also works, but is never needed. Leaving the window stops
the game. When you go on, three ticks count you in.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them:

    uv run make_announcement.py

That uses Windows speech. To use a better voice, record the words and the last
line as two 16-bit WAV files:

    uv run make_announcement.py --voice words.wav --call shout.wav

The other sounds in it are made by `sounds.py`. There is no music. If the file
is missing, the game's own speech welcomes you.

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDSkiSlalomSetup-<version>.exe` with Inno Setup 6. The installer
needs no administrator password, and players do not need Python. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

This runs the tests, builds the installer, and publishes it on GitHub with the
changelog's part as the notes. You need the [GitHub command
line](https://cli.github.com/).

## Files

- `classic.py`: the rules of the original, with no sound, picture or keys
- `handheld.py`: the keys, words and sounds of the original
- `original.py`: starts the original or an extended game
- `game.py`: the rules of the extended games

- `engine.py`: the steady clock under the rules
- `gamemenu.py`: the main menu, with the games and their options
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: this game's keys, words and use of sounds
- `shell.py`: menus, speech, settings and the window
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `picture.py` and `panel.py`: the drawing
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Ski Slalom is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Mattel, and contains no part
of its programs, manuals, recordings or artwork.
