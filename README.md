# Smart Travel Planner

A command-line Python application designed to organize trips, plan daily activities, track travel expenses, and analyze travel budgets.

## Overview

Smart Travel Planner helps users manage multiple trips, create daily itineraries, record travel expenses, monitor budgets, and generate travel statistics.

The project demonstrates the practical application of Python fundamentals in a travel management scenario.

## Features

- Create and manage multiple trips
- Display and search trip records
- Edit and delete existing trips
- Add daily activities to specific trip days
- Generate daily travel itineraries
- Record travel expenses by category
- Calculate total expenses and remaining budgets
- Detect overspending
- Identify the most expensive expense
- Sort trips by budget
- Generate overall travel statistics
- Calculate average trip budgets
- Track unique destinations and total travel days

## Technologies & Concepts

- Python
- Variables and Data Types
- Lists and Nested Lists
- Functions
- Conditional Statements
- Loops
- Match-Case
- Input Validation
- List Methods
- Sorting and Lambda Functions
- Basic Data Analysis

## Requirements

- Python 3.10 or newer

No external Python packages are required.

## Installation & Usage

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd Smart-Travel-Planner
   ```

3. Run the application:

   ```bash
   python main.py
   ```

## Data Storage

Trip information, activities, and expenses are currently stored in memory using Python lists.

Data is not permanently saved and will be reset when the application exits.

## Budget Calculation

The budget report calculates recorded travel expenses and compares them with the total trip budget.

Estimated activity costs are stored separately and are not automatically included in recorded expenses.

## Project Structure

```text
Smart-Travel-Planner/
│
├── main.py
├── README.md
└── .gitignore
```

## Future Improvements

- Persistent data storage using JSON
- Database integration
- Object-Oriented Programming
- Interactive graphical interface
- Travel API integration
- Map and location services

## Author

farbodmpr

## License

This project is available under the MIT License.