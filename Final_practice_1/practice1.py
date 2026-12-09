def analyze_number(number):
    digit_sum = number // 100 + (number // 10) % 10 + number % 10
    is_valid = digit_sum % 2 == 0 and digit_sum > 10
    return digit_sum, is_valid


def count_passed(scores):
    passed_count = 0

    for score in scores:
        if score < 0 or score > 100:
            continue
        if score >= 60:
            passed_count += 1

    return passed_count


def is_student_passed(score):
    return score >= 60


def format_student(name, score):
    return f"{name}: {score}"


def main():
    number = 479
    digit_sum, is_valid = analyze_number(number)
    print(f"Завдання 1: n = {number}, сума цифр = {digit_sum}, is_valid = {is_valid}")

    assert count_passed([60, 75, 100, -1, 101]) == 3
    assert count_passed([]) == 0

    scores = [95, 55, 105, 74, -5, 60]
    print(f"Завдання 2: count_passed({scores}) => {count_passed(scores)}")

    student_name = "Олена"
    student_score = 85
    student_description = format_student(student_name, student_score)
    student_passed = is_student_passed(student_score)
    print(f"Завдання 3: {student_description} | {student_passed}")


if __name__ == "__main__":
    main()
