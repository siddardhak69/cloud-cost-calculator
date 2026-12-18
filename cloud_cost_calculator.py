from decimal import Decimal, InvalidOperation


def get_input(message, whole_number=False):
    while True:
        try:
            value = Decimal(input(message))

            if not value.is_finite() or value < 0:
                raise ValueError

            if whole_number and value != int(value):
                raise ValueError

            return value

        except (InvalidOperation, ValueError):
            print("Please enter a valid non-negative number.")


def calculate_cost(servers, hours, storage, transfer):
    rates = {
        "Compute": Decimal("0.05"),
        "Storage": Decimal("0.023"),
        "Data Transfer": Decimal("0.09")
    }

    costs = {
        "Compute": servers * hours * rates["Compute"],
        "Storage": storage * rates["Storage"],
        "Data Transfer": transfer * rates["Data Transfer"]
    }

    return costs


def generate_report(costs, budget):
    monthly_cost = sum(costs.values())
    annual_cost = monthly_cost * 12
    balance = budget - monthly_cost

    print("\n" + "=" * 45)
    print("          CLOUD COST REPORT")
    print("=" * 45)

    for service, cost in costs.items():
        print(f"{service:<25} ${cost:,.2f}")

    print("-" * 45)
    print(f"Monthly Cost:            ${monthly_cost:,.2f}")
    print(f"Annual Cost:             ${annual_cost:,.2f}")
    print(f"Monthly Budget:          ${budget:,.2f}")
    print("-" * 45)

    if balance > 0:
        print("Status: Within Budget")
        print(f"Remaining Budget: ${balance:,.2f}")
    elif balance == 0:
        print("Status: Budget Fully Used")
    else:
        print("Status: Budget Exceeded")
        print(f"Excess Cost: ${abs(balance):,.2f}")

    if monthly_cost > 0:
        highest = max(costs, key=costs.get)

        print(f"\nHighest Cost Service: {highest}")
        print("\nCost Distribution")

        for service, cost in costs.items():
            percentage = cost / monthly_cost * 100
            print(f"{service}: {percentage:.2f}%")

    print("=" * 45)


def main():
    print("=" * 45)
    print("        CLOUD COST CALCULATOR")
    print("=" * 45)
    print("Estimated costs using sample USD rates.")

    while True:
        servers = get_input("Number of servers: ", True)
        hours = get_input("Monthly hours per server: ")
        storage = get_input("Average storage in GB: ")
        transfer = get_input("Monthly data transfer in GB: ")
        budget = get_input("Monthly budget in USD: ")

        costs = calculate_cost(
            servers, hours, storage, transfer
        )

        generate_report(costs, budget)

        choice = input("\nCalculate again? (yes/no): ")

        if choice.lower().strip() not in ("yes", "y"):
            print("Thank you for using Cloud Cost Calculator!")
            break


if __name__ == "__main__":
    main()
