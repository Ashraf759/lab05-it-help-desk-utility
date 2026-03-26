# ITlab5.py
# IT Help Desk Utility: Collects user info, checks system details,
# and generates a basic support summary for IT professionals.

import platform
import datetime

# Data structure: known departments in the organization
DEPARTMENTS = ["IT", "Finance", "HR", "Engineering", "Marketing", "Other"]


def get_user_info():
    """Prompt the technician to enter the user's basic info."""
    print("\n" + "=" * 50)
    print("   IT HELP DESK — SYSTEM INFO UTILITY")
    print("=" * 50)

    name = input("\nEnter user's full name: ").strip()

    # Input validation loop
    while not name:
        print("Name cannot be blank. Please try again.")
        name = input("Enter user's full name: ").strip()

    print("\nAvailable departments:")
    for i, dept in enumerate(DEPARTMENTS, start=1):
        print(f"  {i}. {dept}")

    dept_choice = input("Enter department number: ").strip()

    if dept_choice.isdigit() and 1 <= int(dept_choice) <= len(DEPARTMENTS):
        department = DEPARTMENTS[int(dept_choice) - 1]
    else:
        department = "Unknown Department"

    urgent_choice = input("Is this an urgent issue? (yes/no): ").strip().lower()

    if urgent_choice == "yes":
        priority = "High"
        recommendation = "Escalate to support team immediately."
    else:
        priority = "Normal"
        recommendation = "Handle through standard support process."

    return name, department, priority, recommendation


def get_system_info():
    """Collect basic system information using the platform module."""
    info = {
        "OS": platform.system(),
        "OS Version": platform.version(),
        "Machine": platform.machine(),
        "Processor": platform.processor() or "N/A",
        "Python Version": platform.python_version(),
    }
    return info


def print_report(name, department, priority, recommendation, sys_info):
    """Print a formatted support summary report."""
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n" + "=" * 50)
    print("         SUPPORT SUMMARY REPORT")
    print("=" * 50)
    print(f"Technician Run Time : {now}")
    print(f"User Name           : {name}")
    print(f"Department          : {department}")
    print(f"Priority Level      : {priority}")
    print(f"Recommendation      : {recommendation}")
    print("-" * 50)
    print("SYSTEM INFORMATION")
    print("-" * 50)

    for key, value in sys_info.items():
        print(f"{key:<20}: {value}")

    print("=" * 50)
    print("Status: Report generated successfully.")
    print("=" * 50 + "\n")


def main():
    name, department, priority, recommendation = get_user_info()
    sys_info = get_system_info()
    print_report(name, department, priority, recommendation, sys_info)


if __name__ == "__main__":
    main()