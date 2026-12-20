import requests
import matplotlib.pyplot as plt

# API URL
API_URL = "http://localhost:8000/api/students"

# Fetch student data from API
response = requests.get(API_URL)

if response.status_code == 200:

    students = response.json()

    names = [student["name"] for student in students]
    scores = [student["score"] for student in students]

    # Calculate average
    average_score = sum(scores) / len(scores)

    print("Student Scores:")

    for student in students:
        print(student["name"], ":", student["score"])

    print("\nAverage Score:", average_score)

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
    plt.show()

else:
    print("API request failed:", response.status_code)