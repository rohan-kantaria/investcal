"""Net worth calculation engine"""

from dataclasses import dataclass
from datetime import date
from src.models.profile import UserProfile


@dataclass
class YearlyProjection:
    """Yearly net worth projection data"""

    age: int
    year: int
    salary: float
    salary_balance: float
    robinhood_balance: float
    balance_401k: float
    balance_hsa: float
    total_net_worth: float

    def __repr__(self) -> str:
        return (
            f"Age {self.age}: "
            f"Net Worth: ${self.total_net_worth:,.2f} | "
            f"Salary: ${self.salary:,.2f} | "
            f"401k: ${self.balance_401k:,.2f}"
        )


class NetWorthCalculator:
    """Calculator for investment projections and net worth growth

    Formula per year:
    - Salary increases by annual_raise_percentage
    - 401k = (previous_balance + contribution + employer_match) * (1 + return_rate)
    - HSA = (previous_balance + contribution) * (1 + return_rate)
    - Robinhood = (previous_balance + contribution) * (1 + return_rate)
    - Total Net Worth = 401k + HSA + Robinhood
    """

    def __init__(self, profile: UserProfile):
        """Initialize calculator with a user profile

        Args:
            profile: UserProfile containing all financial data and assumptions
        """
        self.profile = profile

    def _calculate_employer_match(self, salary: float) -> float:
        """Calculate employer 401k match

        Args:
            salary: Current year salary

        Returns:
            float: Employer match amount
        """
        return salary * self.profile.employer_match_401k

    def _get_next_birthday(self) -> date:
        """Get the next birthday date

        Returns:
            date: Next occurrence of birthday
        """
        today = date.today()
        dob = self.profile.date_of_birth

        # Try this year first
        next_bd = date(today.year, dob.month, dob.day)

        # If birthday already passed this year, get next year's
        if next_bd <= today:
            next_bd = date(today.year + 1, dob.month, dob.day)

        return next_bd

    def _get_year_fraction_to_next_birthday(self) -> float:
        """Calculate fraction of year remaining until next birthday

        Returns:
            float: Fraction of year (0.0 to 1.0)
        """
        today = date.today()
        next_bd = self._get_next_birthday()
        days_remaining = (next_bd - today).days

        # Use 365 days per year for consistency
        year_fraction = days_remaining / 365.0

        return year_fraction

    def calculate_yearly_projection(self) -> list[YearlyProjection]:
        """Calculate net worth projection starting from next birthday

        Projections begin on the next birthday to provide accurate age-based calculations.
        Year 0 includes partial year growth for remaining days until next birthday.
        This ensures that someone turning 29 next month gets proportional growth until then,
        plus full years of age 29 projections thereafter.

        Returns:
            List of YearlyProjection objects for each year

        Raises:
            ValueError: If profile data is invalid
        """
        projections = []

        # Get current age, next birthday, and year fraction
        current_age = self.profile.get_current_age()
        next_birthday_age = current_age + 1
        year_fraction = self._get_year_fraction_to_next_birthday()

        # Starting values
        salary = self.profile.current_salary
        salary_balance = salary  # For first year
        robinhood_balance = self.profile.robinhood_balance
        balance_401k = self.profile.balance_401k
        balance_hsa = self.profile.balance_hsa

        return_rate = self.profile.average_return_rate
        annual_raise = self.profile.annual_raise_percentage

        # Project until age 70 (cap at exactly 70)
        projection_age = 70

        for year_offset in range(
            projection_age - next_birthday_age + 2
        ):  # +2 to include partial year 0
            age = next_birthday_age + year_offset

            if year_offset == 0:
                # Year 0: Partial year until next birthday (pro-rata growth)
                # Apply fractional growth based on days remaining
                fractional_return = year_fraction * return_rate

                # Apply pro-rata growth to investments
                balance_401k = (
                    balance_401k
                    + (self.profile.contribution_401k * year_fraction)
                    + (self._calculate_employer_match(salary) * year_fraction)
                ) * (1 + fractional_return)

                balance_hsa = (
                    balance_hsa + (self.profile.contribution_hsa * year_fraction)
                ) * (1 + fractional_return)

                robinhood_balance = (
                    robinhood_balance
                    + (self.profile.contribution_robinhood * year_fraction)
                ) * (1 + fractional_return)

                current_net_worth = balance_401k + balance_hsa + robinhood_balance

            elif year_offset == 1:
                # Year 1: First full year at next birthday age
                # Apply full year growth
                salary = salary * (1 + annual_raise)
                salary_balance = salary

                balance_401k = (
                    balance_401k
                    + self.profile.contribution_401k
                    + self._calculate_employer_match(salary)
                ) * (1 + return_rate)

                balance_hsa = (balance_hsa + self.profile.contribution_hsa) * (
                    1 + return_rate
                )

                robinhood_balance = (
                    robinhood_balance + self.profile.contribution_robinhood
                ) * (1 + return_rate)

                current_net_worth = balance_401k + balance_hsa + robinhood_balance

            else:
                # Year 2+: Regular full years
                salary = salary * (1 + annual_raise)
                salary_balance = salary

                balance_401k = (
                    balance_401k
                    + self.profile.contribution_401k
                    + self._calculate_employer_match(salary)
                ) * (1 + return_rate)

                balance_hsa = (balance_hsa + self.profile.contribution_hsa) * (
                    1 + return_rate
                )

                robinhood_balance = (
                    robinhood_balance + self.profile.contribution_robinhood
                ) * (1 + return_rate)

                current_net_worth = balance_401k + balance_hsa + robinhood_balance

            projection = YearlyProjection(
                age=age,
                year=year_offset,
                salary=salary,
                salary_balance=salary_balance,
                robinhood_balance=robinhood_balance,
                balance_401k=balance_401k,
                balance_hsa=balance_hsa,
                total_net_worth=current_net_worth,
            )

            projections.append(projection)

        return projections

    def get_projection_at_age(self, target_age: int) -> YearlyProjection:
        """Get net worth projection at a specific age

        Args:
            target_age: Target age to get projection for

        Returns:
            YearlyProjection at that age

        Raises:
            ValueError: If target age is before next birthday age or beyond projection range
        """
        current_age = self.profile.get_current_age()
        next_birthday_age = current_age + 1

        if target_age < next_birthday_age:
            raise ValueError(
                f"Target age {target_age} is before next birthday age {next_birthday_age}"
            )

        projections = self.calculate_yearly_projection()

        # Find projection at target age
        for projection in projections:
            if projection.age == target_age:
                return projection

        raise ValueError(f"Target age {target_age} is beyond projection range")

    def get_milestone_projections(self) -> dict[int, YearlyProjection]:
        """Get projections at milestone ages (40, 50, 60, 65)

        Returns:
            Dictionary mapping age to YearlyProjection
        """
        current_age = self.profile.get_current_age()
        next_birthday_age = current_age + 1
        milestone_ages = [40, 50, 60, 65]

        # Only include milestones at or after next birthday age
        milestone_ages = [age for age in milestone_ages if age >= next_birthday_age]

        projections = self.calculate_yearly_projection()
        milestones = {}

        for milestone_age in milestone_ages:
            for projection in projections:
                if projection.age == milestone_age:
                    milestones[milestone_age] = projection
                    break

        return milestones
