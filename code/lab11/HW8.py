from pulp import (
    LpProblem, LpMaximize, LpVariable, lpSum,
    value, LpBinary, PULP_CBC_CMD
)


# Each tuple: (node_u, node_v, weight)
edges = [
    ('A', 'B', 4),
    ('A', 'C', 7),
    ('B', 'E', 10),
    ('B', 'D', 3),
    ('B', 'C', 1),
    ('C', 'D', 8),
    ('C', 'F', 5),
    ('D', 'E', 5),
    ('D', 'F', 1),
    ('E', 'G', 4),
    ('E', 'F', 3),
    ('F', 'G', 9),
]

# all nodes in the graph
nodes = sorted({u for u, v, _ in edges} | {v for u, v, _ in edges})


prob = LpProblem("MaxWeightMatching", LpMaximize)

# Create binary variables, one per edge
x = {
    (u, v): LpVariable(f"x_{u}_{v}", cat=LpBinary)
    for u, v, _ in edges
}

# Objective
prob += lpSum(w * x[(u, v)] for u, v, w in edges), "TotalWeight"

# Degree constraints: each node used at most once
for node in nodes:
    incident = [x[(u, v)] for u, v, _ in edges if u == node or v == node]
    prob += lpSum(incident) <= 1, f"degree_{node}"


prob.solve(PULP_CBC_CMD(msg=0))

# ── Results
print("=" * 50)
print("Maximum Weight Matching — ILP Solution")
print("=" * 50)
print(f"Status       : {prob.status} (1 = Optimal)")
print(f"Optimal value: {value(prob.objective)}\n")

print("Matched edges:")
total = 0
for u, v, w in edges:
    if value(x[(u, v)]) > 0.5:
        print(f"  ({u}, {v})  weight = {w}")
        total += w
print(f"\nTotal weight of matching: {total}")