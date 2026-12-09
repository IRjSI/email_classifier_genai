from pydantic import BaseModel, Field

class ExtractedInformation(BaseModel):

    dates: list[str] = Field(description="Dates and their associated events")

    times: list[str] = Field(description="Times and their associated events")

    organizations: list[str]

    people: list[str]

    deadlines: list[str] = Field(description="Deadlines and what they apply to")

    amounts: list[str]

    important_details: list[str]