# Solving a puzzle by trying every arrangement: Imagine assigning n unique tasks to n unique workers.

# Conceptual: costs[worker][task]
def solve_assignment_problem(costs):
    num_workers = len(costs)
    min_cost = float('inf')
    assignments = list(range(num_workers))
    # Iterate through all n! permutations of task assignments
    for p in permutations(assignments):
        current_cost = sum(costs[i][p[i]] for i in range(num_workers))
        min_cost = min(min_cost, current_cost)
    return min_cost
from itertools import permutations
# Example usage
costs = [
    [10, 2, 8],
    [5, 7, 6],
    [9, 4, 3]
]
min_cost = solve_assignment_problem(costs)
print(f"The minimum cost for the assignment problem is: {min_cost}")
print(f"Completed assignment problem with {len(costs)} workers and tasks.")