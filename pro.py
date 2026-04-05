import tkinter as tk
from collections import deque
import heapq

# Graph
graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'D': 2, 'E': 5},
    'C': {'E': 1},
    'D': {'F': 3},
    'E': {'F': 2},
    'F': {}
}

heuristic = {
    'A': 7, 'B': 6, 'C': 2,
    'D': 3, 'E': 1, 'F': 0
}

pos = {
    'A': (120, 150),
    'B': (250, 80),
    'C': (250, 220),
    'D': (400, 80),
    'E': (400, 220),
    'F': (550, 150)
}

# Window
root = tk.Tk()
root.title("AI Pathfinding Visualizer")
root.geometry("1000x650")
root.configure(bg="#1e1e2f")

# CENTER FRAME (IMPORTANT)
main_frame = tk.Frame(root, bg="#1e1e2f")
main_frame.place(relx=0.5, rely=0.5, anchor="center")

# Title
title = tk.Label(main_frame, text="AI Pathfinding Visualizer",
                 font=("Arial", 20, "bold"),
                 bg="#1e1e2f", fg="white")
title.pack(pady=10)

# Buttons
btn_frame = tk.Frame(main_frame, bg="#1e1e2f")
btn_frame.pack(pady=10)

def style_button(text, cmd):
    return tk.Button(btn_frame, text=text, command=cmd,
                     bg="#4CAF50", fg="white",
                     font=("Arial", 10, "bold"),
                     padx=15, pady=5, bd=0)

# Buttons
tk.Button(btn_frame, text="BFS", command=lambda: run_bfs(),
          bg="#4CAF50", fg="white").grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="DFS", command=lambda: run_dfs(),
          bg="#4CAF50", fg="white").grid(row=0, column=1, padx=10)
tk.Button(btn_frame, text="A*", command=lambda: run_astar(),
          bg="#4CAF50", fg="white").grid(row=0, column=2, padx=10)
tk.Button(btn_frame, text="Hill Climbing", command=lambda: run_hill(),
          bg="#4CAF50", fg="white").grid(row=0, column=3, padx=10)

# Card (center white box)
card = tk.Frame(main_frame, bg="white", width=700, height=350)
card.pack(pady=15)
card.pack_propagate(False)

canvas = tk.Canvas(card, bg="white", highlightthickness=0)
canvas.pack(fill="both", expand=True)

# Output (CENTERED)
output = tk.Label(main_frame, text="",
                  bg="#1e1e2f", fg="white",
                  font=("Arial", 14, "bold"))
output.pack(pady=10)

# Draw graph
def draw_graph(path=[]):
    canvas.delete("all")

    for node in graph:
        for neighbor in graph[node]:
            x1, y1 = pos[node]
            x2, y2 = pos[neighbor]

            color = "gray"
            if node in path and neighbor in path:
                if path.index(neighbor) == path.index(node) + 1:
                    color = "red"

            canvas.create_line(x1, y1, x2, y2, fill=color, width=2)

    for node in pos:
        x, y = pos[node]
        canvas.create_oval(x-20, y-20, x+20, y+20,
                           fill="#87CEEB")
        canvas.create_text(x, y, text=node)

# Animation
def animate(path, i=0):
    if i <= len(path):
        draw_graph(path[:i])
        root.after(400, animate, path, i+1)

# BFS
def run_bfs():
    queue = deque([['A']])
    visited = []

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == 'F':
            output.config(text="BFS Path: " + " → ".join(path))
            animate(path)
            return

        if node not in visited:
            visited.append(node)
            for n in graph[node]:
                queue.append(path + [n])

# DFS
def run_dfs():
    stack = [['A']]
    visited = []

    while stack:
        path = stack.pop()
        node = path[-1]

        if node == 'F':
            output.config(text="DFS Path: " + " → ".join(path))
            animate(path)
            return

        if node not in visited:
            visited.append(node)
            for n in graph[node]:
                stack.append(path + [n])

# A*
def run_astar():
    pq = [(0, 'A')]
    cost = {'A': 0}
    parent = {'A': None}

    while pq:
        _, current = heapq.heappop(pq)

        if current == 'F':
            break

        for n in graph[current]:
            new_cost = cost[current] + graph[current][n]

            if n not in cost or new_cost < cost[n]:
                cost[n] = new_cost
                heapq.heappush(pq, (new_cost + heuristic[n], n))
                parent[n] = current

    path = []
    node = 'F'
    while node:
        path.append(node)
        node = parent[node]

    path.reverse()

    output.config(text="A* Path: " + " → ".join(path))
    animate(path)

# Hill Climbing
def run_hill():
    current = 'A'
    path = [current]

    while current != 'F':
        neighbors = list(graph[current].keys())
        next_node = min(neighbors, key=lambda x: heuristic[x])
        path.append(next_node)
        current = next_node

    output.config(text="Hill Climbing Path: " + " → ".join(path))
    animate(path)

draw_graph()
root.mainloop()
