import heapq
import tkinter as tk
from tkinter import messagebox

# -----------------------------
# Graph data (real-life map example)
# -----------------------------
graph = {
    'A': {'B': 5, 'C': 2},
    'B': {'A': 5, 'D': 4, 'E': 2},
    'C': {'A': 2, 'B': 8, 'E': 7},
    'D': {'B': 4, 'E': 6, 'F': 3},
    'E': {'B': 2, 'C': 7, 'D': 6, 'F': 1},
    'F': {'D': 3, 'E': 1}
}

# -----------------------------
# Dijkstra’s Algorithm Function
# -----------------------------
def dijkstra(graph, start, end):
    queue = [(0, start, [])]
    visited = set()

    while queue:
        (cost, node, path) = heapq.heappop(queue)
        if node in visited:
            continue
        path = path + [node]
        visited.add(node)

        if node == end:
            return cost, path

        for neighbor, weight in graph[node].items():
            if neighbor not in visited:
                heapq.heappush(queue, (cost + weight, neighbor, path))

    return float("inf"), []

# -----------------------------
# GUI Functionality
# -----------------------------
def find_route():
    start = start_var.get()
    end = end_var.get()

    if start == end:
        messagebox.showinfo("Invalid", "Start and End cities must be different!")
        return

    distance, route = dijkstra(graph, start, end)
    if distance == float("inf"):
        messagebox.showerror("Error", "No route found!")
    else:
        result_label.config(text=f"Best route: {' → '.join(route)}\nTotal distance: {distance}")

# -----------------------------
# GUI Setup
# -----------------------------
window = tk.Tk()
window.title("Shortest Route Finder")
window.geometry("400x300")
window.config(bg="#f0f0f0")

title_label = tk.Label(window, text="Shortest Route Finder", font=("Arial", 16, "bold"), bg="#f0f0f0")
title_label.pack(pady=10)

frame = tk.Frame(window, bg="#f0f0f0")
frame.pack(pady=10)

# Dropdown menus for selecting start and end cities
cities = list(graph.keys())

tk.Label(frame, text="Start City:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, padx=10, pady=5)
start_var = tk.StringVar(value=cities[0])
start_menu = tk.OptionMenu(frame, start_var, *cities)
start_menu.grid(row=0, column=1)

tk.Label(frame, text="End City:", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=5)
end_var = tk.StringVar(value=cities[1])
end_menu = tk.OptionMenu(frame, end_var, *cities)
end_menu.grid(row=1, column=1)

# Button to find route
find_button = tk.Button(window, text="Find Best Route", command=find_route, font=("Arial", 12), bg="#4CAF50", fg="white", padx=10, pady=5)
find_button.pack(pady=10)

# Label to show results
result_label = tk.Label(window, text="", font=("Arial", 12), bg="#f0f0f0", fg="#333")
result_label.pack(pady=10)

window.mainloop()
