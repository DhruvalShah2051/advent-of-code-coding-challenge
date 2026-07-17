def is_safe(levels):
    if len(levels) < 2:
        return True

    diffs = [levels[i + 1] - levels[i] for i in range(len(levels) - 1)]

    # All increasing or all decreasing
    if not (all(d > 0 for d in diffs) or all(d < 0 for d in diffs)):
        return False

    # Adjacent levels differ by at least 1 and at most 3
    if not all(1 <= abs(d) <= 3 for d in diffs):
        return False

    return True


def is_safe_with_dampener(levels):
    if is_safe(levels):
        return True

    # Try removing each single level and see if the result is safe
    for i in range(len(levels)):
        reduced = levels[:i] + levels[i + 1:]
        if is_safe(reduced):
            return True

    return False


def count_safe_reports(filepath, use_dampener=False):
    safe_count = 0
    with open(filepath, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            levels = [int(x) for x in line.split()]
            check = is_safe_with_dampener if use_dampener else is_safe
            if check(levels):
                safe_count += 1
    return safe_count


if __name__ == "__main__":
    import sys

    filepath = "input.txt"

    part1 = count_safe_reports(filepath, use_dampener=False)
    part2 = count_safe_reports(filepath, use_dampener=True)

    print(f"Part 1 - Number of safe reports: {part1}")
    print(f"Part 2 - Number of safe reports (with Problem Dampener): {part2}")