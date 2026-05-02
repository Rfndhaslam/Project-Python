import random
import matplotlib.pyplot as plt

random.seed(42)

# Inisialisasi populasi awal
def generate_initial_population(population_size, num_locations):
    population = []
    for _ in range(population_size):
        chromosome = random.sample(range(num_locations), num_locations)
        population.append(chromosome)
    return population

# Menghitung fitness untuk setiap kromosom
def calculate_fitness(chromosome, distance_matrix):
    total_distance = 0
    for i in range(len(chromosome) - 1):
        total_distance += distance_matrix[chromosome[i]][chromosome[i + 1]]
    total_distance += distance_matrix[chromosome[-1]][chromosome[0]]  # Kembali ke titik awal
    return 1 / total_distance  # Semakin kecil jarak, semakin baik fitness

# Seleksi orangtua menggunakan turnamen
def tournament_selection(population, fitness_values, tournament_size):
    selected_parents = []
    for _ in range(len(population)):
        tournament_indices = random.sample(range(len(population)), tournament_size)
        tournament_fitness = [fitness_values[i] for i in tournament_indices]
        selected_parents.append(population[tournament_indices[tournament_fitness.index(max(tournament_fitness))]])
    return selected_parents

# Crossover menggunakan metode Order Crossover (OX)
def crossover(parent1, parent2):
    start, end = sorted(random.sample(range(len(parent1)), 2))
    child = [-1] * len(parent1)
    child[start:end + 1] = parent1[start:end + 1]
    remaining_values = [value for value in parent2 if value not in child]
    remaining_index = 0
    for i in range(len(parent2)):
        if child[i] == -1:
            child[i] = remaining_values[remaining_index]
            remaining_index += 1
    return child

# Mutasi dengan menukar dua titik
def mutate(child):
    idx1, idx2 = random.sample(range(len(child)), 2)
    child[idx1], child[idx2] = child[idx2], child[idx1]
    return child

# Algoritma genetika
def genetic_algorithm(num_locations, distance_matrix, population_size=4, generations=10, tournament_size=4, crossover_prob=0.5, mutation_prob=0.2):
    population = generate_initial_population(population_size, num_locations)
    for generation in range(generations):
        fitness_values = [calculate_fitness(chromosome, distance_matrix) for chromosome in population]

        # Seleksi orangtua
        parents = tournament_selection(population, fitness_values, tournament_size)

        # Crossover
        children = []
        for i in range(0, len(parents), 2):
            if i + 1 < len(parents):  # Periksa apakah ada cukup orangtua
                if random.random() < crossover_prob:
                    child1 = crossover(parents[i], parents[i + 1])
                    child2 = crossover(parents[i + 1], parents[i])
                    children.extend([child1, child2])
                else:
                    children.extend([parents[i], parents[i + 1]])
            else:
                children.append(parents[i])  # Tambahkan orangtua ke dalam populasi jika tidak ada pasangan

        # Mutasi
        for i in range(len(children)):
            if random.random() < mutation_prob:
                children[i] = mutate(children[i])

        population = children

    best_chromosome = max(population, key=lambda x: calculate_fitness(x, distance_matrix))
    best_fitness = calculate_fitness(best_chromosome, distance_matrix)
    return best_chromosome, best_fitness

def print_route_details(route, initial_route, distance_matrix):
    initial_distance = 0
    final_distance = 0

    for i in range(len(initial_route) - 1):
        initial_distance += distance_matrix[initial_route[i]][initial_route[i + 1]]
    initial_distance += distance_matrix[initial_route[-1]][initial_route[0]]  # Kembali ke titik awal

    for i in range(len(route) - 1):
        final_distance += distance_matrix[route[i]][route[i + 1]]
    final_distance += distance_matrix[route[-1]][route[0]]  # Kembali ke titik awal

    print("Initial Distance:", initial_distance)
    print("Final Distance:", final_distance)


def plot_route(route, distance_matrix):
    x = [distance_matrix[i][0] for i in route]
    y = [distance_matrix[i][1] for i in route]
 
    # Tambahkan titik awal ke akhir untuk membentuk siklus
    x.append(x[0])
    y.append(y[0])

    plt.plot(x, y, marker='o')
    plt.title('Optimized Route')
    plt.xlabel('X Coordinate')
    plt.ylabel('Y Coordinate')
    plt.show()

print("\n=== Optimasi Rute Pengiriman Barang Menggunakan Algoritma Genetika ===\n")
num_locations = int(input("Masukkan jumlah lokasi: "))
distance_matrix = []

print("Masukkan matriks jarak:")
for i in range(1, num_locations + 1):
    row = list(map(int, input(f"Masukkan jarak dari lokasi {i} ke lokasi lainnya (pisahkan dengan spasi): ").split()))
    distance_matrix.append(row)

best_route, best_fitness = genetic_algorithm(num_locations, distance_matrix)
initial_route = generate_initial_population(1, num_locations)[0]

print("\n=== Hasil Perhitungan ===\n")
print("Best Route:", [location + 1 for location in best_route])
print("Best Fitness:", best_fitness)
print("\n=== Jarak Awal dan Akhir ===\n")
print_route_details(best_route, initial_route, distance_matrix)

plot_route(best_route, distance_matrix)