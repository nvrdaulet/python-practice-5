import os
import csv


# =========================
# B1 — Basic Functions
# =========================

def check_files():
    print("Checking file...")

    if not os.path.exists("students.csv"):
        print("Error: students.csv not found. Please download the file from LMS.")
        return False

    print("File found: students.csv")

    print()
    print("Checking output folder...")

    if not os.path.exists("output"):
        os.makedirs("output")
        print("Output folder created: output/")
    else:
        print("Output folder already exists: output/")

    return True


def load_data(filename):
    print()
    print("Loading data...")

    students = []

    try:
        with open(filename, encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                students.append(row)

        print(f"Data loaded successfully: {len(students)} students")
        return students

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found. Please check the filename.")
        return []

    except Exception as e:
        print("Error:", e)
        return []


def preview_data(students, n=5):
    print()
    print(f"First {n} rows:")
    print("-" * 30)

    for i in range(n):
        print(
            f"{students[i]['student_id']} | "
            f"{students[i]['age']} | "
            f"{students[i]['gender']} | "
            f"{students[i]['country']} | "
            f"GPA: {students[i]['GPA']}"
        )

    print("-" * 30)


# =========================
# B2 — Analysis Function
# =========================

def analyse_countries(students):
    country_counts = {}

    for student in students:
        try:
            country = student["country"]

            if country in country_counts:
                country_counts[country] += 1
            else:
                country_counts[country] = 1

        except ValueError:
            print(f"Warning: could not convert value for student {student['student_id']} — skipping row.")
            continue

    top3 = sorted(country_counts.items(), key=lambda x: x[1], reverse=True)[:3]

    result = {
        "total_students": len(students),
        "total_countries": len(country_counts),
        "top_3": top3,
        "all_countries": country_counts
    }

    return result


def print_country_result(result):
    print()
    print("-" * 30)
    print("Country Analysis")
    print("-" * 30)

    print("Total students :", result["total_students"])
    print("Total countries :", result["total_countries"])

    print("-" * 30)
    print("Top 3 Countries:")

    for i in range(len(result["top_3"])):
        print(f"{i+1}. {result['top_3'][i][0]} : {result['top_3'][i][1]}")

    print("-" * 30)


# =========================
# B3 — Lambda / Map / Filter
# =========================

def lambda_map_filter(students):
    print()
    print("-" * 30)
    print("Lambda / Map / Filter")
    print("-" * 30)

    high_gpa = list(filter(lambda s: float(s["GPA"]) > 3.5, students))
    print("Students with GPA > 3.5 :", len(high_gpa))

    gpa_values = list(map(lambda s: float(s["GPA"]), students))
    print("GPA values (first 5) :", gpa_values[:5])

    good_attendance = list(
        filter(lambda s: float(s["class_attendance_percent"]) > 90, students)
    )
    print("Students attendance > 90% :", len(good_attendance))

    print("-" * 30)


# =========================
# B4 — Exception Handling Test
# =========================

def main():
    if check_files():
        students = load_data("students.csv")

        if len(students) > 0:
            preview_data(students)

            result = analyse_countries(students)
            print_country_result(result)

            lambda_map_filter(students)

        load_data("wrong_file.csv")


main()
