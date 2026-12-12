from itertools import combinations as C

red_edges = {(0, 1), (2, 3), (4, 5), (6, 7)}
possible_blue = [pair for pair in C(range(0, 8), 2) if pair not in red_edges]

def red_joins(paths, blue):  # find all possible Red joins
    for p, q in C(paths, 2):
        for a in p:
            for b in q:
                if frozenset({a, b}) not in blue:
                    yield [r for r in paths if r not in (p, q)] + [(p[a == p[0]], q[b == q[0]])]

def can_connect(two, blue):  # no Blue edge between the two final paths
    return all(frozenset({x, y}) not in blue for x in two[0] for y in two[1])

def red_wins(blue):
    for three in red_joins(red_edges, blue): # first Red join
        ends = [v for p in three for v in p]
        replies = [set()] + [{frozenset({a, b})} for a, b in C(ends, 2)]

        survived_all_replies = True

        # Blue reply
        for r in replies:
            blocked_after_reply = blue | r
            found_valid_two = False

            # final move
            for two in red_joins(three, blocked_after_reply):
                if can_connect(two, blocked_after_reply):
                    found_valid_two = True
                    break

            if not found_valid_two:
                survived_all_replies = False
                break

        if survived_all_replies:
            return True

    return False

win = 0
loss = 0
for blocked in range(6):
    for edges in C(possible_blue, blocked):
        if red_wins(set(edges)):
            win += 1
        else:
            loss += 1

print(win, loss)