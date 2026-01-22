"""Pydantic data models for user profiles"""

from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator


class UserProfile(BaseModel):
    """User investment profile with personal and financial information"""

    # Personal Information
    name: str = Field(..., min_length=1, max_length=100)
    date_of_birth: date = Field(...)

    # Income & Growth
    current_salary: float = Field(..., gt=0, description="Annual salary in USD")
    annual_raise_percentage: float = Field(
        default=0.0, ge=0, le=1, description="Annual raise as decimal (0.05 = 5%)"
    )

    # Investment Data - Robinhood
    robinhood_balance: float = Field(
        default=0.0, ge=0, description="Total Robinhood investments (stocks + crypto)"
    )
    contribution_robinhood: float = Field(
        default=0.0, ge=0, description="Annual Robinhood contribution amount"
    )

    # 401k Data
    balance_401k: float = Field(default=0.0, ge=0, description="Current 401k balance")
    contribution_401k: float = Field(
        default=0.0, ge=0, description="Annual 401k contribution amount"
    )
    employer_match_401k: float = Field(
        default=0.0, ge=0, le=1, description="Employer match as decimal (0.05 = 5%)"
    )

    # HSA Data
    balance_hsa: float = Field(default=0.0, ge=0, description="Current HSA balance")
    contribution_hsa: float = Field(
        default=0.0, ge=0, description="Annual HSA contribution amount"
    )

    # Assumptions
    average_return_rate: float = Field(
        default=0.10,
        ge=0,
        le=1,
        description="Average annual return rate as decimal (0.10 = 10%)",
    )

    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    profile_id: Optional[str] = Field(
        default=None, description="Unique profile identifier"
    )

    @field_validator("date_of_birth")
    @classmethod
    def validate_dob(cls, v: date) -> date:
        """Ensure date of birth is in the past"""
        if v >= date.today():
            raise ValueError("Date of birth must be in the past")
        return v

    @field_validator("current_salary")
    @classmethod
    def validate_salary(cls, v: float) -> float:
        """Ensure salary is reasonable (not negative, already checked by gt=0)"""
        if v > 1_000_000:
            raise ValueError("Salary seems unusually high, please verify")
        return v

    def get_current_age(self) -> int:
        """Calculate current age from date of birth"""
        today = date.today()
        age = today.year - self.date_of_birth.year
        if (today.month, today.day) < (
            self.date_of_birth.month,
            self.date_of_birth.day,
        ):
            age -= 1
        return age

    def get_current_net_worth(self) -> float:
        """Calculate current total net worth"""
        return (
            self.current_salary
            + self.balance_401k
            + self.balance_hsa
            + self.robinhood_balance
        )

    class Config:
        """Pydantic config"""

        json_schema_extra = {
            "example": {
                "name": "John Doe",
                "date_of_birth": "1990-05-15",
                "current_salary": 100000,
                "annual_raise_percentage": 0.03,
                "robinhood_balance": 50000,
                "balance_401k": 150000,
                "contribution_401k": 23500,
                "employer_match_401k": 0.05,
                "balance_hsa": 5000,
                "contribution_hsa": 4150,
                "average_return_rate": 0.10,
            }
        }
