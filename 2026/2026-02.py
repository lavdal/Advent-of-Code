from collections import Counter

TEST = False
input_path = "./Inputs/2026-02-example.txt" if TEST else "./Inputs/2026-02.txt"


def task1(program: list) -> int:
    waypoints = list("roygbvroygbv")
    distance = 0

    for destination in program:
        # print(f"looks for {destination}")
        travel = waypoints.index(
            destination, 1
        )  # seeks for destination starting at index 1
        # print(f"travels a distance of {travel}")
        distance += travel

        # update waypoints
        for i in range(travel):
            a = waypoints.pop(0)
            waypoints.append(a)
            # print(waypoints)

    return distance


def task2(program: list) -> int:
    waypoints = list("roygbvroygbv")
    distance = 0
    program = Counter(program)
    while sum(program.values()) > 0:
        for i in range(6, 0, -1):
            step = waypoints[i]
            if program[step] > 0:
                program.subtract(step)
                travel = i
                distance += travel
                for i in range(travel):
                    a = waypoints.pop(0)
                    waypoints.append(a)
                break
    return distance


def main():
    # Solve task one
    with open(input_path, "r") as fin:
        program = list(fin.readlines()[0].strip())

    # test cases
    print(f"test 1: {task1('roygbv') == 11}")  # test 1
    print(f"test 2: {task1('vbgyor') == 30}")  # test 2
    print(f"test 3: {task1('vvvvvv') == 35}")  # test 3

    print(f"Task one:\n travel distance = {task1(program)}")

    print(f"test 0: {task2('rybryb') == 32}")  # test 0
    print(f"test 1: {task2('vrvbvg') == 33}")  # test 1
    print(f"test 2: {task2('groovyyoyo') == 55}")  # test 2
    print(f"test 3: {task2('roygbvroygbvroygbv') == 103}")  # test 3
    print(f"Task two:\n travel distance = {task2(program)}")


if __name__ == "__main__":
    main()
