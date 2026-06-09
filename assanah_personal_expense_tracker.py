"""
Author: Ashenna Assanah
Date: 2026-06-09
Program: Personal Expense Tracker
Tier Attempted: Advanced
"""

import csv
import datetime
import os

EXPENSE_FILE = "expenses.csv"
REPORT_FILE = "expense_report.txt"
HEADER = ["Date", "Description", "Amount", "Category"]


def build_record(description, amount, category):
    """Build and return one expense record as a list of fields."""
    today = str(datetime.date.today())
    short_description = description[:30]
    formatted_amount = f"{amount:.2f}"
    record_string = ",".join([today, short_description, formatted_amount, category])
    return record_string.split(",")


def load_records(filename):
    """Load expense records from a CSV file and return a list of rows."""
    records = []

    if not os.path.exists(filename):
        return records

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) == 0:
                    continue

                if row[0].strip().lower() == "date":
                    continue

                if len(row) == 4:
                    records.append([field.strip() for field in row])

    except FileNotFoundError:
        return []

    return records


def save_record(filename, record):
    """Append one expense record to the CSV file."""
    file_exists = os.path.exists(filename)

    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(HEADER)

        writer.writerow(record)


def display_records(records):
    """Display expense records in an aligned table format."""
    if len(records) == 0:
        print("No expenses on record yet.")
        return

    print(f"{'Date':<12} {'Description':<30} {'Amount':>12} {'Category':<15}")
    print("-" * 75)

    for record in records:
        date = record[0]
        description = record[1]
        amount = float(record[2])
        category = record[3]

        print(f"{date:<12} {description:<30} ${amount:>10.2f} {category:<15}")


def search_expenses(records, keyword):
    """Return records where the keyword appears in the description or category."""
    matches = []
    keyword = keyword.lower()

    for record in records:
        description = record[1].lower()
        category = record[3].lower()

        if keyword in description or keyword in category:
            matches.append(record)

    return matches


def calculate_totals(records):
    """Calculate total spending by category using a list of tuples."""
    totals = []

    for record in records:
        category = record[3]
        amount = float(record[2])
        found = False
        updated_totals = []

        for existing_category, existing_total in totals:
            if existing_category.lower() == category.lower():
                updated_totals.append((existing_category, existing_total + amount))
                found = True
            else:
                updated_totals.append((existing_category, existing_total))

        if not found:
            updated_totals.append((category, amount))

        totals = updated_totals

    totals.sort(key=lambda item: item[1], reverse=True)
    return totals


def display_totals(totals):
    """Display category totals in a readable format."""
    print("\n===== Spending by Category =====")

    if len(totals) == 0:
        print("No category totals available.")
    else:
        for category, total in totals:
            print(f"{category:<20} ${total:>10.2f}")

    print("=" * 32)


def filter_by_month(records, year, month):
    """Return records that match the given year and month using string slicing."""
    monthly_records = []

    for record in records:
        date_string = record[0]
        record_year = date_string[:4]
        record_month = date_string[5:7]

        if record_year == year and record_month == month:
            monthly_records.append(record)

    return monthly_records


def generate_report(records, filename):
    """Generate a summary report file and return the number of lines written."""
    today = datetime.date.today()
    current_year = str(today.year)
    current_month = f"{today.month:02d}"

    totals = calculate_totals(records)
    monthly_records = filter_by_month(records, current_year, current_month)

    total_spending = 0
    for record in records:
        total_spending += float(record[2])

    monthly_spending = 0
    for record in monthly_records:
        monthly_spending += float(record[2])

    report = f"""
===================================
       EXPENSE SUMMARY REPORT
Generated: {today}
===================================
Total records       : {len(records)}
Total spending      : ${total_spending:.2f}

--- Spending by Category ---
"""

    if len(totals) == 0:
        report += "No category totals available.\n"
    else:
        for category, total in totals:
            report += f"{category:<20}: ${total:>10.2f}\n"

    report += f"""
--- This Month ({current_year}-{current_month}) ---
Records this month  : {len(monthly_records)}
Spending this month : ${monthly_spending:.2f}
===================================
"""

    lines = report.strip().splitlines()

    with open(filename, "w") as file:
        line_count = 0

        for line in lines:
            file.write(line + "\n")
            line_count += 1

    return line_count


def get_valid_amount():
    """Prompt the user until a valid numeric amount is entered."""
    while True:
        amount_text = input("Amount: ").strip()

        try:
            amount = float(amount_text)

            if amount < 0:
                print("Amount cannot be negative. Please try again.")
            else:
                return amount

        except ValueError:
            print("Invalid amount. Please enter a number, such as 25.50.")


def get_valid_category():
    """Prompt the user until the category starts with a letter."""
    while True:
        category = input("Category: ").strip()

        if category == "":
            print("Category cannot be blank. Please try again.")
        elif (
            category.startswith("0") or category.startswith("1") or
            category.startswith("2") or category.startswith("3") or
            category.startswith("4") or category.startswith("5") or
            category.startswith("6") or category.startswith("7") or
            category.startswith("8") or category.startswith("9") or
            category.startswith("!") or category.startswith("@") or
            category.startswith("#") or category.startswith("$") or
            category.startswith("%") or category.startswith("&") or
            category.startswith("*") or category.startswith("-") or
            category.startswith("_")
        ):
            print("Category must start with a letter. Please try again.")
        else:
            return category


def get_number_of_expenses():
    """Prompt the user until a valid whole number of expenses is entered."""
    while True:
        number_text = input("\nHow many expenses do you want to add? ").strip()

        try:
            number = int(number_text)

            if number < 0:
                print("Please enter 0 or a positive whole number.")
            else:
                return number

        except ValueError:
            print("Invalid entry. Please enter a whole number.")


def main():
    """Run the Personal Expense Tracker program."""
    print("===== Your Expense Records =====")
    records = load_records(EXPENSE_FILE)
    display_records(records)

    number_of_expenses = get_number_of_expenses()

    for count in range(number_of_expenses):
        print(f"\n--- Expense {count + 1} ---")
        description = input("Description: ").strip()
        amount = get_valid_amount()
        category = get_valid_category()

        record = build_record(description, amount, category)
        save_record(EXPENSE_FILE, record)

    print("\n===== Updated Expense Records =====")
    records = load_records(EXPENSE_FILE)
    display_records(records)

    search_choice = input("\nWould you like to search your expenses? (yes/no): ").strip().lower()

    if search_choice == "yes" or search_choice == "y":
        keyword = input("Enter a search keyword: ").strip()
        matches = search_expenses(records, keyword)

        print("\n===== Search Results =====")

        if len(matches) == 0:
            print("No matching expenses found.")
        else:
            display_records(matches)

    totals = calculate_totals(records)
    display_totals(totals)

    today = datetime.date.today()
    current_year = str(today.year)
    current_month = f"{today.month:02d}"
    monthly_records = filter_by_month(records, current_year, current_month)

    print(f"\n===== Expenses This Month ({current_year}-{current_month}) =====")
    display_records(monthly_records)

    lines_written = generate_report(records, REPORT_FILE)
    print(f"\nReport saved to {REPORT_FILE} ({lines_written} lines written).")


try:
    main()

except FileNotFoundError as error:
    print(f"File error: A required file could not be found. Details: {error}")

except ValueError as error:
    print(f"Input error: A bad value was entered. Details: {error}")

except Exception as error:
    print(f"An unexpected error occurred. Details: {error}")

finally:
    print("Thank you for using Expense Tracker. Goodbye!")
    