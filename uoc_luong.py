SUPPORTED = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)"]


def halvings(n):
    count = 0

    while n > 1:
        n //= 2
        count += 1

    return count


def normalize(complexity):
    text = complexity.strip()
    text = text.replace("²", "^2")
    text = "".join(text.split()).lower()

    if text.startswith("o("):
        text = "O" + text[1:]

    mapping = {
        "O(1)": "O(1)",
        "O(logn)": "O(log n)",
        "O(n)": "O(n)",
        "O(nlogn)": "O(n log n)",
        "O(n^2)": "O(n^2)"
    }

    return mapping.get(text)


def estimate_steps(complexity, n):
    complexity = normalize(complexity)

    if complexity is None or n <= 0:
        return None

    if complexity == "O(1)":
        steps = 1

    elif complexity == "O(log n)":
        steps = halvings(n)

    elif complexity == "O(n)":
        steps = n

    elif complexity == "O(n log n)":
        steps = n * halvings(n)

    elif complexity == "O(n^2)":
        steps = n * n

    return max(1, steps)


def growth_ratio(complexity, n1, n2):
    steps1 = estimate_steps(complexity, n1)
    steps2 = estimate_steps(complexity, n2)

    if steps1 is None or steps2 is None:
        return None

    return round(steps2 / steps1, 1)


def fits_window(complexity, n, steps_per_second, seconds):
    if n <= 0:
        return "Số lượng dữ liệu phải lớn hơn 0."

    steps = estimate_steps(complexity, n)

    if steps is None:
        return f"Không hỗ trợ độ phức tạp {complexity.strip()}."

    allowed_steps = steps_per_second * seconds

    if steps <= allowed_steps:
        return (
            f"Kịp: cần khoảng {steps} bước, "
            f"khung giờ cho phép {allowed_steps} bước."
        )

    return (
        f"Không kịp: cần khoảng {steps} bước, "
        f"vượt {steps - allowed_steps} bước."
    )


if __name__ == "__main__":
    n = 1000000

    print(f"O(1)       n = 1.000.000: {estimate_steps('O(1)', n)}")
    print(f"O(log n)   n = 1.000.000: {estimate_steps('O(log n)', n)}")
    print(f"O(n)       n = 1.000.000: {estimate_steps('O(n)', n)}")
    print(f"O(n log n) n = 1.000.000: {estimate_steps('O(n log n)', n)}")
    print(f"O(n^2)     n = 1.000.000: {estimate_steps('O(n^2)', n)}")

    print(
        "Tăng khi n từ 1.000 lên 10.000, O(n^2):",
        growth_ratio("O(n^2)", 1000, 10000)
    )

    print(
        "Tăng khi n từ 1.000 lên 10.000, O(log n):",
        growth_ratio("O(log n)", 1000, 10000)
    )

    print(
        "O(n log n) với n = 1:",
        estimate_steps("O(n log n)", 1)
    )

    print(
        fits_window("O(n log n)", 2000000, 1000000, 72000)
    )

    print(
        fits_window("O(n^2)", 2000000, 1000000, 72000)
    )

    print(fits_window("O(2^n)", 1000, 1000000, 72000))
    print(fits_window("O(n)", 0, 1000000, 72000))