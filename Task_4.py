
import pandas as pd
from adjacency_list_graph import AdjacencyListGraph
import heapq
import random
import time
import matplotlib.pyplot as plt





# using Prim Algorithm


class MinHeapPriorityQueue:
    def __init__(self, key_func):
        self.heap = []
        self.key_func = key_func
        self.pos = {}

    def insert(self, u):
        self.heap.append(u)
        self.pos[u] = len(self.heap) - 1
        self._sift_up(len(self.heap) - 1)

    def extract_min(self):
        min_elem = self.heap[0]
        last = self.heap.pop()
        if self.heap:
            self.heap[0] = last
            self.pos[last] = 0
            self._sift_down(0)
        del self.pos[min_elem]
        return min_elem

    def decrease_key(self, u, new_val):
        self._sift_up(self.pos[u])

    def get_size(self):
        return len(self.heap)

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.key_func(self.heap[i]) < self.key_func(self.heap[parent]):
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                self.pos[self.heap[i]] = i
                self.pos[self.heap[parent]] = parent
                i = parent
            else:
                break

    def _sift_down(self, i):
        n = len(self.heap)
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            smallest = i
            if left < n and self.key_func(self.heap[left]) < self.key_func(self.heap[smallest]):
                smallest = left
            if right < n and self.key_func(self.heap[right]) < self.key_func(self.heap[smallest]):
                smallest = right
            if smallest != i:
                self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
                self.pos[self.heap[i]] = i
                self.pos[self.heap[smallest]] = smallest
                i = smallest
            else:
                break

def prim(G, r):
    card_V = G.get_card_V()
    pi = [None] * card_V
    visited = [False] * card_V
    key = [float('inf')] * card_V
    key[r] = 0

    queue = MinHeapPriorityQueue(lambda u: key[u])
    for u in range(card_V):
        queue.insert(u)

    while queue.get_size() > 0:
        u = queue.extract_min()
        visited[u] = True
        for edge in G.get_adj_list(u):
            v = edge.get_v()
            weight = edge.get_weight()
            if not visited[v] and weight < key[v]:
                pi[v] = u
                key[v] = weight
                queue.decrease_key(v, weight)

# building my graph
    mst = AdjacencyListGraph(card_V, False, True)
    for i in range(card_V):
        if pi[i] is not None:
            mst.insert_edge(pi[i], i, key[i])
    return mst



# creating simple dataset

vertices = ['A', 'B', 'C', 'D', 'E']
graph = AdjacencyListGraph(len(vertices), False, True)

edges = [
    ('A', 'B', 2),
    ('A', 'C', 1),
    ('A', 'D', 6),
    ('B', 'D', 3),
    ('C', 'E', 1),
    ('E', 'D', 1)
]

for a, b, wt in edges:
    graph.insert_edge(vertices.index(a), vertices.index(b), wt)

mst_ = prim(graph, 0)

print("Minimum Spanning Tree edges:")
for i_local in range(len(vertices)):
    for e in mst_.get_adj_list(i_local):
        j_local = e.get_v()
        if i_local < j_local:  # avoid duplicates
            print(f"{vertices[i_local]} - {vertices[j_local]}: {e.get_weight()}")

# Correct total weight calculation
total_weight = sum(
    e.get_weight()
    for i_local in range(len(vertices))
    for e in mst_.get_adj_list(i_local)
    if i_local < e.get_v()
)
print("\nTotal weight of MST:", total_weight)


# loading the Excel file for the london underground

excel_file = "london_underground_data.xlsx"
df = pd.read_excel(excel_file, header=None)
edges_df = df.dropna(subset=[1, 2, 3])

unique_edges = {}
for _, row in edges_df.iterrows():
    u, v, w = row[1], row[2], int(row[3])
    key_edge = tuple(sorted((u, v)))
    if key_edge not in unique_edges or w < unique_edges[key_edge]:
        unique_edges[key_edge] = w

edges = [(u, v, w) for (u, v), w in unique_edges.items()]
vertices = sorted(set([u for u, v, w in edges] + [v for u, v, w in edges]))
index = {v: i for i, v in enumerate(vertices)}

