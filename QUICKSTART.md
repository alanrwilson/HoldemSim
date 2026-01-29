# Quick Start Guide

## Running the Application

```bash
python src/main.py
```

## Basic Usage

### Example 1: Pocket Aces
1. Select hole cards: `Ah` and `As`
2. Leave community cards blank
3. Click "Calculate Probabilities"
4. View results showing high pair/two pair probability

### Example 2: Suited Connectors
1. Select hole cards: `7h` and `8h`
2. Leave community cards blank
3. Click "Calculate Probabilities"
4. View results showing flush (~6%) and straight potential

### Example 3: Known Flop
1. Select hole cards: `Ah` and `Ks`
2. Select flop: `Qd`, `Jc`, `Th`
3. Leave turn and river blank
4. Click "Calculate Probabilities"
5. View results showing flopped straight (100%)

## Card Notation

- **Ranks**: `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `T` (Ten), `J` (Jack), `Q` (Queen), `K` (King), `A` (Ace)
- **Suits**: `c` (clubs), `d` (diamonds), `h` (hearts), `s` (spades)
- **Example**: `Ah` = Ace of hearts, `Kd` = King of diamonds

## Tips

- More simulations = better accuracy but slower (default: 10,000)
- All three flop cards must be specified together (or none)
- Turn and river can be specified independently
- Each card can only be selected once

## Interpreting Results

The results table shows three columns:
- **Flop %**: Probability after the flop (3 community cards)
- **Turn %**: Probability after the turn (4 community cards)
- **River %**: Probability after the river (5 community cards)

Each row represents a hand type, ordered from best (Royal Flush) to worst (High Card).

## Common Test Cases

### Test 1: Pocket Pair Set Probability
- Hole: Any pocket pair (e.g., `Kh Ks`)
- Expected: ~12% to hit three of a kind by flop

### Test 2: Flush Draw
- Hole: Two suited cards (e.g., `9h 8h`)
- Expected: ~6% to hit flush by river

### Test 3: Straight Draw
- Hole: Two connectors (e.g., `9h 8s`)
- Expected: ~8% to hit straight by river

## Troubleshooting

**Error: "Both hole cards are required!"**
- Make sure to select both rank AND suit for each hole card

**Error: "Duplicate cards detected!"**
- Each card can only be selected once
- Check all selections for duplicates

**Slow performance**
- Reduce number of simulations
- Close other applications

## Running Tests

```bash
# Run all tests
python -m unittest discover tests -v

# Run integration tests
python test_integration.py
```

## Project Structure Overview

```
src/
├── main.py              # Run this file to start the application
├── core/                # Core poker logic
│   ├── card.py          # Card representation
│   ├── deck.py          # Deck management
│   ├── hand_evaluator.py # Hand classification
│   └── simulator.py     # Monte Carlo engine
└── gui/                 # User interface
    ├── app.py           # Main window
    ├── card_selector.py # Card dropdowns
    └── results_display.py # Results table
```
