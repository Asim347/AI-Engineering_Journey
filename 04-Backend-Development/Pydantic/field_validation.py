from pydantic import BaseModel, Field


class Job(BaseModel):
    title: str
    company: str
    salary: int = Field(gt=0)


job1 = Job(
    title="Python Developer",
    company="Pakistan Summit US",
    salary=120000
)

print(job1)