graph = AdjacencyListGraph(len(vertices), directed=False, weighted=True)
for u, v, w in edges:
    if not graph.has_edge(index[u], index[v]):
        graph.insert_edge(index[u], index[v], w)

print("\nTask 4b Part 1: London Underground\n")
print(f"Stations: {len(vertices)}")
print(f"Connections: {len(edges)}")


# Compute MST (Prim)

mst_graph = prim(graph, 0)
mst_edges = []
mst_set = set()
for u in range(mst_graph.get_card_V()):
    for edge in mst_graph.get_adj_list(u):
        v = edge.get_v()
        if u < v:
            mst_edges.append((u, v, edge.get_weight()))
            mst_set.add((vertices[u], vertices[v]))

original_set = {tuple(sorted((u, v))) for u, v, w in edges}
redundant = original_set - mst_set
total_weight = sum(edge[2] for edge in mst_edges)

print(f"\nCore backbone: {len(mst_edges)} edges")
print(f"Total time: {total_weight} min\n")
print(f"Redundant connections: {len(redundant)}\n")
print("First 10 Redundant Connections:")
for i, (u, v) in enumerate(list(redundant)[:10]):
    w = graph.find_edge(index[u], index[v]).get_weight()
    print(f"{i+1}. {u} - {v}: {w} min")


# Impact Analysis


def dijkstra(graph, index, source):
    n = graph.get_card_V()
    dist = [float('inf')] * n
    prev = [None] * n
    dist[index[source]] = 0
    visited = [False] * n
    heap = [(0, index[source])]

    while heap:
        d, u = heapq.heappop(heap)
        if visited[u]:
            continue
        visited[u] = True
        for edge in graph.get_adj_list(u):
            v = edge.get_v()
            w = edge.get_weight()
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, prev

def reconstruct_path(prev, index, source, target):
    path = []
    u = index[target]
    while u is not None:
        path.append(u)
        u = prev[u]
    path.reverse()
    return path

source_station = "Wimbledon"
target_station = "Stratford"

dist_full, prev_full = dijkstra(graph, index, source_station)
path_full = reconstruct_path(prev_full, index, source_station, target_station)
time_full = dist_full[index[target_station]]

backbone_graph = AdjacencyListGraph(len(vertices), directed=False, weighted=True)
for u, v in mst_set:
    w = graph.find_edge(index[u], index[v]).get_weight()
    backbone_graph.insert_edge(index[u], index[v], w)

dist_back, prev_back = dijkstra(backbone_graph, index, source_station)
path_back = reconstruct_path(prev_back, index, source_station, target_station)
time_back = dist_back[index[target_station]]

print("\nImpact Analysis: Wimbledon to Stratford\n")
print(f"Full network: {time_full} min, {len(path_full)} stops")
print(f"Backbone only: {time_back} min, {len(path_back)} stops")
print(f"Difference: +{time_back - time_full} min\n")
print("The redundant connections is there to maintain quicker route, if some links are closed.")
print("Alternative routes are provided for flexibility and shortcuts for any failure with the links.")


# Empirical Performance

print("\nTask 4b Part 2: Performance\n")
network_sizes = list(range(100, 1001, 100))
avg_times = []

#building a graph n network
for n in network_sizes:
    times = []
    for _ in range(5):
        g = AdjacencyListGraph(n, directed=False, weighted=True)
        for u in range(n):
            for v in range(u + 1, n):
                if random.random() < 0.05:
                    g.insert_edge(u, v, random.randint(1, 10))
        start = time.time()
        prim(g, 0)
        elapsed = (time.time() - start) * 1000
        times.append(elapsed)
    avg = sum(times) / len(times)
    avg_times.append(avg)
    print(f"n={n}: {avg:.2f} ms")

plt.figure(figsize=(8,5))
plt.plot(network_sizes, avg_times, marker='o', color='blue')
plt.title("Empirical MST calculation time vs network size (Prim)")
plt.xlabel("Number of stations (n)")
plt.ylabel("Average MST calculation time (ms)")
plt.grid(True)
plt.savefig("task4b_performance.png")
plt.show()
