import csv
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "study_log.csv"
DAY_NAMES = {
    1: "Monday", 2: "Tuesday", 3: "Wednesday",
    4: "Thursday", 5: "Friday", 6: "Saturday", 7: "Sunday"
}


class StudySession:
    """Stores one study session."""
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def to_row(self):
        return [self.day, self.subject, self.minutes]


def create_csv_if_missing():
    """Create the CSV file with a header if it does not exist."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["day", "subject", "minutes"])
        print("No saved CSV file was found. A new study_log.csv was created.")


def add_session():
    try:
        day = int(input("Enter day (1=Monday ... 7=Sunday): "))
        if day < 1 or day > 7:
            raise ValueError("Day must be between 1 and 7.")

        subject = input("Enter subject: ").strip()
        if not subject:
            raise ValueError("Subject cannot be empty.")

        minutes = int(input("Enter minutes studied: "))
        if minutes <= 0:
            raise ValueError("Minutes must be a positive whole number.")

        session = StudySession(day, subject, minutes)
        create_csv_if_missing()
        with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(session.to_row())
        print("Study session saved successfully.")

    except ValueError as error:
        print(f"Invalid entry: {error}")
    except OSError as error:
        print(f"File error while saving the session: {error}")


def view_sessions():
    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            rows = list(reader)

        if not rows:
            print("No study sessions have been saved yet.")
            return

        print("\nSAVED STUDY SESSIONS")
        print("-" * 52)
        print(f"{'Day':<12}{'Subject':<22}{'Minutes':>10}")
        print("-" * 52)
        for row in rows:
            day_number = int(row["day"])
            print(f"{DAY_NAMES[day_number]:<12}{row['subject']:<22}{int(row['minutes']):>10}")
        print("-" * 52)

    except FileNotFoundError:
        print("CSV file not found. Add a session first; the file will be created.")
    except (OSError, ValueError, KeyError) as error:
        print(f"Could not read saved sessions: {error}")


def show_summary():
    try:
        data = pd.read_csv(CSV_FILE)
        if data.empty:
            print("There are no sessions to analyse.")
            return

        minutes_array = np.array(data["minutes"], dtype=int)
        total = np.sum(minutes_array)
        average = np.mean(minutes_array)
        longest = np.max(minutes_array)

        print("\nSTUDY TIME SUMMARY")
        print(f"Total study time: {total} minutes ({total / 60:.2f} hours)")
        print(f"Average per session: {average:.2f} minutes")
        print(f"Longest session: {longest} minutes")

        print("\nTotal minutes by subject:")
        print(data.groupby("subject")["minutes"].sum().sort_values(ascending=False))

        print("\nTotal minutes by day:")
        by_day = data.groupby("day")["minutes"].sum().reindex(range(1, 8), fill_value=0)
        by_day.index = [DAY_NAMES[number] for number in by_day.index]
        print(by_day)

    except FileNotFoundError:
        print("CSV file not found. Add a session first; the file will be created.")
    except (OSError, KeyError, ValueError) as error:
        print(f"Could not calculate the summary: {error}")


def display_charts():
    try:
        data = pd.read_csv(CSV_FILE)
        if data.empty:
            print("There are no sessions to plot.")
            return

        subject_totals = data.groupby("subject")["minutes"].sum().sort_values(ascending=False)
        day_totals = data.groupby("day")["minutes"].sum().reindex(range(1, 8), fill_value=0)

        plt.figure(figsize=(8, 5))
        subject_totals.plot(kind="bar")
        plt.title("Total Study Time by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total minutes studied")
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.show()

        plt.figure(figsize=(8, 5))
        plt.plot(day_totals.index, day_totals.values, marker="o")
        plt.title("Total Study Time by Day")
        plt.xlabel("Day of week (1 = Monday)")
        plt.ylabel("Total minutes studied")
        plt.xticks(range(1, 8), [DAY_NAMES[i][:3] for i in range(1, 8)])
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()

    except FileNotFoundError:
        print("CSV file not found. Add a session first; the file will be created.")
    except (OSError, KeyError, ValueError) as error:
        print(f"Could not generate charts: {error}")


def main():
    create_csv_if_missing()

    while True:
        print("\n===== WEEKLY STUDY TIME TRACKER =====")
        print("1. Add a study session")
        print("2. View saved sessions")
        print("3. Show study summary")
        print("4. Display charts")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Thank you for using Weekly Study Time Tracker!")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
