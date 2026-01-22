"""Abstract repository interface for data persistence"""

from abc import ABC, abstractmethod
from typing import List, Optional
from src.models.profile import UserProfile


class ProfileRepository(ABC):
    """Abstract base class for profile data persistence

    This interface defines the contract for profile storage operations.
    Implementations can use JSON, MongoDB, SQL databases, etc. without
    affecting the rest of the application.
    """

    @abstractmethod
    def save(self, profile: UserProfile) -> str:
        """Save a new profile or update existing one

        Args:
            profile: UserProfile object to save

        Returns:
            str: Profile ID for future retrieval

        Raises:
            ValueError: If profile data is invalid
            IOError: If save operation fails
        """
        pass

    @abstractmethod
    def load(self, profile_id: str) -> Optional[UserProfile]:
        """Load a profile by ID

        Args:
            profile_id: Unique profile identifier

        Returns:
            UserProfile if found, None otherwise

        Raises:
            IOError: If load operation fails
        """
        pass

    @abstractmethod
    def list_all(self) -> List[UserProfile]:
        """List all saved profiles

        Returns:
            List of UserProfile objects

        Raises:
            IOError: If list operation fails
        """
        pass

    @abstractmethod
    def delete(self, profile_id: str) -> bool:
        """Delete a profile by ID

        Args:
            profile_id: Unique profile identifier

        Returns:
            bool: True if deleted, False if not found

        Raises:
            IOError: If delete operation fails
        """
        pass

    @abstractmethod
    def update(self, profile_id: str, profile: UserProfile) -> bool:
        """Update an existing profile

        Args:
            profile_id: Unique profile identifier
            profile: Updated UserProfile object

        Returns:
            bool: True if updated, False if not found

        Raises:
            ValueError: If profile data is invalid
            IOError: If update operation fails
        """
        pass
