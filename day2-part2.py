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


distances_dict = {}

for waypoint in train_path:
    distances_dict[waypoint] = {}

for waypoint_a in train_path:
    for waypoint_b in train_path:
        distances_dict[waypoint_a][waypoint_b] = calc_distance(waypoint_a, waypoint_b, train_path)
       
distances_ordered_dict = {}   
for key in distances_dict.keys():
    distances_ordered_dict[key] = sorted(distances_dict[key].items(), key=lambda item: item[1], reverse=True)
    

#print(distances_ordered_dict)

def get_furthest_waypoint(current_waypoint, availables_waypoints):
    filtered_dict = dict(filter(lambda item: item[0] in availables_waypoints, distances_ordered_dict[current_waypoint]))
    if len(filtered_dict) == 0:
        return
    return list(filtered_dict.items())[0]

assert get_furthest_waypoint("r", train_path) == ("r", 6)
assert get_furthest_waypoint("o", train_path) == ("o", 6)
assert get_furthest_waypoint("y", train_path) == ("y", 6)
assert get_furthest_waypoint("g", train_path) == ("g", 6)
assert get_furthest_waypoint("b", train_path) == ("b", 6)
assert get_furthest_waypoint("v", train_path) == ("v", 6)

def remove_char(string,char):
    if char not in string:
        return string
    
    char_index = string.index(char)
    result = list(string) if isinstance(string, str) else string
    del result[char_index]

    return "".join(result)
    
assert remove_char("robot", "r") == "obot"
assert remove_char("banana", "a") == "bnana"
assert remove_char("hello", "l") == "helo"
assert remove_char("python", "z") == "python"
assert remove_char("abc", "c") == "ab"
assert remove_char(remove_char("robot", "r"), "o") == "bot"
assert remove_char(remove_char("banana", "a"), "b") == "nana"
assert remove_char(remove_char("hello", "l"), "e") == "hlo"
assert remove_char(remove_char("python", "p"), "n") == "ytho"
assert remove_char(remove_char(remove_char("abcdef", "a"), "c"), "e") == "bdf"

program = input()
acc = 0
initial_waypoint = "r"

while program:
    print(f"\nCurrent program: {program}")
    print(f"Current waypoint: {initial_waypoint}")
    print(f"Accumulated distance: {acc}")

    fw = get_furthest_waypoint(initial_waypoint, program)
    print(f"Furthest waypoint found: {fw[0]} (distance: {fw[1]})")

    initial_waypoint = fw[0]
    program = remove_char(program, fw[0])
    acc += fw[1]

    print(f"Updated program: {program}")
    print(f"Updated waypoint: {initial_waypoint}")
    print(f"New accumulated distance: {acc}")
    print("-" * 50)

print(f"\nFINAL ACC: {acc}")
