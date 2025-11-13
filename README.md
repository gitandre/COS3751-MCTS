# 🧩 Connect Four — Monte Carlo Tree Search (MCTS)

A simple, pure-Python implementation of **Connect Four** with an **AI player using Monte Carlo Tree Search (MCTS / UCT)**.
Includes full game logic, UCB1 scoring, rollout simulation, and console-based gameplay.

---

## ⚙️ Features

* Classic **6×7 Connect Four** board
* Two players: `X` (P1) and `O` (P2)
* AI uses **Monte Carlo Tree Search** (UCT)
  – four textbook phases:

  1. **Selection** using UCB1
  2. **Expansion**
  3. **Simulation (Rollout)**
  4. **Back-propagation**
* Adjustable search parameters (`iterations`, exploration constant `C`)
* Pure Python — no dependencies beyond the standard library

---

## 🚀 How to Run

Save the script (e.g. `connect4_mcts.py`) and run:

```bash
python3 connect4_mcts.py
```

You’ll see the board printed to the console after each move:

```
. . . . . . .
. . . . . . .
. . . . . . .
. . . . . . .
. . . . . . .
X O X O X O X
AI (X) plays column 3
🌟🌟🌟Winner: X🌟🌟🌟
```

---

## 🧠 Algorithm Overview

### Monte Carlo Tree Search (UCT)

For each AI move:

1. **Selection**
   Traverse down the tree using
   [
   \text{UCB1} = \frac{U}{N} + C \sqrt{\frac{\ln N_{\text{parent}}}{N}}
   ]

2. **Expansion**
   Add one untried child node for a legal move.

3. **Simulation (Rollout)**
   Play random (lightly center-biased) moves until terminal.

4. **Back-Propagation**
   Update visit count `N` and total utility `U` for all nodes on the path.

After all iterations, choose the move whose child has the **highest N**.

---

## 🧩 Key Classes

| Class           | Purpose                                                 |
| --------------- | ------------------------------------------------------- |
| `Connect4`      | Board representation and rules (drop, win, legal moves) |
| `Node`          | Node in the MCTS search tree (tracks U, N, children)    |
| `MCTS`          | Implements the full algorithm                           |
| `print_board()` | Helper to show board state in console                   |

---

## ⚙️ Parameters

```python
mcts = MCTS(iterations=1000, C=math.sqrt(2))
```

| Parameter    | Description                                      | Default    |
| ------------ | ------------------------------------------------ | ---------- |
| `iterations` | Number of playouts per AI move                   | 1000       |
| `C`          | Exploration constant (balance exploit / explore) | √2 ≈ 1.414 |

Increase iterations for stronger play.

---

## 🧩 Symbols

| Symbol | Meaning    |
| ------ | ---------- |
| `X`    | Player 1   |
| `O`    | Player 2   |
| `.`    | Empty cell |

---

## 📚 References

* Russell & Norvig, *Artificial Intelligence: A Modern Approach (4th Ed)* — Ch. 5: Adversarial Search
* Browne et al., *A Survey of Monte Carlo Tree Search Methods*, IEEE TCIAIG (2012)

---

## 🛠️ Ideas for Extension

* Add **human vs AI** input via keyboard
* Display the board in Tkinter or Pygame
* Compare **MCTS** vs **Minimax + Alpha-Beta**
* Tune exploration constant `C`

