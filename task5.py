print("=== AI Traffic Prediction System ===")

vehicles = int(input("Enter number of vehicles: "))

if vehicles >= 100:

    print("Traffic Level: HIGH 🚗🚗🚗")

    print("AI Suggestion: Use alternative route")

elif vehicles >= 50:

    print("Traffic Level: MEDIUM 🚗🚗")

    print("AI Suggestion: Slow traffic ahead")

else:

    print("Traffic Level: LOW 🚗")

    print("AI Suggestion: Road is clear")

print("\nPrediction Completed Successfully!")
