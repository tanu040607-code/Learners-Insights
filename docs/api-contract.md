# Learner Insights – API Contract

# API Endpoints

# FR-API-01: Get All Classes

Endpoint: GET /classes

Purpose:Retrieve all available classes from the database.

Example Response (200 OK):

json
{
  "classes": [
    {
      "id": 1,
      "name": "Grade 8-A",
      "teacher_name": "Mr. Kumar"
    },
    {
      "id": 2,
      "name": "Grade 8-B",
      "teacher_name": "Ms. Priya"
    }
  ]
}


Error Cases:

500 – Internal server error while retrieving classes.

An empty database returns '200 OK' with an empty classes array.

# FR-API-02: Get Class Summary

Endpoint: 'GET /classes/{id}/summary'

Purpose: Retrieve the overall performance summary of a particular class.

Example Response (200 OK):

json
{
  "class_id": 1,
  "class_name": "Grade 8-A",
  "student_count": 40,
  "assessment_count": 8,
  "class_average": 68.5,
  "pass_rate": 82.5,
  "attendance_rate": 94.0
}




Error Cases:
404 – Class with the given ID does not exist.
500 – Internal server error while calculating the summary.


# FR-API-03: Get Class Performance Trend

Endpoint: 'GET /classes/{id}/trend'

Purpose: Retrieve the class average percentage for each assessment in chronological order.

Example Response (200 OK):

json
{
  "class_id": 1,
  "trend": [
    {
      "assessment_id": 1,
      "assessment_title": "Unit Test 1",
      "date": "2026-10-10",
      "average_percentage": 65.5
    },
    {
      "assessment_id": 2,
      "assessment_title": "Unit Test 2",
      "date": "2026-11-10",
      "average_percentage": 72.5
    }
  ]
}


Error Cases:
404 – Class with the given ID does not exist.
500 – Internal server error while retrieving performance trends.

# FR-API-04: Get Topic Performance

Endpoint:'GET /classes/{id}/topics'

Purpose: Retrieve the average performance percentage for each topic, ordered from weakest to strongest.

Example Request:

'GET /classes/1/topics?subject_id=2'

Example Response (200 OK):

json
{
  "class_id": 1,
  "subject_id": 2,
  "topics": [
    {
      "topic_id": 3,
      "topic_name": "Fractions",
      "subject_name": "Mathematics",
      "average_percentage": 48.5
    },
    {
      "topic_id": 4,
      "topic_name": "Algebra",
      "subject_name": "Mathematics",
      "average_percentage": 72.0
    }
  ]
}


Error Cases:
404 – Class with the given ID does not exist.
404 – Subject with the given ID does not exist.
422 – Invalid subject ID.
500 – Internal server error while retrieving topic performance.


# FR-API-05: Get Score Distribution

Endpoint: 'GET /classes/{id}/distribution'

Purpose: Retrieve the number of students in each overall performance percentage band.

Example Response (200 OK):

json
{
  "class_id": 1,
  "distribution": [
    {
      "range": "0-39",
      "student_count": 3
    },
    {
      "range": "40-59",
      "student_count": 7
    },
    {
      "range": "60-79",
      "student_count": 25
    },
    {
      "range": "80-100",
      "student_count": 5
    }
  ]
}


Error Cases:
404 – Class with the given ID does not exist.
500 – Internal server error while calculating score distribution.


# FR-API-06: Get At-Risk Students

Endpoint: 'GET /classes/{id}/at-risk'

Purpose: Retrieve students who need attention, including their roll number, name, average percentage and reasons for being flagged.

Example Response (200 OK):

json
{
  "class_id": 1,
  "students": [
    {
      "student_id":12,
      "roll_no": "ID112",
      "full_name":"Arun Kumar",
      "average_percentage":35.5,
      "reasons": [
        "Overall average is below 40%",
        "Missed 2 assessments"
      ]
    }
  ]
}

json
{
  "class_id": 2,
  "students": [
    {
      "student_id":32,
      "roll_no": "ID032",
      "full_name":"Ashiq",
      "average_percentage":39,
      "reasons": [
        "Overall average is below 40%",
        "Missed 1 assessments"
      ]
    }
  ]
}

Error Cases:
404 – Class with the given ID does not exist.
500 – Internal server error while retrieving at-risk students.