"""Student Grade Analyzer
Covers: variables, data types, conditionals, loops, functions, lists, dictionaries.
Extras: ranking, CSV export, and charts (matplotlib).
"""

import csv

try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False

PASS_MARK = 40  # minimum marks required in every subject
GRADE_ORDER = ["A+", "A", "B", "C", "D", "E", "F"]


def get_grade(average):
    """Return a letter grade for an average mark."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= 40:
        return "E"
    return "F"


def read_mark(subject):
    """Keep asking until a valid mark (0-100) is entered."""
    while True:
        try:
            mark = float(input(f"  Marks in {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("  Please enter a value between 0 and 100.")
        except ValueError:
            print("  Invalid input. Enter a number.")


def read_students():
    """Collect student names and marks. Returns a list of dictionaries."""
    subjects = input("Enter subjects separated by commas: ").split(",")
    subjects = [s.strip().title() for s in subjects if s.strip()]

    while True:
        try:
            count = int(input("How many students? "))
            if count > 0:
                break
            print("Enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Enter a whole number.")

    students = []
    for i in range(1, count + 1):
        name = input(f"\nStudent {i} name: ").strip().title()
        marks = {subject: read_mark(subject) for subject in subjects}
        students.append({"name": name, "marks": marks})
    return students


def analyze(student):
    """Add total, average, grade and status to a student record."""
    marks = student["marks"]
    total = sum(marks.values())
    average = total / len(marks)
    failed_any = any(m < PASS_MARK for m in marks.values())

    student["total"] = total
    student["average"] = round(average, 2)
    student["grade"] = get_grade(average)
    student["status"] = "FAIL" if failed_any else "PASS"
    return student


def add_ranks(students):
    """Rank students by average (1 = highest)."""
    ordered = sorted(students, key=lambda s: s["average"], reverse=True)
    for rank, s in enumerate(ordered, start=1):
        s["rank"] = rank
    return students


def print_report(students):
    """Display a formatted performance report."""
    print("\n" + "=" * 70)
    print(f"{'STUDENT PERFORMANCE REPORT':^70}")
    print("=" * 70)
    print(f"{'Rank':<6}{'Name':<15}{'Total':>8}{'Average':>10}{'Grade':>8}{'Status':>10}")
    print("-" * 70)
    for s in sorted(students, key=lambda s: s["rank"]):
        print(f"{s['rank']:<6}{s['name']:<15}{s['total']:>8.1f}{s['average']:>10.2f}"
              f"{s['grade']:>8}{s['status']:>10}")
    print("-" * 70)

    averages = [s["average"] for s in students]
    topper = max(students, key=lambda s: s["average"])
    lowest = min(students, key=lambda s: s["average"])
    passed = sum(1 for s in students if s["status"] == "PASS")

    print(f"Class average : {sum(averages) / len(averages):.2f}")
    print(f"Topper        : {topper['name']} ({topper['average']})")
    print(f"Lowest        : {lowest['name']} ({lowest['average']})")
    print(f"Pass / Fail   : {passed} / {len(students) - passed}")

    print("\nSubject-wise class average:")
    for subject, avg in subject_averages(students).items():
        print(f"  {subject:<15}{avg:.2f}")


def subject_averages(students):
    """Return {subject: class average} as a dictionary."""
    return {
        subject: sum(s["marks"][subject] for s in students) / len(students)
        for subject in students[0]["marks"]
    }


def save_csv(students, filename="grade_report.csv"):
    """Save the report to a CSV file."""
    subjects = list(students[0]["marks"].keys())
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Rank", "Name"] + subjects + ["Total", "Average", "Grade", "Status"])
        for s in sorted(students, key=lambda s: s["rank"]):
            writer.writerow([s["rank"], s["name"]] + [s["marks"][sub] for sub in subjects]
                            + [s["total"], s["average"], s["grade"], s["status"]])
    print(f"\nReport saved to {filename}")


def plot_charts(students, filename="grade_charts.png"):
    """Show three charts: student averages, subject averages, grade distribution."""
    if not HAS_MATPLOTLIB:
        print("\nmatplotlib not installed. Run: pip install matplotlib")
        return

    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    fig.suptitle("Student Grade Analyzer Dashboard", fontsize=16, fontweight="bold")

    # 1. Average marks per student (green = pass, red = fail)
    names = [s["name"] for s in students]
    avgs = [s["average"] for s in students]
    colors = ["#2e9e5b" if s["status"] == "PASS" else "#d64545" for s in students]
    bars = axes[0].bar(names, avgs, color=colors)
    axes[0].bar_label(bars, fmt="%.1f")
    axes[0].set_title("Average Marks per Student")
    axes[0].set_ylabel("Average")
    axes[0].set_ylim(0, 105)
    axes[0].axhline(PASS_MARK, color="gray", linestyle="--", linewidth=1)
    axes[0].tick_params(axis="x", rotation=30)

    # 2. Subject-wise class average
    sub_avg = subject_averages(students)
    bars = axes[1].bar(sub_avg.keys(), sub_avg.values(), color="#4c78c9")
    axes[1].bar_label(bars, fmt="%.1f")
    axes[1].set_title("Subject-wise Class Average")
    axes[1].set_ylim(0, 105)
    axes[1].tick_params(axis="x", rotation=30)

    # 3. Grade distribution
    counts = {g: sum(1 for s in students if s["grade"] == g) for g in GRADE_ORDER}
    counts = {g: c for g, c in counts.items() if c > 0}
    axes[2].pie(counts.values(), labels=counts.keys(), autopct="%1.0f%%", startangle=90)
    axes[2].set_title("Grade Distribution")

    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    print(f"Charts saved to {filename}")
    plt.show()


def main():
    print("--- Student Grade Analyzer ---")
    students = read_students()
    students = [analyze(s) for s in students]
    students = add_ranks(students)
    print_report(students)
    save_csv(students)
    plot_charts(students)


if __name__ == "__main__":
    main()
