"""
Logistics Delivery Optimization
Algorithm: Priority-Based Sorting + Min-Heap Greedy Assignment
"""

import heapq
import json
import csv
import random
from dataclasses import dataclass, field, asdict
from typing import Optional


# ---------------------------------------------------------------------------
# Data Model
# ---------------------------------------------------------------------------

PRIORITY_MAP = {"High": 1, "Medium": 2, "Low": 3}
PRIORITY_LABEL = {1: "High", 2: "Medium", 3: "Low"}
PRIORITY_COLORS = {"High": "\033[91m", "Medium": "\033[93m", "Low": "\033[92m"}
RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"


@dataclass
class Delivery:
    location_id: str
    distance: float
    priority: str
    priority_value: int = field(init=False)

    def __post_init__(self):
        if self.priority not in PRIORITY_MAP:
            raise ValueError(f"Priority must be one of {list(PRIORITY_MAP.keys())}, got '{self.priority}'")
        self.priority_value = PRIORITY_MAP[self.priority]

    def to_dict(self):
        return {
            "location_id": self.location_id,
            "distance": self.distance,
            "priority": self.priority,
            "priority_value": self.priority_value,
        }


@dataclass
class Agent:
    name: str
    total_distance: float = 0.0
    deliveries: list = field(default_factory=list)

    # Min-heap comparison: agent with least total distance has highest priority
    def __lt__(self, other):
        return self.total_distance < other.total_distance

    def assign(self, delivery: Delivery):
        self.deliveries.append(delivery)
        self.total_distance += delivery.distance

    def summary(self):
        return {
            "agent": self.name,
            "total_distance_km": round(self.total_distance, 2),
            "num_deliveries": len(self.deliveries),
            "deliveries": [d.to_dict() for d in self.deliveries],
        }


# ---------------------------------------------------------------------------
# Core Algorithm
# ---------------------------------------------------------------------------

