import csv
import random

OUTPUT_FILE = "ad_dataset.csv"
TOTAL_ROWS = 20000        # 👈 change to 10000, 30000, 50000
FRAUD_RATIO = 0.5         # 50% manipulative, 50% legit

def clamp(value, min_v, max_v):
    return max(min_v, min(value, max_v))

def generate_legitimate():
    trackers = clamp(int(random.gauss(2, 1)), 0, 5)
    dangerous_perms = clamp(int(random.gauss(1, 1)), 0, 3)
    background_services = clamp(int(random.gauss(1, 1)), 0, 3)

    return {
        "adware": 0,
        "trackers": trackers,
        "dangerous_permissions": dangerous_perms,
        "overlay_permission": 0,
        "background_services": background_services,
        "label": 0
    }

def generate_manipulative():
    trackers = clamp(int(random.gauss(12, 4)), 6, 25)
    dangerous_perms = clamp(int(random.gauss(6, 2)), 3, 12)
    background_services = clamp(int(random.gauss(5, 2)), 2, 10)

    return {
        "adware": 1,
        "trackers": trackers,
        "dangerous_permissions": dangerous_perms,
        "overlay_permission": random.choice([0, 1]),
        "background_services": background_services,
        "label": 1
    }

def main():
    fraud_count = int(TOTAL_ROWS * FRAUD_RATIO)
    legit_count = TOTAL_ROWS - fraud_count

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        fieldnames = [
            "adware",
            "trackers",
            "dangerous_permissions",
            "overlay_permission",
            "background_services",
            "label"
        ]

        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for _ in range(legit_count):
            writer.writerow(generate_legitimate())

        for _ in range(fraud_count):
            writer.writerow(generate_manipulative())

    print("✅ Large dataset created successfully!")
    print(f"📁 File: {OUTPUT_FILE}")
    print(f"📊 Rows: {TOTAL_ROWS}")
    print(f"⚖ Fraud Ratio: {FRAUD_RATIO}")

if __name__ == "__main__":
    main()
