from pulp import *

# =============================================================================
# DISARIN311 Lab 12 – Part B: Shortest Path as ILP in PuLP
# =============================================================================
# Graph: nodes 1–7, node 1 = start, node 7 = destination
# Each binary variable x_ij = 1 if we travel along edge i→j, else 0
# =============================================================================

prob = LpProblem("Shortest_Path", LpMinimize)

# ── Edges: (from_node, to_node, cost) ─────────────────────────────────────────
edges = [
    (1, 2, 15),
    (1, 3, 10),
    (2, 7, 17),
    (2, 4,  6),
    (3, 4,  8),
    (3, 5,  4),
    (4, 5,  4),
    (4, 6,  5),
    (6, 7,  6),
    (6, 5,  2),
]

# ── Decision variables: binary, one per edge ──────────────────────────────────
x = {(i, j): LpVariable(f"x_{i}{j}", cat="Binary") for (i, j, c) in edges}

# ── Objective: minimize total travel cost ─────────────────────────────────────
prob += lpSum(c * x[i, j] for (i, j, c) in edges), "Total_Cost"

# ── Helper functions ──────────────────────────────────────────────────────────
def out_flow(n):
    return lpSum(x[i, j] for (i, j, c) in edges if i == n)

def in_flow(n):
    return lpSum(x[i, j] for (i, j, c) in edges if j == n)


prob += out_flow(1) - in_flow(1) == 1,  "flow_node_1"


prob += out_flow(7) - in_flow(7) == -1, "flow_node_7"

# Intermediate nodes: whatever flows in must flow out
for n in [2, 3, 4, 5, 6]:
    prob += out_flow(n) - in_flow(n) == 0, f"flow_node_{n}"


prob.solve(PULP_CBC_CMD(msg=0))


print(f"Status: {LpStatus[prob.status]}")
print(f"Shortest path cost: {int(value(prob.objective))}")

path_edges = [(i, j, c) for (i, j, c) in edges if value(x[i, j]) == 1]
print("\nEdges used:")
for (i, j, c) in path_edges:
    print(f"  {i} → {j}  (cost {c})")

current, path = 1, [1]
while current != 7:
    for (i, j, c) in path_edges:
        if i == current:
            path.append(j)
            current = j
            break
print("\nPath:", " → ".join(str(n) for n in path))