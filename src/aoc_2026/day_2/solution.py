from aoc_2026.lib import read_input

sequence = "roygbv"


def find_distance(test_input):
    distance = 0
    current_position = 0
    for char in test_input:
        while True:
            distance += 1
            current_position = (current_position + 1) % len(sequence)
            if sequence[current_position] == char:
                break
    return distance


def calculate_all_repeats(test_input):
    count = {}
    for char in test_input:
        count[char] = count.get(char, 0) + 1
    return count


def rearrange_string(test_input):
    repeats = list(calculate_all_repeats(test_input).items())
    rearranged_string = ""
    current_position = 0
    while repeats:
        current_char = sequence[current_position]
        if current_char not in [char for char, _ in repeats]:
            current_position = (current_position + 5) % len(sequence)
            continue
        for char, count in repeats:
            if char == current_char:
                rearranged_string += char * count
                repeats.remove((char, count))
                break
    return rearranged_string


if __name__ == "__main__":
    data = read_input("src/aoc_2026/day_2/input.txt")

    for test_input in data:
        distance = find_distance(test_input)
        print(f"{test_input}: {distance}")

        rearranged_string = rearrange_string(test_input)
        print(f"{rearranged_string}: {find_distance(rearranged_string)}")
