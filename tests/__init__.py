"""
Package initialization for tests module
"""

import unittest

# Discover and load all tests
loader = unittest.TestLoader()
suite = loader.discover('.', pattern='test_*.py')
