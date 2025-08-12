A Django-based backend module for managing student marks by teachers, with authentication and validation rules to ensure secure and consistent data handling.

# 1. Create a virtual environment

python3 -m venv .venv
source .venv/bin/activate

# 2. Database used 
 Django built in db.sqlite3

# 3. Run migrations

python3 manage.py makemigrations
python3 manage.py migrate

# 4. Run the developement server

python3 manage.py runserver

# 5. Logon as teacher

teacher must login before updating the marks
teacher_id will be stored in the session after login

# 6. Features

1. Add student marks by login user.
2. login teacher is allowed to update and delete the recoed of the student also update the marks by using helper function calculate_new_marks.
3. Validation - 
marks can not exceed above 100.
marks can not be neagative and above 100.
4. Teachers can only update, delete and the marks for the student.

# 7. Security Considerations
1. Ensures only logged-in teachers can modify marks.
2. A teacher can only modify marks for students they originally added.
3. Prevents entry or update of marks that would exceed 100.
4. Graceful handling of invalid or missing data.
5. Unauthorized access is redirected to the teacher login page.

# 8. Challanges Faced 
1. Implementing update logic that correctly increments marks without exceeding 100.
2. Managing session-based authentication without accidentally overwriting session data.
3. Preventing unauthorized updates by verifying ownership of student records.

# 9. Approximate time taken

5 hrs

