# Video Poker Solver

Finds the mathematically best play for any **Jacks or Better** video poker hand by checking every possible draw.

Give it a 5-card hand and it tries all 32 ways to hold or discard, scores every possible replacement hand, and reports the hold with the highest expected value (EV).


1. **Cards as numbers.** Each card is an integer from 0 to 51: `rank * 4 + suit`. Rank is `card // 4` and suit is `card % 4`.
2. **Hand ranking.** Each 5-card hand is summarized into rank counts and per-suit rank lists. That summary identifies straights, flushes, and paired hands (pair, two pair, trips, full house, quads).
3. **Expected value.** For each hold, the solver enumerates every possible draw from the 47 unseen cards, scores each resulting hand with the paytable, and averages the payouts.
4. **Best decision.** It compares all 32 holds, from keeping all five cards to drawing five new ones, and keeps the highest EV.

Evaluating one dealt hand scores **2,598,960 final hands**, which takes about 6 seconds in pure Python.

| Cards drawn | Holds checked | Draws per hold |
|---|---|---|
| 0 | 1 | 1 |
| 1 | 5 | 47 |
| 2 | 10 | 1,081 |
| 3 | 10 | 16,215 |
| 4 | 5 | 178,365 |
| 5 | 1 | 1,533,939 |

## Paytable (9/6 Jacks or Better, per coin)

| Hand | Pays |
|---|---|
| Royal flush | 800 |
| Straight flush | 50 |
| Four of a kind | 25 |
| Full house | 9 |
| Flush | 6 |
| Straight | 4 |
| Three of a kind | 3 |
| Two pair | 2 |
| Jacks or better | 1 |

## Usage

Requires Python 3.8 or newer. No packages needed.

To analyze a different hand, change the hand string in the `bestChoice(...)` call at the bottom of `vidpok.py`. Cards are written as rank + suit: ranks `2-9 T J Q K A`, suits `c d h s`.

## Possible next steps

- Solve every possible deal and compute the game's overall return (99.54% for 9/6 Jacks or Better with perfect play)
- Speed up evaluation with lookup tables or Numba
- Support other paytables, such as Deuces Wild
- Generate a printable strategy chart
