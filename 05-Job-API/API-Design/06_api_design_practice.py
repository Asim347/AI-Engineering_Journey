
# API Design Practice
# Project: Job API

# ==================================
# 1. JOBS ENDPOINTS
# ==================================

# GET     /jobs              -> Get all jobs
# GET     /jobs/{job_id}     -> Get one job
# POST    /jobs              -> Create a job
# PUT     /jobs/{job_id}     -> Replace a job
# PATCH   /jobs/{job_id}     -> Partially update a job
# DELETE  /jobs/{job_id}     -> Delete a job


# ==================================
# 2. USERS ENDPOINTS
# ==================================

# GET     /users             -> Get all users
# GET     /users/{user_id}   -> Get one user
# POST    /users             -> Create a user
# DELETE  /users/{user_id}   -> Delete a user


# ==================================
# 3. DOCUMENTS ENDPOINTS
# ==================================

# GET     /documents                 -> Get all documents
# GET     /documents/{document_id}   -> Get one document
# POST    /documents                 -> Upload a document
# DELETE  /documents/{document_id}   -> Delete a document


# ==================================
# 4. EXAMPLE: CREATE A JOB
# ==================================

# Method: POST
# Endpoint: /jobs

# Request Body:
job_request = {
    "title": "Python Developer",
    "company": "ABC Technologies",
    "salary": 120000
}

# Successful Response:
job_response = {
    "message": "Job created successfully",
    "job": {
        "id": 1,
        "title": "Python Developer",
        "company": "ABC Technologies",
        "salary": 120000
    }
}

# Status Code: 201 Created


# ==================================
# 5. API DESIGN RULES
# ==================================

# 1. Use nouns for resource names.
#    Example: /jobs instead of /getJobs

# 2. Use HTTP methods for actions.
#    GET, POST, PUT, PATCH, DELETE

# 3. Use plural resource names.
#    Example: /jobs, /users

# 4. Use IDs for individual resources.
#    Example: /jobs/5

# 5. Return appropriate status codes.

# 6. Use JSON for request and response data.


# ==================================
# 6. PRACTICAL TASKS
# ==================================

# Task 1:
# Update only the salary of job with ID 5.

# Task 2:
# Retrieve user with ID 10.

# Task 3:
# Upload a document for user with ID 10.
