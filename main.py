from core_logic import *
import time

# Create drones
drones = create_drones()

step = 0

while True:
    step += 1
    print(f"\n========== Step {step} ==========")

    # Core simulation steps
    proposed_moves = move_drones(drones)
    graph = build_conflict_graph(proposed_moves, drones)
    proposed_moves = resolve_collisions(drones, proposed_moves, graph)
    update_positions(drones, proposed_moves)

    # Show grid visualization
    display_grid(drones)

    # Show drone status
    for d in drones:
        print(f"Drone {d.id}: Position {d.position}, Status: {d.status}")

    time.sleep(0.5)  # delay for animation

    # Stop when all drones reach destination
    if all(d.has_reached() for d in drones):
        print("\nAll drones reached destination. Simulation complete.")
        break
