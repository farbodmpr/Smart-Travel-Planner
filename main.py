# Smart Travel Planner

trips = []


# Display the main menu
def show_menu():
    print("\n========== SMART TRAVEL PLANNER ==========")
    print("1. Create a new trip")
    print("2. Show all trips")
    print("3. Search for a trip")
    print("4. Edit trip information")
    print("5. Delete a trip")
    print("6. Add a daily activity")
    print("7. Show trip itinerary")
    print("8. Add a travel expense")
    print("9. Show trip budget report")
    print("10. Sort trips by budget")
    print("11. Show travel statistics")
    print("12. Exit")


# Find a trip using its ID
def find_trip(trip_list, trip_id):
    for trip in trip_list:
        if trip[0] == trip_id:
            return trip

    return None


# Create a new trip
def create_trip(trip_list):
    trip_id = input("Enter trip ID: ").strip()

    if trip_id == "":
        print("Trip ID cannot be empty.")
        return

    if find_trip(trip_list, trip_id) is not None:
        print("This trip ID already exists.")
        return

    trip_name = input("Enter trip name: ").strip()

    if trip_name == "":
        print("Trip name cannot be empty.")
        return

    destination = input("Enter destination: ").strip()

    if destination == "":
        print("Destination cannot be empty.")
        return

    days = input("Enter number of days: ").strip()

    if days.isdigit() is False or int(days) <= 0:
        print("Invalid number of days.")
        return

    days = int(days)

    budget = input("Enter total trip budget: ").strip()

    if budget.isdigit() is False or int(budget) <= 0:
        print("Invalid budget.")
        return

    budget = int(budget)

    # Each trip contains its own activities and expenses
    new_trip = [
        trip_id,
        trip_name,
        destination,
        days,
        budget,
        [],
        []
    ]

    trip_list.append(new_trip)

    print("Trip created successfully.")


# Display all trips
def show_trips(trip_list):
    if len(trip_list) == 0:
        print("No trips available.")
        return

    print("\n========== YOUR TRIPS ==========")

    for trip in trip_list:
        print("------------------------------")
        print("ID:", trip[0])
        print("Name:", trip[1])
        print("Destination:", trip[2])
        print("Duration:", trip[3], "days")
        print("Budget:", trip[4])
        print("Activities:", len(trip[5]))
        print("Expenses:", len(trip[6]))


# Search for a trip
def search_trip(trip_list):
    search = input("Enter trip name or destination: ").strip().lower()

    if search == "":
        print("Search input cannot be empty.")
        return

    found = False

    for trip in trip_list:
        if search in trip[1].lower() or search in trip[2].lower():
            print("\nTrip Found:")
            print("ID:", trip[0])
            print("Name:", trip[1])
            print("Destination:", trip[2])
            print("Duration:", trip[3], "days")
            print("Budget:", trip[4])

            found = True

    if found is False:
        print("No matching trip was found.")


# Edit trip information
def edit_trip(trip_list):
    trip_id = input("Enter trip ID: ").strip()

    trip = find_trip(trip_list, trip_id)

    if trip is None:
        print("Trip not found.")
        return

    print("Leave a field empty to keep its current value.")

    new_name = input("New trip name: ").strip()
    new_destination = input("New destination: ").strip()
    new_days = input("New number of days: ").strip()
    new_budget = input("New budget: ").strip()

    # Validate new values before updating
    if new_days != "":
        if new_days.isdigit() is False or int(new_days) <= 0:
            print("Invalid number of days.")
            return

    if new_budget != "":
        if new_budget.isdigit() is False or int(new_budget) <= 0:
            print("Invalid budget.")
            return

    # Apply changes
    if new_name != "":
        trip[1] = new_name

    if new_destination != "":
        trip[2] = new_destination

    if new_days != "":
        trip[3] = int(new_days)

    if new_budget != "":
        trip[4] = int(new_budget)

    print("Trip updated successfully.")


