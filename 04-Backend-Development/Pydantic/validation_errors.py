from pydantic import BaseModel,ValidationError

class job(BaseModel):
    title: str
    company: str
    salary: int

try:
    job1 = job(
        title="Backend Developer",
        company="Pakistan Summit US",
        salary="high"
    )
    print(job1)

except ValidationError as error:
    print("Invalid job data")
    print(error)