
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal

class TicketInput(BaseModel):
    id: str
    subject: str
    body: str = Field(min_length=1, max_length=2000)

class TicketResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    category: Literal[
        "Billing",
        "Technical",
        "Account",
        "Delivery",
        "Order",
        "Security",
        "General",
        "Other"
    ]

    priority: Literal["P1", "P2", "P3", "P4"]

    sentiment: Literal[
        "Angry",
        "Frustrated",
        "Neutral",
        "Positive"
    ]

    team: Literal[
        "Payments Team",
        "Technical Support",
        "Account Support",
        "Delivery Team",
        "Order Support",
        "Security Team",
        "Customer Support"
    ]

    reply: str = Field(min_length=1)
