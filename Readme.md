Learner Insights – School Performance Analytics Dashboard

1.Project Overview

Learner Insights is a School Performance Analytics Dashboard designed to help teachers understand students' academic performance under few minutes.

The dashboard helps teachers identify:
Overall class performance.
Improvement or decline in class performance.
Weakest subjects and topics.
Students who may need additional attention.

2.Project Objectives

Analyse student assessment scores.

Display class performance through charts and summary cards.

Identify weak topics.

Highlight students who may be at risk.

Present academic information in an easy-to-understand dashboard.

3.Technology Stack

Programming Language: Python
Database: SQLite
Backend Framework: FastAPI
Frontend: HTML, CSS, JavaScript
Charts: Chart.js
Testing: Pytest
Version Control: Git and GitHub

4.Project Status
Database schema and synthetic data seeding implemented.
FastAPI backend endpoints implemented.
Frontend dashboard implemented.
Nine frontend tests completed successfully.
Five API tests currently passing, with additional at-risk testing being added.

5.Features

Dashboard

Class selector to switch between classes.

Four summary cards:

Total students
Class average
Pass rate
Attendance rate

Performance Analysis:
Line chart showing class average over time.
Horizontal bar chart showing topic averages.
Subject filter to view topics by subject.
Score distribution chart with four score bands:

0–39%
40–59%
60–79%
80–100%

At-Risk Students
Displays students who need attention.
Shows roll number, student name, average percentage, and reasons for being flagged.
Allows sorting by average percentage.
User Interface
Loading, empty, and error states for dashboard panels.
Retry buttons when API requests fail.
Responsive layout for desktop and mobile screens.

6.Frontend Testing

The dashboard was checked against the frontend testing requirements.


Normal dashboard loading
Passed

Switching between classes
Passed

Error handling when the API server stops
Passed

Retry buttons after restarting the server
Passed

Class with no assessment data
Passed

Subject filtering
Passed

Sorting at-risk students
Passed

Mobile layout at 375px
Passed

Desktop layout at 1280px
Passed

Dashboard values compared with API responses
Passed

The dashboard was also checked for readability and horizontal overflow on mobile screens.
