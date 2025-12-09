def ft_count_harvest_recursive(total=None, day=1):
    if total is None:
        total = int(input("Days until harvest: "))
    print(f"Day {day}")
    if total > day:
        ft_count_harvest_recursive(total, day + 1)
    else:
        print("Harvest time!")