class DeliveryOptimizer:
    """
    Greedy min-heap delivery assignment.

    Steps:
      1. Load & validate deliveries
      2. Sort by (priority_value ASC, distance ASC)
      3. Push 3 agents onto a min-heap keyed by total_distance
      4. For each delivery: pop min-agent → assign → push back
    """

    def __init__(self, num_agents: int = 3):
        self.num_agents = num_agents
        self.deliveries: list[Delivery] = []
        self.agents: list[Agent] = []
        self.assignment_log: list[dict] = []
        self._sorted_deliveries: list[Delivery] = []

    # ------------------------------------------------------------------
    # Data Loading
    # ------------------------------------------------------------------

    def load_from_list(self, data: list[dict]):
        """Load deliveries from a list of dicts."""
        self.deliveries = []
        for i, row in enumerate(data):
            try:
                d = Delivery(
                    location_id=str(row.get("location_id", f"L-{i+1:02d}")),
                    distance=float(row["distance"]),
                    priority=str(row.get("priority", self._random_priority())),
                )
                self.deliveries.append(d)
            except (KeyError, ValueError) as e:
                print(f"  [WARN] Skipping row {i+1}: {e}")

    def load_from_json(self, filepath: str):
        with open(filepath, "r") as f:
            data = json.load(f)
        self.load_from_list(data)

    def load_from_csv(self, filepath: str):
        with open(filepath, newline="") as f:
            reader = csv.DictReader(f)
            self.load_from_list(list(reader))

    def load_sample_data(self):
        """Built-in sample dataset (15 deliveries)."""
        sample = [
            {"location_id": "L-01", "distance": 12, "priority": "High"},
            {"location_id": "L-02", "distance": 8,  "priority": "High"},
            {"location_id": "L-03", "distance": 22, "priority": "High"},
            {"location_id": "L-04", "distance": 5,  "priority": "High"},
            {"location_id": "L-05", "distance": 18, "priority": "High"},
            {"location_id": "L-06", "distance": 7,  "priority": "Medium"},
            {"location_id": "L-07", "distance": 15, "priority": "Medium"},
            {"location_id": "L-08", "distance": 25, "priority": "Medium"},
            {"location_id": "L-09", "distance": 11, "priority": "Medium"},
            {"location_id": "L-10", "distance": 20, "priority": "Medium"},
            {"location_id": "L-11", "distance": 3,  "priority": "Low"},
            {"location_id": "L-12", "distance": 14, "priority": "Low"},
            {"location_id": "L-13", "distance": 9,  "priority": "Low"},
            {"location_id": "L-14", "distance": 30, "priority": "Low"},
            {"location_id": "L-15", "distance": 6,  "priority": "Low"},
        ]
        self.load_from_list(sample)

    # ------------------------------------------------------------------
    # Step 1 & 2: Sort
    # ------------------------------------------------------------------

    def sort_deliveries(self) -> list[Delivery]:
        """
        Sort by (priority_value ASC, distance ASC).
        Lower priority_value = higher urgency (High=1, Medium=2, Low=3).
        Among equal priority, shorter distance first.
        Time: O(n log n)
        """
        self._sorted_deliveries = sorted(
            self.deliveries,
            key=lambda d: (d.priority_value, d.distance)
        )
        return self._sorted_deliveries

    # ------------------------------------------------------------------
    # Step 3 & 4: Min-Heap Assignment
    # ------------------------------------------------------------------

    def assign(self) -> list[Agent]:
        """
        Assign deliveries to agents using a min-heap.

        Heap invariant: agent with minimum total_distance is always at heap[0].
        Each iteration:
          - heappop  → O(log k)   get least-loaded agent
          - assign delivery       O(1)
          - heappush → O(log k)   restore heap
        Total: O(n log k)  where k = num_agents (3)
        """
        if not self._sorted_deliveries:
            self.sort_deliveries()

        agent_names = [chr(65 + i) for i in range(self.num_agents)]   # A, B, C, ...
        self.agents = [Agent(name=f"Agent {n}") for n in agent_names]
        self.assignment_log = []

        heap = list(self.agents)
        heapq.heapify(heap)

        for delivery in self._sorted_deliveries:
            # Pop agent with minimum total distance
            min_agent: Agent = heapq.heappop(heap)
            prev_total = min_agent.total_distance

            # Assign delivery
            min_agent.assign(delivery)

            # Log the step
            self.assignment_log.append({
                "delivery": delivery.to_dict(),
                "assigned_to": min_agent.name,
                "agent_prev_total_km": round(prev_total, 2),
                "agent_new_total_km": round(min_agent.total_distance, 2),
                "heap_state": {a.name: round(a.total_distance, 2) for a in heap + [min_agent]},
            })

            # Push agent back
            heapq.heappush(heap, min_agent)

        return self.agents

    # ------------------------------------------------------------------
    # Results & Reports
    # ------------------------------------------------------------------

    def get_results(self) -> dict:
        totals = [a.total_distance for a in self.agents]
        return {
            "total_deliveries": len(self.deliveries),
            "num_agents": self.num_agents,
            "agents": [a.summary() for a in self.agents],
            "statistics": {
                "max_distance_km": round(max(totals), 2),
                "min_distance_km": round(min(totals), 2),
                "imbalance_km": round(max(totals) - min(totals), 2),
                "average_km": round(sum(totals) / len(totals), 2),
                "total_km": round(sum(totals), 2),
            },
            "assignment_log": self.assignment_log,
        }

    def save_results_json(self, filepath: str = "results.json"):
        with open(filepath, "w") as f:
            json.dump(self.get_results(), f, indent=2)
        print(f"  Results saved → {filepath}")

    def save_results_csv(self, filepath: str = "results.csv"):
        rows = []
        for agent in self.agents:
            for d in agent.deliveries:
                rows.append({
                    "Agent": agent.name,
                    "Location ID": d.location_id,
                    "Distance (km)": d.distance,
                    "Priority": d.priority,
                })
        with open(filepath, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["Agent", "Location ID", "Distance (km)", "Priority"])
            writer.writeheader()
            writer.writerows(rows)
        print(f"  Results saved → {filepath}")

    # ------------------------------------------------------------------
    # CLI Pretty Print
    # ------------------------------------------------------------------

    def print_report(self):
        results = self.get_results()
        w = 70

        print(f"\n{BOLD}{CYAN}{'=' * w}{RESET}")
        print(f"{BOLD}{CYAN}  LOGISTICS DELIVERY OPTIMIZATION — RESULTS{RESET}")
        print(f"{BOLD}{CYAN}{'=' * w}{RESET}\n")

        print(f"{BOLD}  Sorted Delivery Queue{RESET}")
        print(f"  {'#':<4} {'Location':<10} {'Priority':<10} {'Distance':>10}")
        print(f"  {'-'*36}")
        for i, d in enumerate(self._sorted_deliveries, 1):
            color = PRIORITY_COLORS.get(d.priority, "")
            print(f"  {i:<4} {d.location_id:<10} {color}{d.priority:<10}{RESET} {d.distance:>8.1f} km")

        print(f"\n{BOLD}  Agent Assignment Results{RESET}")
        for agent in self.agents:
            s = agent.summary()
            color = [BLUE, MAGENTA, CYAN][self.agents.index(agent) % 3]
            print(f"\n  {color}{BOLD}{agent.name}{RESET}  —  {s['total_distance_km']} km  |  {s['num_deliveries']} deliveries")
            print(f"  {'Location':<10} {'Priority':<10} {'Distance':>10}")
            print(f"  {'-'*32}")
            for d in agent.deliveries:
                pcol = PRIORITY_COLORS.get(d.priority, "")
                print(f"  {d.location_id:<10} {pcol}{d.priority:<10}{RESET} {d.distance:>8.1f} km")

        stats = results["statistics"]
        print(f"\n{BOLD}{CYAN}{'─' * w}{RESET}")
        print(f"{BOLD}  Statistics{RESET}")
        print(f"  Total distance   : {stats['total_km']} km")
        print(f"  Average per agent: {stats['average_km']} km")
        print(f"  Max workload     : {stats['max_distance_km']} km")
        print(f"  Min workload     : {stats['min_distance_km']} km")
        print(f"  Imbalance        : {stats['imbalance_km']} km")
        print(f"{BOLD}{CYAN}{'=' * w}{RESET}\n")

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _random_priority() -> str:
        return random.choice(["High", "Medium", "Low"])


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def main():
    print(f"\n{BOLD}Logistics Delivery Optimizer{RESET}")
    print("Algorithm: Priority Sort + Min-Heap Greedy Assignment\n")

    optimizer = DeliveryOptimizer(num_agents=3)

    # Load data (swap for load_from_csv / load_from_json for real data)
    optimizer.load_sample_data()
    print(f"  Loaded {len(optimizer.deliveries)} deliveries.")

    # Sort
    optimizer.sort_deliveries()
    print(f"  Sorted by priority (High → Low) and distance (short → long).")

    # Assign
    optimizer.assign()
    print(f"  Assigned all deliveries via min-heap greedy algorithm.")

    # Report
    optimizer.print_report()

    # Save
    optimizer.save_results_json("results.json")
    optimizer.save_results_csv("results.csv")


if __name__ == "__main__":
    main()
