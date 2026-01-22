"""JSON-based implementation of ProfileRepository"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import List, Optional
from src.data.repository import ProfileRepository
from src.models.profile import UserProfile


class JSONProfileRepository(ProfileRepository):
    """JSON file-based storage implementation for user profiles

    Stores profiles as individual JSON files in a specified directory.
    Filename format: {profile_name}_{profile_id}.json
    """

    def __init__(self, storage_dir: str = "data/profiles"):
        """Initialize JSON repository

        Args:
            storage_dir: Directory path where profiles will be stored
        """
        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(parents=True, exist_ok=True)

    def _generate_profile_id(self) -> str:
        """Generate unique profile ID using timestamp"""
        return datetime.now().strftime("%Y%m%d_%H%M%S")

    def _get_file_path(self, profile_id: str) -> Path:
        """Get file path for a profile ID"""
        return self.storage_dir / f"{profile_id}.json"

    def _profile_to_dict(self, profile: UserProfile) -> dict:
        """Convert UserProfile to dictionary for JSON serialization"""
        data = profile.model_dump()
        # Convert date/datetime objects to ISO format strings
        if isinstance(data.get("date_of_birth"), str):
            pass  # Already a string
        else:
            data["date_of_birth"] = profile.date_of_birth.isoformat()

        if isinstance(data.get("created_at"), str):
            pass
        else:
            data["created_at"] = profile.created_at.isoformat()

        if isinstance(data.get("updated_at"), str):
            pass
        else:
            data["updated_at"] = profile.updated_at.isoformat()

        return data

    def _dict_to_profile(self, data: dict) -> UserProfile:
        """Convert dictionary to UserProfile"""
        # The Pydantic model will handle type conversion
        return UserProfile(**data)

    def save(self, profile: UserProfile) -> str:
        """Save a new profile

        Args:
            profile: UserProfile object to save

        Returns:
            str: Profile ID for future retrieval

        Raises:
            ValueError: If profile data is invalid
            IOError: If save operation fails
        """
        try:
            # Generate profile ID if not already set
            if not profile.profile_id:
                profile.profile_id = self._generate_profile_id()

            profile.updated_at = datetime.now()

            file_path = self._get_file_path(profile.profile_id)

            # Convert profile to dict and save as JSON
            data = self._profile_to_dict(profile)

            with open(file_path, "w") as f:
                json.dump(data, f, indent=2)

            return profile.profile_id

        except ValueError as e:
            raise ValueError(f"Invalid profile data: {str(e)}")
        except IOError as e:
            raise IOError(f"Failed to save profile: {str(e)}")

    def load(self, profile_id: str) -> Optional[UserProfile]:
        """Load a profile by ID

        Args:
            profile_id: Unique profile identifier

        Returns:
            UserProfile if found, None otherwise

        Raises:
            IOError: If load operation fails
        """
        try:
            file_path = self._get_file_path(profile_id)

            if not file_path.exists():
                return None

            with open(file_path, "r") as f:
                data = json.load(f)

            return self._dict_to_profile(data)

        except IOError as e:
            raise IOError(f"Failed to load profile: {str(e)}")
        except (ValueError, TypeError) as e:
            raise IOError(f"Invalid profile data in file: {str(e)}")

    def list_all(self) -> List[UserProfile]:
        """List all saved profiles

        Returns:
            List of UserProfile objects

        Raises:
            IOError: If list operation fails
        """
        try:
            profiles = []

            # Find all .json files in storage directory
            for file_path in self.storage_dir.glob("*.json"):
                try:
                    with open(file_path, "r") as f:
                        data = json.load(f)
                    profile = self._dict_to_profile(data)
                    profiles.append(profile)
                except (IOError, ValueError, TypeError):
                    # Skip corrupted files
                    continue

            # Sort by creation date (newest first)
            profiles.sort(key=lambda p: p.created_at, reverse=True)
            return profiles

        except IOError as e:
            raise IOError(f"Failed to list profiles: {str(e)}")

    def delete(self, profile_id: str) -> bool:
        """Delete a profile by ID

        Args:
            profile_id: Unique profile identifier

        Returns:
            bool: True if deleted, False if not found

        Raises:
            IOError: If delete operation fails
        """
        try:
            file_path = self._get_file_path(profile_id)

            if not file_path.exists():
                return False

            os.remove(file_path)
            return True

        except IOError as e:
            raise IOError(f"Failed to delete profile: {str(e)}")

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
        try:
            file_path = self._get_file_path(profile_id)

            if not file_path.exists():
                return False

            # Set the profile ID and update timestamp
            profile.profile_id = profile_id
            profile.updated_at = datetime.now()

            # Save updated profile
            data = self._profile_to_dict(profile)

            with open(file_path, "w") as f:
                json.dump(data, f, indent=2)

            return True

        except ValueError as e:
            raise ValueError(f"Invalid profile data: {str(e)}")
        except IOError as e:
            raise IOError(f"Failed to update profile: {str(e)}")
