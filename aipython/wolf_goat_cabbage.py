from searchProblem import Search_problem, Arc

class WolfGoatCabbage(Search_problem):
    def __init__(self):
        # State: (Farmer, Wolf, Goat, Cabbage)
        # 0 = starting bank, 1 = destination bank
        self.start_state = (0, 0, 0, 0)
        self.goal_state = (1, 1, 1, 1)

    def start_node(self):
        return self.start_state

    def is_goal(self, node):
        return node == self.goal_state

    def neighbors(self, node):
        F, W, G, C = node
        res = []
        
        # 1.The farmer always moves to the other side
        new_F = 1 - F
        
        # 2. Possible moves: Farmer moves alone or takes an item that is on his side
        moves = [(new_F, W, G, C)] # Alone

        if W == F: moves.append((new_F, 1-W, G, C)) # With Wolf
        if G == F: moves.append((new_F, W, 1-G, C)) # With Goat
        if C == F: moves.append((new_F, W, G, 1-C)) # With Cabbage

        for next_state in moves:
            if self.is_valid_state(next_state):
                res.append(Arc(node, next_state, cost=1))
        
        return res

    def is_valid_state(self, state):
        F, W, G, C = state
        # Wolf and Goat alone (Farmer on other side)
        if W == G and F != W:
            return False
        # Goat and Cabbage alone (Farmer on other side)
        if G == C and F != G:
            return False
        return True

    def heuristic(self, n):
        return 0