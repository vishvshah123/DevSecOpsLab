# DevSecOpsLab - Main Application
# A simple Python application for DevSecOps pipeline demonstration

import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def health_check():
    """Health check endpoint for monitoring integration."""
    logger.info("Health check: OK")
    return {"status": "healthy", "service": "DevSecOpsLab"}

def main():
    print("Welcome to DevSecOpsLab!")
    print("This is a sample application for CI/CD pipeline testing.")
    health_check()

if __name__ == "__main__":
    main()
