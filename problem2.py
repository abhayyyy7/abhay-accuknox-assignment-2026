import requests
import matplotlib.pyplot as plt

API_URL = "http://localhost:8000/api/students"

try:
    # Fetch student data
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()

    students = response.json()

    if not students:
        print("No student data available.")
    else:
        # Validate student data
        for student in students:
            if "name" not in student or "score" not in student:
                raise ValueError("Invalid student data.")

            if not isinstance(student["score"], (int, float)):
                raise ValueError("Student score must be numeric.")

        names = [student["name"] for student in students]
        scores = [student["score"] for student in students]

        # Calculate average
        average_score = sum(scores) / len(scores)

        print("Student Scores:")

        for student in students:
            print(student["name"], ":", student["score"])

        print("\nAverage Score:", round(average_score, 2))

        # Generate bar chart
        plt.bar(names, scores)
        plt.xlabel("Students")
        plt.ylabel("Test Scores")
        plt.title("Student Test Score Analysis")

        plt.axhline(
            y=average_score,
            linestyle="--",
            label=f"Average: {average_score:.2f}"
        )

        plt.legend()
        plt.tight_layout()
        plt.show()

except requests.exceptions.RequestException as error:
    print("API error:", error)

except (ValueError, KeyError) as error:
    print("Data validation error:", error)
