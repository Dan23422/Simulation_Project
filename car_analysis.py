
from car_model import CarDealer, theoretical_mean
import matplotlib.pyplot as plt

DAYS = 10
PROFIT = 10000
HOLDING_COST = 1000
ORDER_COST = 20000
DEMAND_SEED = 42
LEAD_SEED = 7


def average(values):
    return sum(values) / len(values) if values else 0


def run_analysis(n=3):
    dealer = CarDealer(
        review_period=n,
        demand_seed=DEMAND_SEED,
        lead_seed=LEAD_SEED
    )

    records = dealer.run(DAYS)

    avg_showroom = average([
        r["end_showroom"] for r in records
    ])

    avg_inventory = average([
        r["end_inventory"] for r in records
    ])

    shortage_days = sum(
        1 for r in records if r["lost"] > 0
    )

    total_sold = sum(r["sold"] for r in records)
    total_lost = sum(r["lost"] for r in records)

    sales_profit = total_sold * PROFIT

    holding_cost = sum(
        r["end_showroom"] + r["end_inventory"]
        for r in records
    ) * HOLDING_COST

    later_orders = sum(
        1 for r in records if r["order_quantity"] > 0
    )

    total_order_cost = (later_orders + 1) * ORDER_COST

    net_profit = (
        sales_profit - holding_cost - total_order_cost
    )

    experimental_demand = average([
        r["demand"] for r in records
    ])

    theoretical_demand = theoretical_mean(
        dealer.demand_table
    )

    lead_times = [
        r["lead_time"]
        for r in records
        if r["lead_time"] is not None
    ]

    experimental_lead = average(lead_times)

    theoretical_lead = theoretical_mean(
        dealer.lead_table
    )

    return {
        "showroom": avg_showroom,
        "inventory": avg_inventory,
        "shortage_days": shortage_days,
        "total_sold": total_sold,
        "total_lost": total_lost,
        "sales_profit": sales_profit,
        "holding_cost": holding_cost,
        "order_cost": total_order_cost,
        "net_profit": net_profit,
        "average_profit": net_profit / DAYS,
        "experimental_demand": experimental_demand,
        "theoretical_demand": theoretical_demand,
        "experimental_lead": experimental_lead,
        "theoretical_lead": theoretical_lead
    }


def compare_review_periods():
    results = {}

    for n in range(1, 7):
        data = run_analysis(n)
        results[n] = data["average_profit"]

    best_n = max(results, key=results.get)

    return results, best_n


def print_results(data, comparison, best_n):
    print("\nCAR DEALER ANALYSIS")
    print("=" * 40)

    print(f"Average showroom: {data['showroom']:.2f}")
    print(f"Average inventory: {data['inventory']:.2f}")
    print(f"Shortage days: {data['shortage_days']}")
    print(f"Total cars sold: {data['total_sold']}")
    print(f"Total lost demand: {data['total_lost']}")

    print("\nPROFIT")
    print(f"Sales profit: {data['sales_profit']:.2f} LE")
    print(f"Holding cost: {data['holding_cost']:.2f} LE")
    print(f"Order cost: {data['order_cost']:.2f} LE")
    print(f"Net profit: {data['net_profit']:.2f} LE")
    print(f"Average daily profit: {data['average_profit']:.2f} LE")

    print("\nDEMAND")
    print(f"Theoretical: {data['theoretical_demand']:.2f}")
    print(f"Experimental: {data['experimental_demand']:.2f}")

    print("\nLEAD TIME")
    print(f"Theoretical: {data['theoretical_lead']:.2f}")
    print(f"Experimental: {data['experimental_lead']:.2f}")

    print("\nREVIEW PERIOD COMPARISON")

    for n, profit in comparison.items():
        print(f"N = {n}: {profit:.2f} LE")

    print(f"\nBest review period: N = {best_n}")
    print("=" * 40)


def draw_graphs(data, comparison):
    labels = ["Demand", "Lead Time"]

    theoretical = [
        data["theoretical_demand"],
        data["theoretical_lead"]
    ]

    experimental = [
        data["experimental_demand"],
        data["experimental_lead"]
    ]

    x = range(len(labels))
    width = 0.35

    plt.figure(figsize=(8, 5))
    plt.bar(
        [i - width / 2 for i in x],
        theoretical,
        width,
        label="Theoretical"
    )
    plt.bar(
        [i + width / 2 for i in x],
        experimental,
        width,
        label="Experimental"
    )
    plt.xticks(list(x), labels)
    plt.ylabel("Average")
    plt.title("Theoretical vs Experimental")
    plt.legend()
    plt.tight_layout()
    plt.savefig("car_averages.png")
    plt.show()

    plt.figure(figsize=(8, 5))
    plt.plot(
        list(comparison.keys()),
        list(comparison.values()),
        marker="o"
    )
    plt.xlabel("Review Period (N)")
    plt.ylabel("Average Daily Net Profit (LE)")
    plt.title("Review Period vs Net Profit")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("car_review_period.png")
    plt.show()


if __name__ == "__main__":
    data = run_analysis(3)
    comparison, best_n = compare_review_periods()

    print_results(data, comparison, best_n)
    draw_graphs(data, comparison)
