# Workout & Protein Tracker API 🏋️‍♂️🍳

A robust, RESTful API built with Django and Django REST Framework (DRF) designed to help users track their daily fitness routines and nutritional intake. 

This backend service allows users to log daily workout sessions, track specific exercises and sets, manage their body metrics, and automatically aggregate their daily calorie and protein consumption.

## 🚀 Tech Stack
* **Framework:** Django & Django REST Framework (DRF)
* **Database:** PostgreSQL (with `psycopg2`)
* **Authentication:** DRF Token Authentication (Customized)
* **Environment Management:** `python-dotenv`
* **API Testing:** Thunder Client

## ✨ Key Features
* **Secure User Authentication:** Custom token-based login and registration system.
* **Profile Management:** Users can track and update personal physical metrics (Weight and Height).
* **Daily Workout Sessions:** Users can log a daily session including the focus area (e.g., "Chest and Triceps") and total duration. The API enforces a strict "one session per day, per user" rule to keep data clean.
* **Granular Exercise Logging:** Users can attach multiple specific exercises (with sets and reps) to a single daily workout session.
* **Smart Nutrition Aggregation:** Automatically calculates and aggregates a user's total daily calorie and protein intake using PostgreSQL-level math operations for lightning-fast responses.

## 🗄️ Database Schema (Models)
* **`Profile`**: Extends the default Django User. Tracks `Weight` and `Heigh` (Height).
* **`WorkoutSession`**: Tracks `date`, `focus_area`, and `duration`. Linked to the User via ForeignKey.
* **`ExerciseLog`**: Tracks specific movements (e.g., `excersies_name`, `sets`). Linked to a specific `WorkoutSession` via ForeignKey.
* **`NutritionDaily`**: Tracks individual food entries (`Calories`, `Proteins`, `Date`).

## 📡 API Endpoints Overview

### Authentication & Profile
* `POST /login/` - Authenticate and receive an access token.
* `POST /` - Register a new user account.
* `GET /getprofile/` - Retrieve the logged-in user's profile metrics.
* `PUT /editprofile/` - Update user weight and height.

### Workouts & Exercises
* `POST /workout/addworkout/` - Create a new daily workout session.
* `PUT /workout/editworkout/<str:date>/` - Modify an existing workout's focus area or duration.
* `GET /workout/getexerciselog/<str:date>/` - Fetch all specific exercises linked to a given date's workout session.

### Nutrition
* `GET /nutrition/totalnutrition/<str:date>/` - Returns the mathematically aggregated total calories and proteins for a specific date.

## 🛠️ Local Setup & Installation

**1. Clone the repository**
```bash
git clone <your-repo-url>
cd Workout_tracker
```

**2. Create and activate a virtual environment**
```bash
python -m venv tracker-env
# On Windows:
tracker-env\Scripts\activate
# On Mac/Linux:
source tracker-env/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set up your Environment Variables**
Create a `.env` file in the root directory and add your secure database credentials:
```env
SECRETKEY='your-secure-django-secret-key'
NAME=Workout_tracker
USER=postgres
PASSWORD=your_database_password
HOST=localhost
PORT=5432
```

**5. Apply Database Migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

**6. Run the Development Server**
```bash
python manage.py runserver
```