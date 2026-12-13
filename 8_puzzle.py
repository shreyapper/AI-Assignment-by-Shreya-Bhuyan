import heapq

GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


MOVES = [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]


def manhattan(state):
    """Heuristic: sum of distances of each tile from its goal position."""
    total = 0
    for i, tile in enumerate(state):
        if tile != 0:
            goal_i = tile - 1
            total += abs(i // 3 - goal_i // 3) + abs(i % 3 - goal_i % 3)
    return total


def is_solvable(state):
    """A puzzle is solvable only if the number of inversions is even."""
    tiles = [t for t in state if t != 0]
    inversions = sum(1 for i in range(len(tiles))
                       for j in range(i + 1, len(tiles))
                       if tiles[i] > tiles[j])
    return inversions % 2 == 0


def get_neighbors(state):
    """Generate all states reachable by sliding the blank tile."""
    result = []
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for dr, dc, name in MOVES:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new = list(state)
            swap = nr * 3 + nc
            new[blank], new[swap] = new[swap], new[blank]
            result.append((tuple(new), name))
    return result


def solve(start):
    
    open_list = [(manhattan(start), 0, start)]
    parent = {start: (None, None)}     
    best_g = {start: 0}

    while open_list:
        f, g, state = heapq.heappop(open_list)

        if state == GOAL:             
            path = []
            while parent[state][0] is not None:
                prev, move = parent[state]
                path.append((move, state))
                state = prev
            return path[::-1]

        for nxt, move in get_neighbors(state):
            new_g = g + 1
            if nxt not in best_g or new_g < best_g[nxt]:
                best_g[nxt] = new_g
                parent[nxt] = (state, move)
                heapq.heappush(open_list, (new_g + manhattan(nxt), new_g, nxt))
    return None


def show(state):
    for i in range(0, 9, 3):
        print(" ".join(str(t) if t != 0 else "_" for t in state[i:i + 3]))
    print()


if __name__ == "__main__":
    start = (1, 2, 3,
             4, 0, 6,
             7, 5, 8)      

    print("Start state:")
    show(start)

    if not is_solvable(start):
        print("This puzzle is not solvable.")
    else:
        steps = solve(start)
        print(f"Solved in {len(steps)} move(s)!\n")
        for i, (move, state) in enumerate(steps, 1):
            print(f"Step {i}: Move blank {move}")
            show(state)