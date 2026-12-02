train_path = "roygbv"
def calc_distance(a,b, path):
    a_idx = path.index(a)
    b_idx = path.index(b)
    
    if a_idx == b_idx:
        return len(path)
    elif a_idx > b_idx:
        return len(path) - abs(a_idx - b_idx)
    
    return b_idx - a_idx
    
assert calc_distance("r", "r", train_path) == 6
assert calc_distance("r", "o", train_path) == 1
assert calc_distance("o", "r", train_path) == 5
assert calc_distance("v", "r", train_path) == 1
assert calc_distance("v", "b", train_path) == 5
assert calc_distance("b", "g", train_path) == 5

program = input()

acc = 0
current_waypoint = "r"
for_index = 0
for waypoint in program:
    #print(f"[{for_index}] Current waypoint: {current_waypoint} -> Next waypoint: {waypoint}")

    distance = calc_distance(current_waypoint, waypoint, train_path)
    #print(f"    Calculated distance: {distance}")

    acc += distance
    #print(f"    Accumulated distance: {acc}")

    current_waypoint = waypoint
    for_index += 1
    #print("-" * 40)
    
print(acc)
