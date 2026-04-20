import pandas as pd

course_data = {
    "IT & Software": [
        {
            "id": 101,
            "name": "Python for Beginners",
            "instructor": "John Smith",
            "price": 499,
            "Rating": 4.5,
            "num_subscribers": 120000,
            "skills": ["python", "programming"],
            "image": "https://img-c.udemycdn.com/course/480x270/394676_ce3d_5.jpg"
        },
        {
            "id": 102,
            "name": "Web Development Bootcamp",
            "instructor": "Angela Yu",
            "price": 999,
            "Rating": 4.7,
            "num_subscribers": 250000,
            "skills": ["html", "css", "javascript"],
            "image": "https://img-c.udemycdn.com/course/480x270/1565838_e54e_18.jpg"
        }
    ]
}


def load_courses():
    all_courses = []

    for cat, courses in course_data.items():
        for c in courses:
            c["category"] = cat
            c["features"] = " ".join(c["skills"])
            all_courses.append(c)

    return pd.DataFrame(all_courses)