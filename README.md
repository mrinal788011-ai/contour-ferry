# Contour Ferry

Chart a seven-leg crossing on a procedurally generated three-lane map. Run `python game.py` with Python 3.8+ or replay a fixed chart with `python game.py --seed 11`. Each column is one leg. Type a lane number and press Enter to stay level or shift one lane. Enter q to quit. Each printed depth costs that many fuel units. The tank holds two units more than the cheapest crossing, computed by dynamic programming.
