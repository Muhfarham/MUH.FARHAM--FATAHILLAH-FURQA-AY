# Jumlah item
n = 10

# Kapasitas knapsack (kendaraan)
M = 30

# Berat masing-masing paket
w = [5, 7, 4, 9, 6, 8, 3, 10, 5, 6]

# Nilai masing-masing paket
p = [60, 75, 50, 90, 65, 80, 45, 95, 55, 70]

max_value = 0
best_solution = [0] * n

def knapsack(i, current_weight, current_value, solution):
    global max_value, best_solution

    # Jika berat melebihi kapasitas, hentikan cabang (pruning)
    if current_weight > M:
        return

    # Jika semua item sudah diproses
    if i == n:
        if current_value > max_value:
            max_value = current_value
            best_solution = solution.copy()
        return

    # 1️ Cabang: ambil item ke-i
    solution[i] = 1
    knapsack(
        i + 1,
        current_weight + w[i],
        current_value + p[i],
        solution
    )

    # 2️ Cabang: tidak ambil item ke-i
    solution[i] = 0
    knapsack(
        i + 1,
        current_weight,
        current_value,
        solution
    )
    
solution = [0] * n
knapsack(0, 0, 0, solution)


print("Nilai maksimum:", max_value)
print("Paket yang dipilih:")

total_weight = 0
for i in range(n):
    if best_solution[i] == 1:
        print(f"Paket {chr(65+i)} | Berat = {w[i]} | Nilai = {p[i]}")
        total_weight += w[i]

print("Total berat:", total_weight)