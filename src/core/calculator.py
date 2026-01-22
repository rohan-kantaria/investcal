"""Net worth calculation engine"""

from dataclasses import dataclass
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

    def calculate_yearly_projection(self) -> list[YearlyProjection]:
        """Calculate net worth projection from current age to age 65+

        Returns:
            List of YearlyProjection objects for each year

        Raises:
            ValueError: If profile data is invalid
        """
        projections = []

        # Starting values
        current_age = self.profile.get_current_age()
        salary = self.profile.current_salary
        salary_balance = salary  # For first year
        robinhood_balance = self.profile.robinhood_balance
        balance_401k = self.profile.balance_401k
        balance_hsa = self.profile.balance_hsa

        return_rate = self.profile.average_return_rate
        annual_raise = self.profile.annual_raise_percentage

        # Project until age 70 (cap at exactly 70)
        projection_age = 70

        for year_offset in range(projection_age - current_age + 1):
            age = current_age + year_offset

            # Year 0 is current state, Year 1+ apply growth
            if year_offset == 0:
                # Current year - no growth applied yet
                current_net_worth = balance_401k + balance_hsa + robinhood_balance
            else:
                # Apply salary growth
                salary = salary * (1 + annual_raise)
                salary_balance = salary

                # Apply investment growth
                # 401k: contributions + employer match + investment growth
                balance_401k = (
                    balance_401k
                    + self.profile.contribution_401k
                    + self._calculate_employer_match(salary)
                ) * (1 + return_rate)

                # HSA: contributions + investment growth
                balance_hsa = (balance_hsa + self.profile.contribution_hsa) * (
                    1 + return_rate
                )

                # Robinhood: contributions + investment growth
                robinhood_balance = (
                    robinhood_balance + self.profile.contribution_robinhood
                ) * (1 + return_rate)

                # Calculate total net worth (excludes salary)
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
            ValueError: If target age is before current age or beyond projection range
        """
        current_age = self.profile.get_current_age()

        if target_age < current_age:
            raise ValueError(
                f"Target age {target_age} is before current age {current_age}"
            )

        projections = self.calculate_yearly_projection()

        # Find projection at target age
        for projection in projections:
            if projection.age == target_age:
                return projection

        raise ValueError(f"Target age {target_age} is beyond projection range")

    def get_milestone_projections(self) -> dict[int, YearlyProjection]:
        """Get projections at milestone ages (40, 50, 60)

        Returns:
            Dictionary mapping age to YearlyProjection
        """
        current_age = self.profile.get_current_age()
        milestone_ages = [40, 50, 60, 65]

        # Only include milestones in the future
        milestone_ages = [age for age in milestone_ages if age >= current_age]

        projections = self.calculate_yearly_projection()
        milestones = {}

        for milestone_age in milestone_ages:
            for projection in projections:
                if projection.age == milestone_age:
                    milestones[milestone_age] = projection
                    break

        return milestones
