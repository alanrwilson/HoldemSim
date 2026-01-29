# Texas Hold'em Probability Simulator

A Python GUI application that calculates poker hand probabilities using Monte Carlo simulation. Input your hole cards and optional community cards to see the probability distribution of hand types at each street (flop, turn, river).

## Features

- **Monte Carlo Simulation**: Calculate hand probabilities through repeated random sampling
- **Flexible Input**: Specify hole cards (required) and any combination of community cards (optional)
- **Multi-Street Analysis**: View probabilities at flop, turn, and river
- **No External Dependencies**: Uses only Python standard library (tkinter included)
- **Fast Performance**: 10,000 simulations typically complete in under 1 second
- **User-Friendly GUI**: Simple interface with dropdown menus for card selection

## Installation

No installation required! This project uses only Python's standard library.

### Requirements

- Python 3.7 or higher
- tkinter (included with Python on Windows)

### Running the Application

```bash
python src/main.py
```

Or from the project root:

```bash
cd HoldemSim
python src/main.py
```

## Usage

1. **Select Hole Cards** (Required)
   - Choose rank (2-A) and suit (c/d/h/s) for both hole cards

2. **Select Community Cards** (Optional)
   - Specify known flop cards (all 3 or none)
   - Specify turn card (optional)
   - Specify river card (optional)

3. **Set Number of Simulations** (Default: 10,000)
   - More simulations = higher accuracy but slower
   - Recommended range: 1,000 - 100,000

4. **Click "Calculate Probabilities"**
   - Results appear in the table showing percentages for each hand type
   - Probabilities shown for flop, turn, and river

5. **Click "Clear All"** to reset and start over

## Example Scenarios

### Pocket Aces Pre-Flop
- **Input**: Ah As (no community cards)
- **Expected**: 100% pair at flop, ~12% chance to hit set by flop

### Suited Connectors
- **Input**: 7h 8h (no community cards)
- **Expected**: Increased flush and straight probabilities by river (~6% flush)

### Known Flop
- **Input**: Hole cards + complete flop
- **Expected**: Exact flop probability (100% for one hand type), varying turn/river probabilities

### Complete Board
- **Input**: All hole cards + flop + turn + river
- **Expected**: Deterministic result (100% probability for final hand)

## Project Structure

```
HoldemSim/
├── src/
│   ├── main.py                    # Entry point
│   ├── core/
│   │   ├── card.py                # Card representation
│   │   ├── deck.py                # Deck management
│   │   ├── hand_evaluator.py     # Hand classification logic
│   │   └── simulator.py           # Monte Carlo simulation engine
│   ├── gui/
│   │   ├── app.py                 # Main GUI application
│   │   ├── card_selector.py      # Card selection widgets
│   │   └── results_display.py    # Probability display widgets
│   └── utils/
│       └── constants.py           # Hand rankings, display names
├── tests/
│   ├── test_card.py
│   ├── test_deck.py
│   ├── test_hand_evaluator.py
│   └── test_simulator.py
├── requirements.txt
└── README.md
```

## Hand Rankings

The simulator evaluates hands according to standard Texas Hold'em rankings:

1. **Royal Flush**: A-K-Q-J-T of same suit
2. **Straight Flush**: Five consecutive cards of same suit
3. **Four of a Kind**: Four cards of same rank
4. **Full House**: Three of a kind + pair
5. **Flush**: Five cards of same suit
6. **Straight**: Five consecutive cards (including A-2-3-4-5 wheel)
7. **Three of a Kind**: Three cards of same rank
8. **Two Pair**: Two different pairs
9. **Pair**: Two cards of same rank
10. **High Card**: No made hand

## Running Tests

Run all tests:

```bash
python -m unittest discover tests -v
```

Run specific test files:

```bash
python -m unittest tests.test_card -v
python -m unittest tests.test_deck -v
python -m unittest tests.test_hand_evaluator -v
python -m unittest tests.test_simulator -v
```

## How It Works

### Monte Carlo Simulation

The simulator uses Monte Carlo methods to estimate probabilities:

1. Create a deck excluding known cards (hole cards + community cards)
2. For each iteration:
   - Shuffle the remaining deck
   - Deal unknown community cards
   - Evaluate the hand at each street (flop, turn, river)
   - Increment counters for each hand classification
3. Convert counts to probabilities by dividing by total iterations

### Hand Evaluation

The hand evaluator checks for all possible hands from highest to lowest:

- Evaluates all 7 cards (2 hole + 5 community) directly
- Optimized to avoid checking all C(7,5)=21 combinations
- Handles special cases like wheel straights (A-2-3-4-5)
- Correctly identifies flush over straight when both are possible

## Performance

- **10,000 simulations**: ~0.5-1.0 seconds (recommended)
- **100,000 simulations**: ~5-10 seconds (high accuracy)
- **1,000 simulations**: ~0.1 seconds (quick estimate)

## Accuracy

Simulation accuracy depends on the number of iterations:

- **1,000 iterations**: ±3% accuracy
- **10,000 iterations**: ±1% accuracy (default)
- **100,000 iterations**: ±0.3% accuracy

## Design Decisions

1. **No External Dependencies**: Maximizes portability and simplifies installation
2. **Direct 7-Card Evaluation**: More efficient than evaluating all 5-card combinations
3. **Background Threading**: Keeps GUI responsive during long simulations
4. **Flexible Community Cards**: Allows calculating probabilities at any street

## Limitations

- Simulations are probabilistic estimates, not exact calculations
- Does not consider opponent hands or game theory optimal play
- Single-threaded simulation (could be parallelized for speed)

## Future Enhancements

- Multi-way hand vs. hand equity calculations
- Range vs. range analysis
- Export results to CSV
- Visualization of probability distributions
- Exact probability calculations for small sample spaces

## License

This project is for educational purposes.

## Contributing

Contributions welcome! Please ensure all tests pass before submitting pull requests.

## Troubleshooting

### "No module named tkinter"

On Linux/Mac, you may need to install tkinter:

```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# macOS (if using system Python)
# tkinter should be included by default

# macOS (if using Homebrew Python)
brew install python-tk
```

### Slow Performance

- Reduce number of simulations for faster results
- Close other applications to free up CPU
- Consider using PyPy for 2-3x faster execution

### Card Selection Issues

- Make sure to select both rank AND suit for each card
- Each card can only be selected once (no duplicates)
- All three flop cards must be specified together

## Contact

For issues, questions, or suggestions, please open an issue on the project repository.
