from pydantic import BaseModel, Field


class Job(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    company: str


job1 = Job(
    title="Python Developer",
    company="Pakistan Summit US"
)

print(job1)