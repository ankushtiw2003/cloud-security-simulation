
import unittest
from pathlib import Path

# Get the main project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Get the tests folder
TESTS_DIR = PROJECT_DIR / "tests"


def run_all_tests():

    print("=" * 55)
    print("CLOUD SECURITY SIMULATION - COMPLETE TEST SUITE")
    print("=" * 55)

    # Discover all test files
    test_suite = unittest.defaultTestLoader.discover(
        start_dir=str(TESTS_DIR),
        pattern="test_*.py",
        top_level_dir=str(PROJECT_DIR)
    )

    # Run all discovered tests
    test_runner = unittest.TextTestRunner(
        verbosity=2
    )

    result = test_runner.run(test_suite)

    print("\n" + "=" * 55)
    print("TEST SUMMARY")
    print("=" * 55)

    print("Tests run:", result.testsRun)
    print("Failures:", len(result.failures))
    print("Errors:", len(result.errors))

    if result.wasSuccessful():
        print("\nAll tests passed successfully!")
    else:
        print("\nSome tests need attention.")

    return result.wasSuccessful()


if __name__ == "__main__":

    run_all_tests()
