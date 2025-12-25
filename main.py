def print_tree(levels: int, base_width: int = 1, trunk_height: int = 2, trunk_width: int = 1):
    if levels < 1:
        return

    widths = [base_width + 2 * i for i in range(levels)]
    max_width = widths[-1]

    tree_lines = []
    for w in widths:
        spaces = (max_width - w) // 2
        tree_lines.append(' ' * spaces + '*' * w + ' ' * spaces)

    for line in tree_lines:
        print(line)

    trunk_spacing = (max_width - trunk_width) // 2
    trunk_line = ' ' * trunk_spacing + '*' * trunk_width + ' ' * trunk_spacing
    for _ in range(trunk_height):
        print(trunk_line)


if __name__ == "__main__":
    n = int(input("Введите количество ярусов елки: ").strip())
    print_tree(n, base_width=1, trunk_height=1, trunk_width=1)