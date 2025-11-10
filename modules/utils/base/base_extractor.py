"""
Narativa-Xploit v2.0 - BaseExtractor Class
Author: @Seven7DeadlySin

Base class untuk data extractor utilities
Menyediakan functionality untuk extract, parse, dan validate data
"""

from typing import Any, Optional
from .base_util import BaseUtil


class BaseExtractor(BaseUtil):
    """
    Base class untuk data extractors

    Provides:
    - Data extraction interface
    - Parsing methods
    - Validation framework
    - Result normalization
    """

    def __init__(self, config=None):
        """
        Initialize BaseExtractor

        Args:
            config: Configuration object
        """
        super().__init__(config)
        self.extracted_data = []

    def extract(self, source: Any) -> Any:
        """
        Extract data from source
        Must be implemented by child classes

        Args:
            source: Data source (file, URL, string, etc.)

        Returns:
            Extracted data

        Raises:
            NotImplementedError: If not implemented by child class
        """
        raise NotImplementedError("Child class must implement extract()")

    def parse(self, data: Any) -> Any:
        """
        Parse extracted data
        Must be implemented by child classes

        Args:
            data: Data to parse

        Returns:
            Parsed data

        Raises:
            NotImplementedError: If not implemented by child class
        """
        raise NotImplementedError("Child class must implement parse()")

    def validate(self, data: Any) -> bool:
        """
        Validate extracted/parsed data
        Can be overridden by child classes

        Args:
            data: Data to validate

        Returns:
            bool: True if valid, False otherwise
        """
        return data is not None

    def normalize(self, data: Any) -> Any:
        """
        Normalize data to standard format
        Can be overridden by child classes

        Args:
            data: Data to normalize

        Returns:
            Normalized data
        """
        return data

    def extract_and_validate(self, source: Any) -> Optional[Any]:
        """
        Extract data from source and validate it

        Args:
            source: Data source

        Returns:
            Validated data or None if invalid
        """
        try:
            # Extract data
            raw_data = self.extract(source)

            # Parse data
            parsed_data = self.parse(raw_data)

            # Validate data
            if not self.validate(parsed_data):
                if self.logger:
                    self.logger.warning(f"Validation failed for {source}")
                return None

            # Normalize data
            normalized_data = self.normalize(parsed_data)

            # Store result
            self.add_result(normalized_data)
            self.extracted_data.append(normalized_data)

            return normalized_data

        except Exception as e:
            self.add_error(e, {'source': source})
            return None

    def extract_batch(self, sources: list) -> list:
        """
        Extract data from multiple sources

        Args:
            sources: List of data sources

        Returns:
            List of extracted data
        """
        results = []

        self.start_timer()

        for source in sources:
            self.stats['total_processed'] += 1

            result = self.extract_and_validate(source)
            if result:
                results.append(result)

        self.stop_timer()

        return results

    def get_extracted_data(self) -> list:
        """
        Get all extracted data

        Returns:
            List of extracted data
        """
        return self.extracted_data

    def clear_extracted_data(self):
        """Clear extracted data"""
        self.extracted_data = []
