from aoc_2026.lib import read_input


def find_common_ids(ids, reverse=False):
    id_map = {}
    for id in ids:
        if id in id_map:
            id_map[id] += 1
        else:
            id_map[id] = 1
    return sorted(id_map.items(), key=lambda x: x[1], reverse=reverse)


def multiply_common_ids(ids, reverse=False):
    common_ids = find_common_ids(ids, reverse=reverse)
    if len(common_ids) < 3:
        raise ValueError("Not enough common IDs to multiply.")
    product = 1
    for id, _ in common_ids[:3]:
        product *= id
    return product


if __name__ == "__main__":
    input_data = [int(i) for i in read_input("src/aoc_2026/day_1/input.txt")]
    most_common_product = multiply_common_ids(input_data, True)
    print(most_common_product)

    least_common_product = multiply_common_ids(input_data, False)
    print(least_common_product)
