# 🐍 Python Early Exercises

Small programs I wrote in my first year of programming.
They are not fancy. They are the start of my journey. 😄
mostly some assignments, I lost most of them unfortunatly

## 📊 Graphs

| File | What it does |
|---|---|
| `graphs/connected_graph.py` | Checks if an undirected graph is connected, using a breadth-first search |
| `graphs/strongly_connected_graph.py` | Checks if a directed graph is strongly connected: node 0 must reach every node, and every node must reach node 0 |

You type the number of nodes. Then you type 1 or 0 for each possible link.

Example for `strongly_connected_graph.py`, a triangle of arrows 1→2→3→1:

```
3
1
0
0
1
1
0
```

Result: `le graphe est fortement connexe`

## 📝 Grammar generator

`grammar/grammar_generator.py` builds a grammar by asking you questions:

1. Which terminals do you want? (letters, digits or your own)
2. How many non-terminals, and which one is the axiom?
3. Optional left and right parts for each non-terminal
4. The rules of each non-terminal

It then saves the grammar to a text file.

## ▶️ How to run

```
python graphs/connected_graph.py
python graphs/strongly_connected_graph.py
python grammar/grammar_generator.py
```

You need Python 3.9 or newer. No other libraries.

## 🌱 Note

I wrote these as homework in my first year of studying, then fixed a bug in the strongly connected one later.
Newer projects are in my other repos.

---

<p align="center">Made by <a href="https://github.com/cicone170">Yacine</a> 🐍</p>