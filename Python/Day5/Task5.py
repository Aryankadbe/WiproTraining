def find_median_value(d):
    values = list(d.values())
    values.sort()

    n = len(values)
    mid = n // 2

    # If number of values is odd
    if n % 2 != 0:
        return values[mid]
    else:
        # If number of values is even
        return (values[mid - 1] + values[mid]) / 2
data = {"A": 10, "B": 20, "C": 30, "D": 40, "E": 50}
print("Median Value:", find_median_value(data))
