from wolf_goat_cabbage import WolfGoatCabbage
from searchGeneric import Searcher
from searchDepthFirst import Depth_first_search


problem = WolfGoatCabbage()

print("----- BFS Search -----")
# Searcher uses Breadth-First 
bfs = Searcher(problem)
bfs.search()

print("\n----- DFS Search -----")
dfs = Depth_first_search(problem)
dfs.search()

# I found both the BFS and DFS perform the same number of expansions for this problem.
# This is expected since the problem is small and both search strategies explore all paths.