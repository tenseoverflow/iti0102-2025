"""Graphs."""

from investor import exchange_money, get_currency_rates_from_file

if __name__ == "__main__":
    """Mhm."""
    usd_rates = get_currency_rates_from_file("article-report.csv")
    print(usd_rates)

    print(exchange_money(usd_rates[1]))

    # matplotlib.use("TkAgg")
