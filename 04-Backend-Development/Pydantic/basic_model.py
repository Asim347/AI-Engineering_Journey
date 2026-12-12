from pydantic import BaseModel

class job(BaseModel):
    title : str
    company : str
    salary : int


job1 = job(
    title = "Python developer",
    company = "Khpal Solutionz",
    salary = 1000000
)

# error
job2 = job(
    title = "Backend Developer",
    company = "Pakistan Summit US",
    salary = "high"
)
print(job1)
print(job1.title)

print(job2)