"""
TechMart Configuration
Different modes for training different difficulty levels
"""

class Config:
    """Base configuration"""
    SQLALCHEMY_DATABASE_URI = 'sqlite:///techmart.db'
    SECRET_KEY = 'training-key-change-in-production'
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class BeginnerMode(Config):
    """Level 1: Error-based only

    Students learn:
    - Basic SQL injection concepts
    - Error-based exploitation
    - UNION SELECT attacks
    """
    ENABLE_ERROR_MESSAGES = True
    VULNERABLE_ENDPOINTS = ['search']
    DESCRIPTION = 'Error-based SQL injection only'


class IntermediateMode(Config):
    """Levels 1-2: Error-based + UNION

    Students learn:
    - UNION-based attacks
    - Working around basic filters
    - Data extraction techniques
    """
    ENABLE_ERROR_MESSAGES = True
    VULNERABLE_ENDPOINTS = ['search', 'filter']
    DESCRIPTION = 'Error-based and UNION-based SQL injection'


class AdvancedMode(Config):
    """Levels 1-4: All vulnerabilities except second-order

    Students learn:
    - Blind boolean-based attacks
    - Time-based blind attacks
    - Advanced exploitation techniques
    """
    ENABLE_ERROR_MESSAGES = False
    VULNERABLE_ENDPOINTS = ['search', 'filter', 'product_info', 'reviews']
    DESCRIPTION = 'All SQL injection types including blind attacks'


class ExpertMode(Config):
    """All vulnerabilities + second-order

    Students learn:
    - Second-order SQL injection
    - Complex attack chains
    - Advanced persistence techniques
    """
    ENABLE_ERROR_MESSAGES = False
    VULNERABLE_ENDPOINTS = ['search', 'filter', 'product_info', 'reviews', 'profile']
    DESCRIPTION = 'All vulnerabilities including second-order injection'


# Default configuration
DEFAULT_CONFIG = ExpertMode
