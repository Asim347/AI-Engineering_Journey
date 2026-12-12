from pydantic import BaseModel


class Job(BaseModel):
    title: str
    company: str
    salary: int
    description: str | None = None
    job_type: str = "Full-time"


job1 = Job(
    title="Python Developer",
    company="Pakistan Summit US",
    salary=120000
)

print(job1)