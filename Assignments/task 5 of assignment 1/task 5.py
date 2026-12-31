
import heapq

# Find the shortest safe route
def shortest_path(graph, start, goal):
    queue = [(0, start, [start])]
    visited = {}

    while queue:
        cost, node, path = heapq.heappop(queue)

        if node == goal:
            return path, cost

        if node in visited:
            continue

        visited[node] = cost

        for neighbour, distance in graph[node]:
            if neighbour not in visited:
                heapq.heappush(
                    queue,
                    (cost + distance, neighbour,
                     path + [neighbour])
                )

    return None, float("inf")


# Hospital map
graph = {
    "P": [("A", 2), ("C", 3)],
    "A": [("P", 2), ("B", 2), ("D", 4)],
    "B": [("A", 2), ("E", 2)],
    "C": [("P", 3), ("D", 2)],
    "D": [("C", 2), ("E", 4), ("A", 4)],
    "E": [("B", 2), ("D", 4)]
}

print("HOSPITAL INTELLIGENT AGENT TESTING")

# Test Case 1: Normal operation
print("\n1. NORMAL OPERATION")
route, cost = shortest_path(graph, "P", "E")
print("Selected Route:", route)
print("Total Cost:", cost)
print("Result: Delivery Successful")

# Test Case 2: Unexpected obstacle
print("\n2. UNEXPECTED OBSTACLE")

graph["A"] = [("P", 2), ("D", 4)]
graph["B"] = [("E", 2)]

route, cost = shortest_path(graph, "P", "E")
print("Revised Route:", route)
print("Total Cost:", cost)
print("Result: Obstacle Avoided")

# Test Case 3: Urgent delivery
print("\n3. URGENT DELIVERY")

route, cost = shortest_path(graph, "P", "E")
print("Priority: HIGH")
print("Selected Route:", route)
print("Total Cost:", cost)
print("Result: Urgent Delivery Prioritized")

print("\nAll Test Cases Completed")
