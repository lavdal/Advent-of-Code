from collections import Counter
from utils import Grid
from itertools import product

TEST = True
input_path = "./Inputs/2026-03-example.txt" if TEST else "./Inputs/2026-03.txt"


def task1(forest: Grid) -> int:
    forest.print_grid()
    trees = forest.find_all("#")
    squares = 0
    for tree in trees:
        trees_in_column = [other_tree.y for other_tree in trees if other_tree.x == tree.x and other_tree.y > tree.y]
        trees_in_row = [other_tree.x for other_tree in trees if other_tree.y == tree.y and other_tree.x > tree.x]

        for location in product(trees_in_column, trees_in_row):
            if forest.get_point(location) == "#":
                print(f"\n{'*'*10}found square at:\n{tree} - {location}")
                squares+=1
        
    return squares


def task2(forest: Grid) -> int:

    return forest


def main():
    # Solve task one
    with open(input_path, "r") as fin:
        forest = Grid(fin.readlines())

    ans1 = task1(forest)
    print(f"\n{'#'*20} TASK 1 {'#'*20}\nThere are {ans1} squares")



if __name__ == "__main__":
    main()
