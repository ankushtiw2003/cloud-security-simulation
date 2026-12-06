
import time
import psutil
import os
from functools import wraps


def monitor_performance(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        process = psutil.Process(os.getpid())

        # Start monitoring
        start_time = time.perf_counter()

        memory_before = process.memory_info().rss / (1024 * 1024)

        # Execute original function
        result = function(*args, **kwargs)

        # Stop monitoring
        end_time = time.perf_counter()

        memory_after = process.memory_info().rss / (1024 * 1024)

        execution_time = end_time - start_time

        memory_used = max(0, memory_after - memory_before)

        # Display performance results
        print("\n========== PERFORMANCE REPORT ==========")

        print(
            f"Function: {function.__name__}"
        )

        print(
            f"Execution Time: {execution_time:.6f} seconds"
        )

        print(
            f"Memory Before: {memory_before:.2f} MB"
        )

        print(
            f"Memory After: {memory_after:.2f} MB"
        )

        print(
            f"Memory Change: {memory_used:.2f} MB"
        )

        print("========================================")

        return result

    return wrapper


# Example function for testing
@monitor_performance
def sample_task():

    total = 0

    for number in range(1000000):
        total += number

    return total


if __name__ == "__main__":

    print("Starting performance monitoring...")

    result = sample_task()

    print("\nSample task completed!")
    print("Result:", result)
