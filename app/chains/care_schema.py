from pydantic import BaseModel

class CareResponse(BaseModel):
    validation: str
    grounding: str
    next_steps: str
    resources_hint: str
