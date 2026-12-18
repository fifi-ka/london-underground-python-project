# London Underground Network Analysis

A Python project analysing the London Underground network using graph algorithms and performance testing.

## Project Overview

This project models the London Underground as a weighted graph, where stations represent vertices and connections represent edges. It uses Prim's Minimum Spanning Tree algorithm to identify a core network backbone and investigates how redundant connections support alternative routes.

## Features

- Builds a graph using London Underground station and connection data.
- Implements Prim's Minimum Spanning Tree algorithm.
- Identifies redundant connections in the network.
- Compares routes using the full network and the MST backbone.
- Measures algorithm performance across different network sizes.
- Generates a graph showing calculation time against network size.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Graph algorithms
- Minimum Spanning Tree (Prim's algorithm)
- Dijkstra-style shortest-path analysis

## Key Results

| Measurement | Result |
|---|---:|
| Stations | 280 |
| Connections | 322 |
| MST edges | 279 |
| MST total weight | 649 minutes |
| Redundant connections | 43 |

### Route Comparison

The journey from Wimbledon to Stratford was compared:

- Full network: 50 minutes, 21 stops.
- MST backbone: 57 minutes, 28 stops.

This demonstrates how redundant connections can provide shorter alternative routes and improve network flexibility.

## Performance Analysis

The project measures Prim's algorithm across networks ranging from 100 to 1,000 vertices. The results show an overall increase in calculation time as network size grows, with some variation between measurements.

## How to Run

1. Install Python 3.
2. Install the required packages:

   `pip install pandas matplotlib openpyxl`

3. Ensure the London Underground dataset is in the project folder.
4. Run `Task_4.py`.

## Acknowledgements

The project uses supporting graph data structures based on the *Introduction to Algorithms* resources by Thomas H. Cormen and Linda Xiao. Please retain the original MIT licence and copyright notices in the supplied files.
