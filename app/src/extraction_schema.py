from pydantic import BaseModel, Field, ConfigDict

class ExtractedInformation(BaseModel):

    model_config = ConfigDict(extra="forbid")

    dates: list[str] = Field(
        description="Dates and their associated events"
    )

    times: list[str] = Field(
        description="Times and their associated events"
    )

    organizations: list[str]

    people: list[str]

    deadlines: list[str]

    amounts: list[str]

    important_details: list[str]