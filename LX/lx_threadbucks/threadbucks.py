"""We only serve coffee."""

import threading
from collections import deque


class ThreadBucks:
    """ThreadBucks class."""

    def __init__(self, barista_count, cup_limit, work_time):
        """
        Set up.

        Add order queue, locks for coffee machine and cash register, semaphore for cups (cup_limit), event variable to
        signal end of workday, threads for baristas, tracking variables for completed -, submitted orders, and washes.
        """
        self.order_queue: deque = deque()

        self.coffee_machine: threading.Lock = threading.Lock()
        self.cash_register: threading.Lock = threading.Lock()

        self.cup_limit: threading.Semaphore = threading.Semaphore(cup_limit)

        self.end: threading.Event = threading.Event()

        self.baristas: list[threading.Thread] = [
            threading.Thread(target=self.barista_work(), name=f"Barista-{i + 1}")
            for i in range(barista_count)
        ]

        self.completed: dict[str, list] = {
            f"Barista-{i + 1}": [] for i in range(barista_count)
        }
        self.submitted: int = 0
        self.washes: int = 0

        self.tingimused: threading.Condition = threading.Condition(
            lock=self.cash_register
        )

        self.barista_stats: list = []

    def add_order(self, order_number):
        """
        Add a new order to the queue.

        Ensures only one thread accesses the cash register at a time. Also notifies waiting baristas that a new order
        is available (Condition method notify()).
        """
        self.cash_register.acquire()
        self.order_queue.append(order_number)
        self.tingimused.notify()
        self.submitted += 1

    def generate_customers(self):
        """
        Continuously generates new orders until the work_time has passed.

        Calls add_order() for each new order. When the work_time is over, sets the day_over event and notifies
        waiting baristas.
        """
        pass

    def wash_cups(self):
        """
        Simulate washing all cups.

        Releases all cups back into the Semaphore so baristas can use them again. Increments the total wash count.
        """
        self.cup_limit.release()
        self.washes += 1

    def barista_work(self):
        """
        Barista works.

        Continuously: Waits for an order if none are available (Condition.wait()). Stops if the workday is over and no orders remain.
        Picks an order from the queue. Acquires the coffee machine lock to make coffee. Checks if a cup is available
        (cups.acquire()); if not, washes cups first. Updates completed
        orders and barista stats.
        """
        pass

    def open_shop(self):
        """
        Start the simulation.

        Launches all barista threads and the customer thread. The customer thread generates orders until work_time has
        passed, then sets day_over. After customers finish, wakes up waiting baristas (Condition.notify_all()).
        Waits for all threads to finish (join()). Returns: total submitted and completed orders, barista-wise orders,
        total washes.
        """
        pass


if __name__ == "__main__":
    """Testing return method"""

    shop2 = ThreadBucks(barista_count=1, cup_limit=1000, work_time=1)
    stats2 = shop2.open_shop()
    print(len(str(stats2["completed_orders"])))  # 5
    print()

    shop3 = ThreadBucks(barista_count=1, cup_limit=19, work_time=0.1)
    stats3 = shop3.open_shop()
    print(stats3["baristas_orders"].keys())  # dict_keys(['Barista-1'])
    print()

    shop4 = ThreadBucks(barista_count=1, cup_limit=1000, work_time=1)
    stats4 = shop4.open_shop()
    print(stats4["total_cleanings"] < 100)  # True
