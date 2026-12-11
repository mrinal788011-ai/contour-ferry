"""Find the cheapest crossing of a procedurally generated shoal chart."""
import argparse
import random


def play(seed):
    rng = random.Random(seed)
    chart = [[rng.randint(1, 6) for _ in range(7)] for _ in range(3)]
    lane = 1
    spent = 0
    costs = [float("inf"), 0, float("inf")]
    for column in range(7):
        costs = [chart[row][column] + min(costs[max(0, row-1):row+2])
                 for row in range(3)]
    budget = min(costs) + 2
    print("CONTOUR FERRY | Numbers show fuel cost. Start in the middle lane.")
    for column in range(7):
        print(f"Leg {column+1}/7 | Fuel {budget-spent} | Choose a lane within one of {lane+1}.")
        for row in range(3):
            print(f"Lane {row+1} |", *chart[row][column:])
        while True:
            key = input("Next lane (1-3 or q)> ").strip()
            if key == "q":
                return
            if key in ("1", "2", "3") and abs(int(key)-1-lane) <= 1:
                break
            print("Choose a reachable lane.")
        lane = int(key)-1
        spent += chart[lane][column]
        if spent > budget:
            print("Grounded on the shoals.")
            return
    print(f"Harbour reached. Fuel spent {spent}. Best possible {min(costs)}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int)
    try:
        play(parser.parse_args().seed)
    except (EOFError, KeyboardInterrupt):
        print("Ferry moored.")
