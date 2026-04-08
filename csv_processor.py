import csv
import logging

# Configure logging
logging.basicConfig(
    filename='processor.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Function to read CSV file
def read_csv(file_name):
    employees = []
    try:
        with open(file_name, 'r') as file:
            reader = csv.DictReader(file)
            if not reader.fieldnames:
                raise ValueError("CSV file is empty")

            for row in reader:
                try:
                    row['salary'] = float(row['salary'])
                    employees.append(row)
                except:
                    logging.error(f"Invalid salary value in row: {row}")
        logging.info("File read successfully")
        return employees

    except FileNotFoundError:
        logging.error("File not found")
        print("Error: File not found")
    except Exception as e:
        logging.error(str(e))
        print("Error:", e)

    return []


# Function to calculate department-wise average salary
def calculate_average(employees):
    dept_data = {}
    for emp in employees:
        dept = emp['dept']
        dept_data.setdefault(dept, []).append(emp['salary'])

    dept_avg = {dept: sum(salaries)/len(salaries) for dept, salaries in dept_data.items()}
    return dept_avg


# Function to find highest paid employee per department
def highest_paid(employees):
    highest = {}
    for emp in employees:
        dept = emp['dept']
        if dept not in highest or emp['salary'] > highest[dept]['salary']:
            highest[dept] = emp
    return highest


# Function to add bonus salary
def add_bonus(employees):
    for emp in employees:
        emp['bonus_salary'] = emp['salary'] * 1.10
    return employees


# Function to filter employees above average salary
def filter_above_avg(employees, dept_avg):
    result = []
    for emp in employees:
        if emp['salary'] > dept_avg[emp['dept']]:
            result.append(emp)
    return result


# Function to write updated CSV file
def write_csv(file_name, employees):
    try:
        with open(file_name, 'w', newline='') as file:
            fieldnames = ['id', 'name', 'dept', 'salary', 'bonus_salary']
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            for emp in employees:
                writer.writerow(emp)

        logging.info("Output file written successfully")

    except Exception as e:
        logging.error(f"Error writing file: {e}")


# Main function
def main():
    input_file = 'employees.csv'
    output_file = 'updated_employees.csv'

    employees = read_csv(input_file)

    if not employees:
        print("No data to process")
        return

    dept_avg = calculate_average(employees)
    highest = highest_paid(employees)

    employees = add_bonus(employees)
    above_avg = filter_above_avg(employees, dept_avg)

    # Display results
    print("\nDepartment-wise Average Salary:")
    for dept, avg in dept_avg.items():
        print(f"{dept} -> {int(avg)}")

    print("\nHighest Paid Employee per Department:")
    for dept, emp in highest.items():
        print(f"{dept} -> {emp['name']} ({int(emp['salary'])})")

    print("\nEmployees Above Department Average:")
    for emp in above_avg:
        print(f"{emp['name']} ({emp['dept']}, {int(emp['salary'])})")

    # Write output file
    write_csv(output_file, employees)


if __name__ == "__main__":
    main()
