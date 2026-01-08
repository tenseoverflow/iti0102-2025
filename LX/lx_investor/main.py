"""Graphs."""

import matplotlib
from investor import get_currency_rates_from_file

if __name__ == "__main__":
    usd_rates = get_currency_rates_from_file("article-report.csv")
    print(usd_rates)

    matplotlib.use("TkAgg")
