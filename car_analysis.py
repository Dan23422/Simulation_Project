
from car_model import CarDealer, theoretical_mean
import matplotlib.pyplot as plt

DAYS = 10

PROFIT = 10000
HOLDING_COST = 1000
ORDER_COST = 20000

DEMAND_SEED = 42
LEAD_SEED = 7

INITIAL_ORDER_LEAD_TIME = 2


def average(values):
    return sum(values) / len(values) if values else 0


def run_analysis(n=3):

    dealer = CarDealer(
        review_period=n,
        demand_seed=DEMAND_SEED,
        lead_seed=LEAD_SEED
    )

    records = dealer.run(DAYS)

    # Average ending showroom and inventory
    avg_showroom = average([
        r["end_showroom"] for r in records
    ])

    avg_inventory = average([
        r["end_inventory"] for r in records
    ])

    # Number of days with shortage
    shortage_days = sum(
        1 for r in records if r["lost"] > 0
    )

    # Total cars sold and lost demand
    total_sold = sum(r["sold"] for r in records)
    total_lost = sum(r["lost"] for r in records)

    # Profit from selling cars
    sales_profit = total_sold * PROFIT

    # Holding cost based on ending cars each day
    holding_cost = sum(
        r["end_showroom"] + r["end_inventory"]
        for r in records
    ) * HOLDING_COST

    # Count new orders placed during the simulation
    later_orders = sum(
        1 for r in records if r["order_quantity"] > 0
    )

    # Include the initial order of 5 cars
    total_orders = later_orders + 1
    total_order_cost = total_orders * ORDER_COST

    # Net profit
    net_profit = (
        sales_profit - holding_cost - total_order_cost
    )

    average_profit = net_profit / DAYS

    # Experimental and theoretical demand
    experimental_demand = average([
        r["demand"] for r in records
    ])

    theoretical_demand = theoretical_mean(
        dealer.demand_table
    )

    # Include the initial order lead time (2 days)
    lead_times = [INITIAL_ORDER_LEAD_TIME]

    for r in records:
        if r["lead_time"] is not None:
            lead_times.append(r["lead_time"])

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
        "total_orders": total_orders,
        "order_cost": total_order_cost,
        "net_profit": net_profit,
        "average_profit": average_profit,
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
    print("=" * 45)

    print("\nINVENTORY RESULTS")
    print(f"Average showroom: {data['showroom']:.2f}")
    print(f"Average inventory: {data['inventory']:.2f}")
    print(f"Shortage days: {data['shortage_days']}")
    print(f"Total cars sold: {data['total_sold']}")
    print(f"Total lost demand: {data['total_lost']}")

    print("\nPROFIT RESULTS")
    print(f"Sales profit: {data['sales_profit']:.2f} LE")
    print(f"Holding cost: {data['holding_cost']:.2f} LE")
    print(f"Number of orders: {data['total_orders']}")
    print(f"Order cost: {data['order_cost']:.2f} LE")
    print(f"Net profit: {data['net_profit']:.2f} LE")
    print(f"Average daily profit: {data['average_profit']:.2f} LE")

    print("\nDEMAND COMPARISON")
    print(f"Theoretical demand: {data['theoretical_demand']:.2f}")
    print(f"Experimental demand: {data['experimental_demand']:.2f}")

    print("\nLEAD TIME COMPARISON")
    print(f"Theoretical lead time: {data['theoretical_lead']:.2f}")
    print(f"Experimental lead time: {data['experimental_lead']:.2f}")

    print("\nREVIEW PERIOD COMPARISON")

    for n, profit in comparison.items():
        print(f"N = {n}: {profit:.2f} LE")

    print(f"\nBest review period: N = {best_n}")
    print("=" * 45)


def draw_comparison_graph(title, theoretical, experimental, filename):

    labels = ["Theoretical", "Experimental"]
    values = [theoretical, experimental]

    plt.figure(figsize=(7, 5))
    plt.bar(labels, values)

    plt.ylabel("Average")
    plt.title(title)

    plt.tight_layout()
    plt.savefig(filename)
    plt.show()


def draw_graphs(data, comparison):

    # Graph 1: Demand comparison
    draw_comparison_graph(
        "Theoretical vs Experimental Demand",
        data["theoretical_demand"],
        data["experimental_demand"],
        "car_demand.png"
    )

    # Graph 2: Lead time comparison
    draw_comparison_graph(
        "Theoretical vs Experimental Lead Time",
        data["theoretical_lead"],
        data["experimental_lead"],
        "car_lead_time.png"
    )

    # Graph 3: Review period vs average daily profit
    plt.figure(figsize=(8, 5))

    plt.plot(
        list(comparison.keys()),
        list(comparison.values()),
        marker="o"
    )

    plt.xlabel("Review Period (N)")
    plt.ylabel("Average Daily Net Profit (LE)")
    plt.title("Review Period vs Net Profit")
    plt.xticks(range(1, 7))
    plt.grid(True)

    plt.tight_layout()
    plt.savefig("car_review_period.png")
    plt.show()


if __name__ == "__main__":

    data = run_analysis(3)

    comparison, best_n = compare_review_periods()

    print_results(data, comparison, best_n)

    draw_graphs(data, comparison)
