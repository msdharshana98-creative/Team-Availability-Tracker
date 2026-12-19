# Team-Availability-Tracker
A responsive Team Availability Tracker built with Python Flask and SQLite to manage team members' availability status with real-time toggle updates.
Team Availability Tracker

Project Description

Team Availability Tracker is a responsive web application developed using Python Flask and SQLite. It helps manage team members' availability by allowing users to change their status using toggles.

Features

- Display 8 sample team members
- Show member name and role
- Green card for available members
- Grey card for unavailable members
- Toggle availability status
- Save availability changes in SQLite database
- Display total available members
- Responsive mobile-friendly layout
- GET and PATCH API endpoints

Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

Installation and Setup

1. Install Python.

2. Install the required package:
   
   "pip install -r requirements.txt"

3. Run the application:
   
   "python app.py"

4. Open the browser:
   
   "http://127.0.0.1:5000"

Database

SQLite is used to store team member information and availability status.

API Endpoints

- GET "/members" - Retrieve all team members.
- PATCH "/members/<id>" - Update availability.

Conclusion

This project demonstrates backend API development, database integration, interactive web design, and responsive layout using Flask.
