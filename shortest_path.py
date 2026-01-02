import heapq
from traffic import traffic_factor

def find_best_route(graph, start, end):
    pq = [(0, start)]
    dist = {node: float('inf') for node in graph}
    prev = {}

    dist[start] = 0

    while pq:
        cost, node = heapq.heappop(pq)

        if node == end:
            break

        for neighbor, distance, traffic in graph[node]:
            effective_cost = distance * traffic_factor(traffic)
            new_cost = cost + effective_cost

            if new_cost < dist[neighbor]:
                dist[neighbor] = new_cost
                prev[neighbor] = node
                heapq.heappush(pq, (new_cost, neighbor))

    path = []
    cur = end
    while cur in prev:
        path.append(cur)
        cur = prev[cur]
    path.append(start)
    path.reverse()

    return path, dist[end]
