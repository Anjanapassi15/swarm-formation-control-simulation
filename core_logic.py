import heapq

# -----------------------------
# Drone Class
# -----------------------------
class Drone:
    def __init__(self, drone_id, start, destination):
        self.id = drone_id
        self.position = start
        self.destination = destination
        self.status = "moving"

    def has_reached(self):
        return self.position == self.destination

    def next_move(self):
        x, y = self.position
        dx, dy = self.destination

        # Greedy movement towards destination
        if x < dx:
            return (x + 1, y)
        elif x > dx:
            return (x - 1, y)
        elif y < dy:
            return (x, y + 1)
        elif y > dy:
            return (x, y - 1)
        return (x, y)


# -----------------------------
# Decide next moves
# -----------------------------
def move_drones(drones):
    proposed_moves = {}

    for drone in drones:
        if drone.has_reached():
            drone.status = "done"
            proposed_moves[drone.id] = drone.position
        else:
            proposed_moves[drone.id] = drone.next_move()

    return proposed_moves


# -----------------------------
# Build conflict graph
# -----------------------------
def build_conflict_graph(proposed_moves, drones):
    graph = {}

    # Only active drones
    active_drones = [d for d in drones if not d.has_reached()]

    for d in active_drones:
        graph[d.id] = []

    for i in range(len(active_drones)):
        for j in range(i + 1, len(active_drones)):
            d1 = active_drones[i]
            d2 = active_drones[j]

            pos1 = proposed_moves[d1.id]
            pos2 = proposed_moves[d2.id]

            # Same or adjacent cell = conflict
            if pos1 == pos2 or (abs(pos1[0] - pos2[0]) <= 1 and abs(pos1[1] - pos2[1]) <= 1):
                graph[d1.id].append(d2.id)
                graph[d2.id].append(d1.id)

    return graph


# -----------------------------
# Resolve collisions using Heap (Priority Queue)
# -----------------------------
def resolve_collisions(drones, proposed_moves, graph):
    heap = []

    # Lower ID = higher priority
    for drone in drones:
        if not drone.has_reached():
            heapq.heappush(heap, (drone.id, drone.id))

    allowed_to_move = set()

    while heap:
        _, drone_id = heapq.heappop(heap)

        # No conflicts ? move freely
        if len(graph.get(drone_id, [])) == 0:
            allowed_to_move.add(drone_id)
        else:
            conflict = False
            for neighbor in graph[drone_id]:
                if neighbor in allowed_to_move:
                    conflict = True
                    break

            if not conflict:
                allowed_to_move.add(drone_id)

    # Apply decisions
    for drone in drones:
        if drone.has_reached():
            drone.status = "done"
        elif drone.id in allowed_to_move:
            drone.status = "moving"
        else:
            drone.status = "waiting"
            proposed_moves[drone.id] = drone.position

    return proposed_moves


# -----------------------------
# Update positions
# -----------------------------
def update_positions(drones, proposed_moves):
    for drone in drones:
        if not drone.has_reached():
            drone.position = proposed_moves[drone.id]


# -----------------------------
# Visualization (Grid Display)
# -----------------------------
def display_grid(drones, size=10):
    grid = [["." for _ in range(size)] for _ in range(size)]

    for drone in drones:
        x, y = drone.position
        if 0 <= x < size and 0 <= y < size:
            grid[y][x] = f"D{drone.id}"

    print("\nGrid:")
    for row in grid:
        print(" ".join(row))


# -----------------------------
# Sample Data
# -----------------------------
def create_drones():
    return [
        Drone(1, (0, 0), (5, 5)),
        Drone(2, (5, 0), (0, 5)),
        Drone(3, (2, 2), (6, 6)),
    ]
