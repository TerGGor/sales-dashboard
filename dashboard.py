import os
import pandas as pd
import matplotlib.pyplot as plt


# Base folders
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
os.makedirs(REPORTS_DIR, exist_ok=True)


def load_sales_data():
    """
    Load sales from three CSV files and return one DataFrame.
    """

    files = [
        ("sales_website.csv", "website"),
        ("sales_amazon.csv", "amazon"),
        ("sales_instagram.csv", "instagram"),
    ]

    frames = []

    for filename, source in files:
        path = os.path.join(DATA_DIR, filename)

        # Read CSV into DataFrame
        df = pd.read_csv(path)

        # Add source column
        df["source"] = source

        frames.append(df)

    # Combine all data
    all_sales = pd.concat(frames, ignore_index=True)

    # Convert types
    all_sales["date"] = pd.to_datetime(all_sales["date"])

    # Force numeric types for quantity and price
    all_sales["quantity"] = pd.to_numeric(all_sales["quantity"], errors="coerce")
    all_sales["price"] = pd.to_numeric(all_sales["price"], errors="coerce")

    # Add revenue column
    all_sales["revenue"] = all_sales["quantity"] * all_sales["price"]

    return all_sales 

    """
    Load sales from three CSV files and return one DataFrame.
    """

    files = [
        ("sales_website.csv", "website"),
        ("sales_amazon.csv", "amazon"),
        ("sales_instagram.csv", "instagram"),
    ]

    frames = []

    for filename, source in files:
        path = os.path.join(DATA_DIR, filename)

        # Read CSV into DataFrame
        df = pd.read_csv(path)

        # Add source column
        df["source"] = source

        frames.append(df)

    # Combine all data
    all_sales = pd.concat(frames, ignore_index=True)

    # Convert date to datetime
    all_sales["date"] = pd.to_datetime(all_sales["date"])

    # Add revenue column
    all_sales["revenue"] = all_sales["quantity"] * all_sales["price"]

    return all_sales


def calculate_kpis(df: pd.DataFrame) -> dict:
    """
    Calculate main KPIs (metrics) from sales DataFrame.
    """

    total_revenue = df["revenue"].sum()

    revenue_by_source = df.groupby("source")["revenue"].sum()

    revenue_by_date = df.groupby("date")["revenue"].sum()

    top_products = (
        df.groupby("product")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    return {
        "total_revenue": total_revenue,
        "revenue_by_source": revenue_by_source,
        "revenue_by_date": revenue_by_date,
        "top_products": top_products,
    }


def plot_revenue_by_date(revenue_by_date: pd.Series, output_path: str) -> None:
    """
    Plot line chart: revenue by date and save to PNG.
    """

    plt.figure(figsize=(8, 4))

    # Sort by date for correct line order
    revenue_by_date.sort_index().plot(kind="line", marker="o")

    plt.title("Revenue by Date")
    plt.xlabel("Date")
    plt.ylabel("Revenue")

    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()

def plot_top_products(top_products: pd.Series, output_path: str) -> None:
    """
    Plot bar chart: top products by revenue and save to PNG.
    """

    plt.figure(figsize=(6, 4))

    top_products.plot(kind="bar")

    plt.title("Top Products by Revenue")
    plt.xlabel("Product")
    plt.ylabel("Revenue")

    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()

def plot_revenue_by_source(revenue_by_source: pd.Series, output_path: str) -> None:
    """
    Plot bar chart: revenue by source and save to PNG.
    """

    plt.figure(figsize=(6, 4))

    revenue_by_source.plot(kind="bar")

    plt.title("Revenue by Source")
    plt.xlabel("Source")
    plt.ylabel("Revenue")

    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def main():
    # 1. Load data
    df = load_sales_data()

    # 2. Calculate KPIs
    metrics = calculate_kpis(df)

    # 3. Print KPIs to console
    print("=== KPIs ===")
    print(f"Total revenue: {metrics['total_revenue']}\n")

    print("Revenue by source:")
    print(metrics["revenue_by_source"])
    print()

    print("Top products:")
    print(metrics["top_products"])
    print()

    # 4. Generate charts
    line_chart_path = os.path.join(REPORTS_DIR, "revenue_by_date.png")
    bar_chart_path = os.path.join(REPORTS_DIR, "revenue_by_source.png")
    products_chart_path = os.path.join(REPORTS_DIR, "top_products.png")

    plot_revenue_by_date(metrics["revenue_by_date"], line_chart_path)
    plot_revenue_by_source(metrics["revenue_by_source"], bar_chart_path)
    plot_top_products(metrics["top_products"], products_chart_path)

    print("Charts saved:")
    print(" -", line_chart_path)
    print(" -", bar_chart_path)
    print(" -", products_chart_path)


if __name__ == "__main__":
    main()