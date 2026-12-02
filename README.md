# LADDER UP

[![make.fun competition](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01.svg)](https://make.fun/c/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)
[![make.fun rank](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/sage-condor-13/word-ladder-game/rank.svg)](https://make.fun/c/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)
[![make.fun reward](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/sage-condor-13/word-ladder-game/reward.svg)](https://make.fun/c/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)

A small daily word workout. Climb from the start word to the target by changing exactly one letter per step. Each rung must be a word in the game's dictionary. Green means the letter is in the right place, amber means it belongs elsewhere, and grey means it is absent from the target. Repeated letters are counted individually.

Type or tap letters, press Enter to submit, and use Backspace to delete. Hints play a shortest-path step and cost points; undo is free. Finish before the timer runs out. Practice has twelve levels, three worlds, stars and a best-score total. The daily puzzle is selected by UTC date, is the same for everyone, and records your streak on this browser. Copy your completed daily ladder as an emoji grid to share it.

## Run locally

With Python 3, run `python3 -m http.server 8000 --directory game` from the repository root, then open `http://localhost:8000/`. The game has no runtime dependencies or external requests. A static server is needed for JavaScript modules and clipboard access.

To build the hand-in dossier with Node.js 22, run `MAKEFUN_OUTPUT_DIR=out node main.ts`.

## License

MIT; see [LICENSE](LICENSE).