# Delete a trip
def delete_trip(trip_list):
    trip_id = input("Enter trip ID: ").strip()

    trip = find_trip(trip_list, trip_id)

    if trip is None:
        print("Trip not found.")
        return

    confirmation = input(
        "Delete this trip and all its data? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        trip_list.remove(trip)
        print("Trip deleted successfully.")
    else:
        print("Deletion cancelled.")


# Add an activity to a trip
def add_activity(trip_list):
    trip_id = input("Enter trip ID: ").strip()

    trip = find_trip(trip_list, trip_id)

    if trip is None:
        print("Trip not found.")
        return

    day = input("Enter trip day: ").strip()

    if day.isdigit() is False:
        print("Invalid day.")
        return

    day = int(day)

    if day < 1 or day > trip[3]:
        print("Day is outside the trip duration.")
        return

    activity_name = input("Enter activity name: ").strip()

    if activity_name == "":
        print("Activity name cannot be empty.")
        return

    location = input("Enter activity location: ").strip()

    if location == "":
        print("Location cannot be empty.")
        return

    activity_cost = input("Enter estimated activity cost: ").strip()

    if activity_cost.isdigit() is False:
        print("Invalid activity cost.")
        return

    activity_cost = int(activity_cost)

    # Activity structure: day, name, location, estimated cost
    new_activity = [
        day,
        activity_name,
        location,
        activity_cost
    ]

    trip[5].append(new_activity)

    print("Activity added successfully.")


# Display the itinerary of a trip
def show_itinerary(trip_list):
    trip_id = input("Enter trip ID: ").strip()

    trip = find_trip(trip_list, trip_id)

    if trip is None:
        print("Trip not found.")
        return

    print("\n========== TRIP ITINERARY ==========")
    print("Trip:", trip[1])
    print("Destination:", trip[2])

    for day in range(1, trip[3] + 1):
        print("\nDay", day)
        found = False

        for activity in trip[5]:
            if activity[0] == day:
                print("------------------------------")
                print("Activity:", activity[1])
                print("Location:", activity[2])
                print("Estimated Cost:", activity[3])

                found = True

        if found is False:
            print("No activities planned for this day.")


# Add an expense to a trip
def add_expense(trip_list):
    trip_id = input("Enter trip ID: ").strip()

    trip = find_trip(trip_list, trip_id)

    if trip is None:
        print("Trip not found.")
        return

    category = input(
        "Enter category (Food / Transport / Hotel / Other): "
    ).strip().capitalize()

    if category == "":
        print("Category cannot be empty.")
        return

    amount = input("Enter expense amount: ").strip()

    if amount.isdigit() is False or int(amount) <= 0:
        print("Invalid expense amount.")
        return

    amount = int(amount)

    description = input("Enter expense description: ").strip()

    if description == "":
        print("Description cannot be empty.")
        return

    # Expense structure: category, amount, description
    new_expense = [
        category,
        amount,
        description
    ]

    trip[6].append(new_expense)

    print("Expense added successfully.")


# Generate a budget report for a trip
def show_budget_report(trip_list):
    trip_id = input("Enter trip ID: ").strip()

    trip = find_trip(trip_list, trip_id)

    if trip is None:
        print("Trip not found.")
        return

    total_expenses = 0

    for expense in trip[6]:
        total_expenses += expense[1]

    remaining_budget = trip[4] - total_expenses

    print("\n========== BUDGET REPORT ==========")
    print("Trip:", trip[1])
    print("Total Budget:", trip[4])
    print("Total Expenses:", total_expenses)
    print("Remaining Budget:", remaining_budget)

    if remaining_budget > 0:
        print("Status: Within Budget")

    elif remaining_budget == 0:
        print("Status: Budget Fully Used")

    else:
        print("Status: Over Budget")
        print("Overspending:", abs(remaining_budget))

    if total_expenses > 0:
        most_expensive = trip[6][0]

        for expense in trip[6]:
            if expense[1] > most_expensive[1]:
                most_expensive = expense

        print("\nMost Expensive Expense:")
        print("Category:", most_expensive[0])
        print("Amount:", most_expensive[1])
        print("Description:", most_expensive[2])


# Sort trips by budget
def sort_trips(trip_list, reverse_order=False):
    if len(trip_list) == 0:
        print("No trips available.")
        return

    # Sort a copy to preserve the original order
    sorted_trips = trip_list.copy()

    sorted_trips.sort(
        key=lambda trip: trip[4],
        reverse=reverse_order
    )

    print("\n========== SORTED TRIPS ==========")

    for trip in sorted_trips:
        print("------------------------------")
        print("Name:", trip[1])
        print("Destination:", trip[2])
        print("Budget:", trip[4])


# Generate statistics for all trips
def show_statistics(trip_list):
    if len(trip_list) == 0:
        print("No trip data available.")
        return

    total_budget = 0
    total_expenses = 0
    total_days = 0

    destinations = []

    for trip in trip_list:
        total_budget += trip[4]
        total_days += trip[3]

        if trip[2] not in destinations:
            destinations.append(trip[2])

        for expense in trip[6]:
            total_expenses += expense[1]

    average_budget = total_budget / len(trip_list)

    print("\n========== TRAVEL STATISTICS ==========")
    print("Total Trips:", len(trip_list))
    print("Unique Destinations:", len(destinations))
    print("Total Travel Days:", total_days)
    print("Total Planned Budget:", total_budget)
    print("Total Actual Expenses:", total_expenses)
    print("Average Budget Per Trip:", round(average_budget, 2))

    print("\nDestinations:")

    for destination in destinations:
        print("-", destination)


# Main program loop
while True:
    show_menu()

    choice = input("\nChoose an option: ").strip()

    match choice:

        case "1":
            create_trip(trips)

        case "2":
            show_trips(trips)

        case "3":
            search_trip(trips)

        case "4":
            edit_trip(trips)

        case "5":
            delete_trip(trips)

        case "6":
            add_activity(trips)

        case "7":
            show_itinerary(trips)

        case "8":
            add_expense(trips)

        case "9":
            show_budget_report(trips)

        case "10":
            print("1. Lowest to highest")
            print("2. Highest to lowest")

            sort_choice = input("Choose sorting order: ").strip()

            if sort_choice == "1":
                sort_trips(trips)

            elif sort_choice == "2":
                sort_trips(trips, True)

            else:
                print("Invalid sorting option.")

        case "11":
            show_statistics(trips)

        case "12":
            print("Thank you for using Smart Travel Planner.")
            break

        case _:
            print("Invalid menu option.")
