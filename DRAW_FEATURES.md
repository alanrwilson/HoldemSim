# Draw Features - Texas Hold'em Probability Simulator

## Overview

The simulator now tracks and displays **draw probabilities** in addition to made hand probabilities. This helps you understand your equity when you don't have a made hand yet but have potential to improve.

## What's New

### Draw Types Detected

1. **Flush Draw** (4 cards to a flush)
   - Example: Holding 7h 8h with flop Ah 5h 2c
   - ~35% to complete by river

2. **Open-Ended Straight Draw (OESD)** (8 outs)
   - Example: Holding 9h 8s with flop 7d 6c 2h
   - ~32% to complete by river

3. **Gutshot Straight Draw** (4 outs)
   - Example: Holding 9h 8s with flop 6d 5c 2h
   - ~17% to complete by river

4. **Backdoor Flush Draw** (need 2 more suited cards)
   - Example: Holding Ah Kh with flop 9h 5c 2d
   - Lower probability, requires runner-runner

5. **Backdoor Straight Draw** (need 2 more connectors)
   - Example: Holding 9h 7s with flop 5d 2c Ah
   - Lower probability, requires runner-runner

6. **Two Overcards** (both hole cards higher than board)
   - Example: Holding Ah Ks with flop 9d 7c 2h
   - ~40% to pair by river

7. **Overcards** (one hole card higher than board)
   - Example: Holding Ah 9s with flop Kd 7c 2h
   - ~25% to pair by river

## New GUI Features

### Draw Probabilities Table

The GUI now has a second table showing draw probabilities:

```
Draw Type                    | Flop %  | Turn %
----------------------------------------------------
Flush Draw                   | 100.00  | 100.00
Open-Ended Straight Draw     | 100.00  | 100.00
Two Overcards                | 100.00  | 100.00
```

### How to Use

1. Select your hole cards and known community cards (same as before)
2. Click "Calculate Probabilities"
3. View two tables:
   - **Hand Probabilities**: Shows made hands (pair, flush, straight, etc.)
   - **Draw Probabilities**: Shows potential draws at flop and turn

## Example Scenarios

### Flush Draw Example
```
Hole: 7h 8h
Flop: Ah 5h 2c

Draw Probabilities:
- Flush Draw: 100% (you have the draw)
- Backdoor Straight Draw: 100%

River Results:
- Flush: 34% (chance to complete)
- Pair: 34%
```

### Combo Draw Example
```
Hole: Ah Kh
Flop: Qh Jh 2c

Draw Probabilities:
- Flush Draw: 100%
- Open-Ended Straight Draw: 100%
- Two Overcards: 100%

River Results:
- Royal Flush: 4%
- Flush: 31%
- Straight: 10%
```

### Gutshot Example
```
Hole: 9h 8s
Flop: 6d 5c 2h

Draw Probabilities:
- Gutshot Straight Draw: 100%
- Two Overcards: 100%

River Results:
- Straight: 18%
- Pair: 42%
```

## Understanding the Results

### Draw Probability = Chance You HAVE the Draw

When a draw shows 100% at the flop, it means you definitely have that draw. The percentage represents how often that specific draw appears in simulations.

### Made Hand Probability = Chance to COMPLETE

The made hand probabilities show your chance to actually make that hand by the river.

### Multiple Draws = Better Equity

Having multiple draws simultaneously (like flush draw + straight draw) gives you much higher equity because you have more ways to improve.

## Technical Implementation

### Files Added/Modified

1. **src/core/draw_evaluator.py** (NEW)
   - Detects all draw types
   - Returns list of active draws

2. **src/core/simulator.py** (MODIFIED)
   - Now tracks draw probabilities
   - Returns both hand and draw probabilities

3. **src/gui/draws_display.py** (NEW)
   - Display widget for draw probabilities
   - Shows flop and turn percentages

4. **src/gui/app.py** (MODIFIED)
   - Added draws display section
   - Increased window size to accommodate new table

5. **tests/test_draw_evaluator.py** (NEW)
   - 11 comprehensive tests for draw detection

## Test Results

All 49 tests passing (38 original + 11 new):
- Card tests: 8/8 ✓
- Deck tests: 8/8 ✓
- Hand evaluator tests: 16/16 ✓
- Simulator tests: 6/6 ✓
- **Draw evaluator tests: 11/11 ✓** (NEW)

## Performance

Draw detection adds minimal overhead:
- 10,000 simulations still complete in <1 second
- Draw evaluation is O(n) where n = number of cards

## Common Draw Probabilities

### Flush Draw (9 outs)
- Flop to Turn: ~19%
- Turn to River: ~19%
- Flop to River: ~35%

### OESD (8 outs)
- Flop to Turn: ~17%
- Turn to River: ~17%
- Flop to River: ~32%

### Gutshot (4 outs)
- Flop to Turn: ~8.5%
- Turn to River: ~8.5%
- Flop to River: ~17%

### Two Overcards (6 outs)
- Flop to Turn: ~13%
- Turn to River: ~13%
- Flop to River: ~24%

## Try It Out!

Run the demo:
```bash
python demo_draws.py
```

Launch the GUI:
```bash
python src/main.py
```

## Notes

- Backdoor draws only show on flop/turn (not river)
- Overcards only show on flop/turn (meaningless on river)
- Draw percentages show probability of HAVING the draw
- Made hand percentages show probability of COMPLETING

Enjoy analyzing your draws!
