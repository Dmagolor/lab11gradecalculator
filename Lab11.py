import os
import matplotlib.pyplot as plt


def get_students():
    students = {}
    with open("data/students.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            student_id = line[:3]
            name = line[3:].strip()
            students[name] = student_id
    return students


def get_assignments():
    assignments = {}
    with open("data/assignments.txt", "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    for i in range(0, len(lines), 3):
        name = lines[i]
        assign_id = lines[i + 1]
        points = float(lines[i + 2])
        assignments[name] = {"id": assign_id, "points": points}

    return assignments


def get_submissions():
    by_assign = {}
    by_student_assign = {}

    for filename in sorted(os.listdir("data/submissions")):
        if filename.startswith("._") or not filename.endswith(".txt"):
            continue
        path = os.path.join("data/submissions", filename)
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                student_id = parts[0].strip()
                assign_id = parts[1].strip()
                score = float(parts[2].strip())

                if assign_id not in by_assign:
                    by_assign[assign_id] = []
                by_assign[assign_id].append(score)
                by_student_assign[(student_id, assign_id)] = score

    return by_assign, by_student_assign


def student_grade(students, assignments, by_student_assign):
    name = input("What is the student's name: ").strip()
    if name not in students:
        print("Student not found")
        return

    student_id = students[name]
    earned = 0.0

    for info in assignments.values():
        assign_id = info["id"]
        points = info["points"]
        pct = by_student_assign.get((student_id, assign_id), 0.0)
        earned += (pct / 100.0) * points

    final_pct = round((earned / 1000.0) * 100.0)
    print(f"{final_pct}%")


def assignment_stats(assignments, by_assign):
    name = input("What is the assignment name: ").strip()
    if name not in assignments:
        print("Assignment not found")
        return

    assign_id = assignments[name]["id"]
    scores = by_assign[assign_id]
    avg = sum(scores) / len(scores)

    print(f"Min: {int(min(scores) + 0.5)}%")
    print(f"Avg: {int(avg + 0.5)}%")
    print(f"Max: {int(max(scores) + 0.5)}%")


def assignment_graph(assignments, by_assign):
    name = input("What is the assignment name: ").strip()
    if name not in assignments:
        print("Assignment not found")
        return

    assign_id = assignments[name]["id"]
    scores = by_assign[assign_id]

    plt.hist(scores, bins=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100], edgecolor="black")
    plt.title(name)
    plt.xlabel("Score (%)")
    plt.ylabel("Students")
    plt.show()


def main():
    print("1. Student grade")
    print("2. Assignment statistics")
    print("3. Assignment graph")
    choice = input("Enter your selection: ").strip()

    students = get_students()
    assignments = get_assignments()
    by_assign, by_student_assign = get_submissions()

    if choice == "1":
        student_grade(students, assignments, by_student_assign)
    elif choice == "2":
        assignment_stats(assignments, by_assign)
    elif choice == "3":
        assignment_graph(assignments, by_assign)


if __name__ == "__main__":
    main()