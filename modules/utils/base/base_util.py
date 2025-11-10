"""
Narativa-Xploit v2.0 - BaseUtil Class
Author: @Seven7DeadlySin

Base class untuk semua utility modules
Menyediakan functionality dasar seperti logging, error handling, dan result management
"""

import os
import json
import csv
from datetime import datetime
from typing import Any, Dict, List, Optional


class BaseUtil:
    """
    Base class untuk semua utility modules

    Provides:
    - Configuration management
    - Logging system
    - Error handling
    - Result storage
    - Statistics tracking
    """

    def __init__(self, config=None):
        """
        Initialize BaseUtil

        Args:
            config: Configuration object (ConfigManager instance)
        """
        self.config = config
        self.logger = None  # Will be set by child class
        self.results = []
        self.errors = []
        self.stats = {
            'start_time': None,
            'end_time': None,
            'duration': None,
            'total_processed': 0,
            'successful': 0,
            'failed': 0
        }

    def validate_input(self, data: Any) -> bool:
        """
        Validate input data
        Must be implemented by child classes

        Args:
            data: Data to validate

        Returns:
            bool: True if valid, False otherwise

        Raises:
            NotImplementedError: If not implemented by child class
        """
        raise NotImplementedError("Child class must implement validate_input()")

    def execute(self, *args, **kwargs) -> Any:
        """
        Main execution method
        Must be implemented by child classes

        Returns:
            Execution results

        Raises:
            NotImplementedError: If not implemented by child class
        """
        raise NotImplementedError("Child class must implement execute()")

    def start_timer(self):
        """Start execution timer"""
        self.stats['start_time'] = datetime.now()

    def stop_timer(self):
        """Stop execution timer and calculate duration"""
        self.stats['end_time'] = datetime.now()
        if self.stats['start_time']:
            duration = self.stats['end_time'] - self.stats['start_time']
            self.stats['duration'] = duration.total_seconds()

    def add_result(self, result: Any):
        """
        Add result to results list

        Args:
            result: Result to add
        """
        self.results.append(result)
        self.stats['successful'] += 1

    def add_error(self, error: Exception, context: Optional[Dict] = None):
        """
        Add error to errors list

        Args:
            error: Exception object
            context: Additional context information
        """
        error_info = {
            'timestamp': datetime.now().isoformat(),
            'type': type(error).__name__,
            'message': str(error),
            'context': context or {}
        }
        self.errors.append(error_info)
        self.stats['failed'] += 1

        if self.logger:
            self.logger.error(f"{error_info['type']}: {error_info['message']}")

    def get_results(self) -> List:
        """
        Get all results

        Returns:
            List of results
        """
        return self.results

    def get_errors(self) -> List[Dict]:
        """
        Get all errors

        Returns:
            List of error dictionaries
        """
        return self.errors

    def get_stats(self) -> Dict:
        """
        Get execution statistics

        Returns:
            Dictionary containing statistics
        """
        return self.stats.copy()

    def save_results(self, filepath: str, format: str = 'json'):
        """
        Save results to file

        Args:
            filepath: Path to output file
            format: Output format ('json', 'csv', 'txt')

        Raises:
            ValueError: If format not supported
        """
        # Create directory if not exists
        os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)

        if format == 'json':
            self._save_json(filepath)
        elif format == 'csv':
            self._save_csv(filepath)
        elif format == 'txt':
            self._save_txt(filepath)
        else:
            raise ValueError(f"Unsupported format: {format}")

        if self.logger:
            self.logger.info(f"Results saved to {filepath}")

    def _save_json(self, filepath: str):
        """Save results as JSON"""
        data = {
            'results': self.results,
            'statistics': self.stats,
            'errors': self.errors,
            'timestamp': datetime.now().isoformat()
        }
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2, default=str)

    def _save_csv(self, filepath: str):
        """Save results as CSV"""
        if not self.results:
            return

        with open(filepath, 'w', newline='') as f:
            if isinstance(self.results[0], dict):
                # If results are dictionaries
                writer = csv.DictWriter(f, fieldnames=self.results[0].keys())
                writer.writeheader()
                writer.writerows(self.results)
            else:
                # If results are simple values
                writer = csv.writer(f)
                writer.writerow(['Result'])
                for result in self.results:
                    writer.writerow([result])

    def _save_txt(self, filepath: str):
        """Save results as plain text"""
        with open(filepath, 'w') as f:
            for result in self.results:
                f.write(str(result) + '\n')

    def clear_results(self):
        """Clear results and errors"""
        self.results = []
        self.errors = []
        self.stats['successful'] = 0
        self.stats['failed'] = 0

    def __repr__(self) -> str:
        """String representation"""
        return f"<{self.__class__.__name__} results={len(self.results)} errors={len(self.errors)}>"

    def __str__(self) -> str:
        """Human-readable string"""
        return self.__repr__()
