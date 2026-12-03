from itertools import product

from utils import Grid, Point

TEST = False
input_path = "./Inputs/2026-03-example.txt" if TEST else "./Inputs/2026-03.txt"


def task1(forest: Grid) -> int:
    trees = forest.find_all("#")
    squares = 0
    for tree in trees:
        trees_in_column = [
            other_tree.y
            for other_tree in trees
            if other_tree.x == tree.x and other_tree.y > tree.y
        ]
        trees_in_row = [
            other_tree.x
            for other_tree in trees
            if other_tree.y == tree.y and other_tree.x > tree.x
        ]

        for location in product(trees_in_row, trees_in_column):
            if location[0] - tree.x == location[1] - tree.y:  # checks if square
                if forest.get_point(location) == "#":
                    squares += 1

    return squares


def task2(forest: Grid) -> int:
    trees = forest.find_all("#")
    squares = 0
    while len(trees) > 3:  # Must be at least four trees remaning to make a square
        current = trees.pop(0)
        for tree in trees:
            x, y = tree.x - current.x, tree.y - current.y
            corners = [
                current,
                Point(current.x + x, current.y + y),
                Point(current.x - y, current.y + x),
                Point(current.x + x - y, current.y + x + y),
            ]

            if all(forest.in_bounds(p) for p in corners) and all(
                forest.get_point(p) == "#" for p in corners
            ):
                squares += 1

    return int(squares / 2)  # squares are counted twice


def main():
    # Solve task one
    with open(input_path, "r") as fin:
        forest = Grid(fin.readlines())

    ans1 = task1(forest)
    print(f"\n{'#' * 20} TASK 1 {'#' * 20}\nThere are {ans1} squares\n{'-' * 20}")

    ans2 = task2(forest)
    print(f"\n{'#' * 20} TASK 2 {'#' * 20}\nThere are {ans2} squares\n{'-' * 20}")


if __name__ == "__main__":
    main()
