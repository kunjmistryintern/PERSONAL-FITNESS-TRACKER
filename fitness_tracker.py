
# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime



# FitnessTracker Class (OOP Concept)

class FitnessTracker:
    def __init__(self, file_name):
        self.file_name = file_name
        self.data = pd.read_csv(file_name)
        self.data['Date'] = pd.to_datetime(self.data['Date'])

    # Log New Activity (Control Structures)
    
    def log_activity(self, activity_type, duration, calories):

        if duration <= 0 or calories <= 0:
            print("Duration and Calories must be positive values.")
            return

        new_data = {
            "Date": datetime.today().strftime('%Y-%m-%d'),
            "Activity Type": activity_type,
            "Duration (Minutes)": duration,
            "Calories Burned": calories
        }

        self.data = pd.concat([self.data, pd.DataFrame([new_data])])

        print("Activity logged successfully!")

   # Calculate Metrics (NumPy and Pandas)

    def calculate_metrics(self):

        total_calories = np.sum(self.data['Calories Burned'])
        avg_duration = np.mean(self.data['Duration (Minutes)'])
        activity_count = self.data['Activity Type'].value_counts()
        
        print(" ")
        print("FITNESS METRICS")
        print("---------------------")
        print(f"Total Calories Burned: {total_calories}")
        print(f"Average Workout Duration: {avg_duration:.2f} minutes")
        print(" ")
        print("Activity Frequency:")
        print(activity_count)

    # Filter Activities
    
    def filter_activities(self, activity_type=None):

        if activity_type:
            filtered = self.data[self.data['Activity Type'] == activity_type]
            print(" ")
            print(f"Filtered Data for {activity_type}")
            print(filtered)
        else:
            print(self.data)

    # Generate Summary Report
    
    def generate_report(self):

        print(" ")
        print("FITNESS SUMMARY REPORT")
        print("-------------------------")
        print(self.data.describe())


    # Data Visualization (Matplotlib and Seaborn)

    def visualize_bar_chart(self):
        sns.set(style="whitegrid")
        plt.figure(figsize=(10, 6))
        self.data.groupby('Activity Type')['Duration (Minutes)'].sum().plot(
            kind='bar', title="Total Time Spent on Each Activity", edgecolor='black')
        plt.xlabel("Activity Type", fontsize=12)
        plt.ylabel("Minutes", fontsize=12)
        plt.xticks(rotation=45, ha='right')
        plt.grid(axis='y', alpha=0.3)
        plt.tight_layout()
        plt.show()

    def visualize_line_chart(self):
        sns.set(style="whitegrid")
        plt.figure(figsize=(12, 6))
        plt.plot(self.data['Date'], self.data['Calories Burned'], marker='o', 
                 linewidth=2, markersize=8)
        plt.title("Calories Burned Over Time", fontsize=14, fontweight='bold')
        plt.xlabel("Date", fontsize=12)
        plt.ylabel("Calories", fontsize=12)
        plt.xticks(rotation=45, ha='right')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()

    def visualize_pie_chart(self):
        sns.set(style="whitegrid")
        plt.figure(figsize=(8, 8))
        self.data['Activity Type'].value_counts().plot(
            kind='pie', autopct='%1.1f%%', startangle=90,  
            shadow=True, explode=[0.05]*len(self.data['Activity Type'].value_counts()))
        plt.title("Activity Distribution", fontsize=14, fontweight='bold')
        plt.ylabel("")
        plt.tight_layout()
        plt.show()

    def visualize_heatmap(self):
        sns.set(style="whitegrid")
        plt.figure(figsize=(8, 6))
        sns.heatmap(
            self.data[['Duration (Minutes)', 'Calories Burned']].corr(),
            annot=True, cmap="coolwarm", fmt=".2f", linewidths=2, 
            linecolor='black', cbar_kws={'label': 'Correlation'}, 
            square=True, vmin=-1, vmax=1
        )
        plt.title("Correlation Heatmap", fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.show()


# MAIN PROGRAM 

def visualization_menu(tracker):
    while True:
        print(" ")
        print("----- VISUALIZATION MENU -----")
        print("1. Bar Plot")
        print("2. Line Chart")
        print("3. Pie Chart")
        print("4. Heat Map")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        match choice:
            case "1":
                tracker.visualize_bar_chart()
            case "2":
                tracker.visualize_line_chart()
            case "3":
                tracker.visualize_pie_chart()
            case "4":
                tracker.visualize_heatmap()
            case "5":
                break
            case _:
                print("Invalid choice. Try again.")


def main():
    tracker = None

    while True:
        print(" ")
        print("========== PERSONAL FITNESS TRACKER ==========")
        print(" ")
        print("1. Import Dataset and View data")
        print("2. Log New Activity")
        print("3. View Fitness Metrics")
        print("4. Filter Activities")
        print("5. Generate Report")
        print("6. Visualize Data")
        print("7. Exit")

        print(" ")
        choice = input("Enter your choice: ")
        print(" ")

        match choice:
            case "1":
                print(" ")
                tracker = FitnessTracker("fitness_activities.csv")
                print(" ")
                print("Dataset loaded. Showing first 5 rows:")
                print(tracker.data.head())

            case "2":
                if tracker is None:
                    print("Please import the dataset first.")
                    continue
                activity = input("Activity Type: ")
                duration = int(input("Duration (minutes): "))
                calories = int(input("Calories Burned: "))
                tracker.log_activity(activity, duration, calories)

            case "3":
                if tracker is None:
                    print("Please import the dataset first.")
                    continue
                tracker.calculate_metrics()

            case "4":
                if tracker is None:
                    print("Please import the dataset first.")
                    continue
                activity = input("Enter activity type to filter: ")
                tracker.filter_activities(activity)

            case "5":
                if tracker is None:
                    print("Please import the dataset first.")
                    continue
                tracker.generate_report()

            case "6":
                if tracker is None:
                    print("Please import the dataset first.")
                    continue
                visualization_menu(tracker)

            case "7":
                print("Thank you for using Fitness Tracker!")
                break

            case _:
                print("Invalid choice. Try again.")



if __name__ == "__main__":
    main()
