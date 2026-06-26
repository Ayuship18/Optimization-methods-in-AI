# Scipy implementation of the Diet Problem

from scipy.optimize import linprog

# Foods: brown bread, cheese, butter, beans, spinach
# Variables represent quantity in units of 100g

# Cost per 100g (EUR)
costs = [3, 7, 7, 5, 2]

# Nutritional values per 100g
#                 bread  cheese  butter  beans  spinach
protein_per  = [  8.3,   24.9,   0.4,   6.0,   5.1  ]
calorie_per  = [  246,    423,   793,    93,    26   ]
calcium_per  = [  17.2,   810,   14.8,  61.6,  595  ]
iron_per     = [  2.01,  0.57,  0.16,  2.05,   4.0  ]

# Minimum requirements
min_protein = 70
min_calorie = 3000
min_calcium = 80
min_iron    = 12

# linprog only supports <= constraints, so we negate >= constraints
A_ub = [
    [-x for x in protein_per],
    [-x for x in calorie_per],
    [-x for x in calcium_per],
    [-x for x in iron_per],
]

b_ub = [-min_protein, -min_calorie, -min_calcium, -min_iron]

# All quantities must be non-negative
bounds = [(0, None)] * 5

result = linprog(costs, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

# Output
foods = ['Brown bread', 'Cheese', 'Butter', 'Beans', 'Spinach']

print("Diet Problem - Scipy Solution")
print("=" * 35)
if result.success:
    print(f"Minimum cost: {result.fun:.2f} EUR")
    print("\nOptimal quantities (100g units):")
    for food, qty in zip(foods, result.x):
        print(f"  {food}: {qty:.4f}")
else:
    print("No solution found:", result.message)