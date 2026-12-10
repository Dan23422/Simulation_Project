
from car_model import CarDealer, theoretical_mean


# Project Parameters
SIMULATION_DAYS = 10

PROFIT_PER_CAR = 10000
HOLDING_COST_PER_CAR = 1000
ORDER_COST = 20000

DEMAND_SEED = 42
LEAD_SEED = 7


def calculate_average(values):

    if len(values) == 0:
        return 0

    return sum(values) / len(values)


def analyze_results(records, dealer):

    # 1. Average Ending Showroom Units
    showroom_values = [
        record["end_showroom"] for record in records
    ]

    average_showroom = calculate_average(showroom_values)

    # 2. Average Ending Inventory Units
    inventory_values = [
        record["end_inventory"] for record in records
    ]

    average_inventory = calculate_average(inventory_values)

    # 3. Number of Shortage Days
    shortage_days = sum(
        1 for record in records if record["lost"] > 0
    )

    # 4. Average Net Profit
    daily_profits = []

    for record in records:

        revenue = record["sold"] * PROFIT_PER_CAR

        holding_cost = (
            record["end_showroom"] + record["end_inventory"]
        ) * HOLDING_COST_PER_CAR

        ordering_cost = (
            ORDER_COST if record["order_quantity"] > 0 else 0
        )

        net_profit = revenue - holding_cost - ordering_cost

        daily_profits.append(net_profit)

    average_profit = calculate_average(daily_profits)

    # 5. Experimental Average Demand
    experimental_demand = calculate_average([
        record["demand"] for record in records
    ])

    theoretical_demand = theoretical_mean(dealer.demand_table)

    # 6. Experimental Average Lead Time
    actual_lead_times = [
        record["lead_time"]
        for record in records
        if record["lead_time"] is not None
    ]

    experimental_lead = calculate_average(actual_lead_times)

    theoretical_lead = theoretical_mean(dealer.lead_table)

    return {
        "average_showroom": average_showroom,
        "average_inventory": average_inventory,
        "shortage_days": shortage_days,
        "average_profit": average_profit,
        "theoretical_demand": theoretical_demand,
        "experimental_demand": experimental_demand,
        "theoretical_lead": theoretical_lead,
        "experimental_lead": experimental_lead
    }


def run_analysis(review_period=3):

    dealer = CarDealer(
        review_period=review_period,
        demand_seed=DEMAND_SEED,
        lead_seed=LEAD_SEED
    )

    records = dealer.run(SIMULATION_DAYS)

    results = analyze_results(records, dealer)

    return results


def compare_review_periods():

    print("\nREVIEW PERIOD COMPARISON")
    print("-" * 65)

    print(
        f"{'N':<10}"
        f"{'Average Profit':<25}"
        f"{'Shortage Days':<20}"
    )

    best_n = None
    best_profit = float("-inf")

    for n in range(1, 7):

        results = run_analysis(n)

        profit = results["average_profit"]

        print(
            f"{n:<10}"
            f"{profit:<25.2f}"
            f"{results['shortage_days']:<20}"
        )

        if profit > best_profit:
            best_profit = profit
            best_n = n

    print("-" * 65)
    print("Best Review Period:", best_n)
    print("Highest Average Profit:", round(best_profit, 2))


def print_results(results):

    print("\nCAR DEALER ANALYSIS")
    print("=" * 50)

    print(
        "Average Ending Showroom Units:",
        round(results["average_showroom"], 2)
    )

    print(
        "Average Ending Inventory Units:",
        round(results["average_inventory"], 2)
    )

    print(
        "Number of Shortage Days:",
        results["shortage_days"]
    )

    print(
        "Average Net Profit:",
        round(results["average_profit"], 2),
        "LE"
    )

    print("\nDEMAND COMPARISON")

    print(
        "Theoretical Average Demand:",
        round(results["theoretical_demand"], 2)
    )

    print(
        "Experimental Average Demand:",
        round(results["experimental_demand"], 2)
    )

    print("\nLEAD TIME COMPARISON")

    print(
        "Theoretical Average Lead Time:",
        round(results["theoretical_lead"], 2)
    )

    print(
        "Experimental Average Lead Time:",
        round(results["experimental_lead"], 2)
    )


if __name__ == "__main__":

    results = run_analysis(review_period=3)

    print_results(results)

    compare_review_periods()
