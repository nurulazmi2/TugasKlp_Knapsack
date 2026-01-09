def knapsack_01(items, capacity):
    n = len(items)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Dynamic Programming
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if items[i-1]["Berat (kg)"] <= w:
                dp[i][w] = max(
                    dp[i-1][w],
                    dp[i-1][w - items[i-1]["Berat (kg)"]] + items[i-1]["Keuntungan (Profit)"]
                )
            else:
                dp[i][w] = dp[i-1][w]

    # Backtracking
    w = capacity
    selected_items = []
    total_weight = 0
    total_profit = 0

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selected_items.append(items[i-1])
            total_weight += items[i-1]["Berat (kg)"]
            total_profit += items[i-1]["Keuntungan (Profit)"]
            w -= items[i-1]["Berat (kg)"]

    return selected_items[::-1], total_weight, total_profit


# ================== DATA ITEM ==================
items = [
    {"Nama Item": "Tenda", "Berat (kg)": 3, "Keuntungan (Profit)": 70},
    {"Nama Item": "Jaket Gunung", "Berat (kg)": 2, "Keuntungan (Profit)": 50},
    {"Nama Item": "Sleeping Bag", "Berat (kg)": 4, "Keuntungan (Profit)": 60},
    {"Nama Item": "Kompor Portabel", "Berat (kg)": 4, "Keuntungan (Profit)": 30},
    {"Nama Item": "Tabung Gas", "Berat (kg)": 5, "Keuntungan (Profit)": 40},
    {"Nama Item": "Alat Navigasi", "Berat (kg)": 1, "Keuntungan (Profit)": 65},
    {"Nama Item": "P3K", "Berat (kg)": 2, "Keuntungan (Profit)": 75},
    {"Nama Item": "Alat Makan", "Berat (kg)": 4, "Keuntungan (Profit)": 20},
    {"Nama Item": "Alat Dokumentasi", "Berat (kg)": 6, "Keuntungan (Profit)": 35},
    {"Nama Item": "Makanan", "Berat (kg)": 3, "Keuntungan (Profit)": 85}
]

capacity = 15

# ================== OUTPUT ==================
selected_items, total_weight, total_profit = knapsack_01(items, capacity)

print("Item Terpilih:")
for item in selected_items:
    print(f"- {item['Nama Item']} | Berat: {item['Berat (kg)']} kg | Profit: {item['Keuntungan (Profit)']}")

print("\nTotal Berat:", total_weight, "kg")
print("Total Keuntungan (Profit):", total_profit)