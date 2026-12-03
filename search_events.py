import pandas as pd
import os

file_path = "logs/drone_security_report.csv"

if not os.path.exists(file_path):
    print("Security report not found. Run drone_agent.py first.")
    exit()

data = pd.read_csv(file_path)

# Convert searchable columns to safe text values
for column in ["object", "location", "priority", "alert", "frame", "time"]:
    if column in data.columns:
        data[column] = data[column].fillna("").astype(str)

print("\n===== DRONE SECURITY ANALYST =====")
print("Ask questions about people, vehicles, locations or alerts.")
print("Examples:")
print("- Show all vehicles")
print("- Find people near the garage")
print("- Show vehicles at the main gate")
print("- Show medium priority alerts")
print("Type 'exit' to close.")

while True:

    question = input("\nAsk your question: ").lower().strip()

    if question == "exit":
        print("Search closed.")
        break

    # Start with all records
    results = data.copy()

    # Filter by object type
    if any(word in question for word in ["person", "people", "human"]):
        results = results[results["object"].str.lower() == "person"]

    elif any(word in question for word in ["vehicle", "vehicles", "car", "bus", "truck", "motorcycle"]):
        vehicles = ["car", "bus", "truck", "motorcycle"]
        results = results[results["object"].str.lower().isin(vehicles)]

    # Filter by location
    if "main gate" in question or "gate" in question:
        results = results[
            results["location"].str.contains("Main Gate", case=False, na=False)
        ]

    if "parking" in question:
        results = results[
            results["location"].str.contains("Parking", case=False, na=False)
        ]

    if "garage" in question:
        results = results[
            results["location"].str.contains("Garage", case=False, na=False)
        ]

    # Filter by priority
    if "medium" in question:
        results = results[results["priority"].str.lower() == "medium"]

    if "low" in question:
        results = results[results["priority"].str.lower() == "low"]

    # Display results
    if results.empty:
        print("\nNo matching events found.")

    else:
        print("\n===== MATCHING EVENTS =====")
        print(results.to_string(index=False))
        print("\nTotal matching events:", len(results))