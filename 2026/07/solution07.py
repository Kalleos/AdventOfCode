from dataclasses import dataclass


@dataclass
class Location:
    def __init__(self, label: str, x: int = None, y: int = None, delta_x: int = None, delta_y: int = None,
                 relLocA: str = None, relLocB: str = None):
        self.label = label
        self.x = x
        self.y = y
        self.delta_x = delta_x
        self.delta_y = delta_y
        self.relLocA = relLocA
        self.relLocB = relLocB


def parse_input(filename: str) -> dict[str, Location]:
    lines = []
    with open(filename) as file:
        lines = file.read().splitlines()
    locs = {}
    for line in lines:
        splitted = line.split(" ")
        label = splitted[0]
        if splitted[2] == "at":
            x, y = (int(x) for x in splitted[3].split(","))
            loc = Location(label=label, x=x, y=y)
            locs[label] = loc
        if splitted[2] == "between":
            loc = Location(label=label, relLocA=splitted[3], relLocB=splitted[5])
            locs[label] = loc
        if splitted[3] == "from":
            delta_x, delta_y = (int(x) for x in splitted[2].split(","))
            relLocA = splitted[4]
            loc = Location(label=label, delta_x=delta_x, delta_y=delta_y, relLocA=relLocA)
            locs[label] = loc

    return locs


def has_xy(loc: Location) -> bool:
    return loc.x is not None and loc.y is not None


def solve(filename: str):
    locs = parse_input(filename)
    to_visit = ["SHOVEL"]
    while len(to_visit) > 0:
        loc = locs[to_visit[-1]]
        if has_xy(loc):
            to_visit.pop()
            continue
        if loc.relLocA and loc.relLocB:
            loc_a = locs[loc.relLocA]
            loc_b = locs[loc.relLocB]
            if not has_xy(loc_a):
                to_visit.append(loc_a.label)
            if not has_xy(loc_b):
                to_visit.append(loc_b.label)
            if has_xy(loc_a) and has_xy(loc_b):
                loc.x = (loc_a.x + loc_b.x) / 2
                loc.y = (loc_a.y + loc_b.y) / 2
            continue
        if loc.relLocA and not loc.relLocB:
            loc_a = locs[loc.relLocA]
            if not has_xy(loc_a):
                to_visit.append(loc_a.label)
            if has_xy(loc_a):
                loc.x = loc_a.x + loc.delta_x
                loc.y = loc_a.y + loc.delta_y

    shovel_loc = locs["SHOVEL"]
    result = (shovel_loc.x, shovel_loc.y)

    print(result)
    return result


if __name__ == '__main__':
    assert solve('test_input') == (10185, 13797)
    assert solve('input') == (14478, 11722)
