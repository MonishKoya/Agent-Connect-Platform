from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    
    while queue:
        vertex = queue.popleft()
        print(vertex, end=' ')  
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }
    
    print("BFS starting from vertex 'A':")
    bfs(graph, 'A')
    





import heapq
from typing import Dict, List, Tuple

class AStar:
    def __init__(self, graph: Dict, heuristic: Dict[Tuple, float]):
        self.graph = graph  
        self.heuristic = heuristic  

    def a_star(self, start: str, goal: str) -> List[str]:
        open_list = [(0, start, [start])]
        heapq.heapify(open_list)
        
        g_scores = {start: 0}  
        f_scores = {start: self.heuristic[start, goal]}  
        
        while open_list:
            f_score, current, path = heapq.heappop(open_list)
            
            if current == goal:
                return path
                
            for neighbor, cost in self.graph[current].items():
                tentative_g_score = g_scores[current] + cost
                
                if neighbor not in g_scores or tentative_g_score < g_scores[neighbor]:
                    g_scores[neighbor] = tentative_g_score
                    f_scores[neighbor] = tentative_g_score + self.heuristic[neighbor, goal]
                    new_path = path + [neighbor]
                    heapq.heappush(open_list, (f_scores[neighbor], neighbor, new_path))
        
        return None  +

if __name__ == "__main__":
    graph = {
        'A': {'B': 4, 'C': 2},
        'B': {'A': 4, 'D': 3, 'E': 1},
        'C': {'A': 2, 'F': 5},
        'D': {'B': 3},
        'E': {'B': 1, 'F': 2},
        'F': {'C': 5, 'E': 2}
    }
    
    heuristic = {
        ('A', 'F'): 5,
        ('B', 'F'): 3,
        ('C', 'F'): 4,
        ('D', 'F'): 2,
        ('E', 'F'): 1,
        ('F', 'F'): 0
    }
    
    astar = AStar(graph, heuristic)
    path = astar.a_star('A', 'F')
    
    if path:
        print(f"Path found: {' -> '.join(path)}")
        total_cost = sum(graph[path[i]][path[i+1]] for i in range(len(path)-1))
        print(f"Total cost: {total_cost}")
    else:
        print("No path found")
