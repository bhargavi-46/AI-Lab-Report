import random
import math
import matplotlib.pyplot as plt

def calculate_total_distance(tour, cities):
    """Calculates the total distance of a given tour."""
    total_distance = 0
    num_cities = len(tour)
    for i in range(num_cities):
        from_city = tour[i]
        to_city = tour[(i + 1) % num_cities]
        dist = math.sqrt((cities[from_city][0] - cities[to_city][0])**2 + 
                         (cities[from_city][1] - cities[to_city][1])**2)
        total_distance += dist
    return total_distance

def simulated_annealing(cities):
    """Solves the TSP using Simulated Annealing."""
    num_cities = len(cities)
    
    # Parameters
    initial_temp = 10000.0
    cooling_rate = 0.9995
    num_iterations = 100000

    # Initial solution
    current_tour = list(range(num_cities))
    random.shuffle(current_tour)
    current_distance = calculate_total_distance(current_tour, cities)

    best_tour = current_tour[:]
    best_distance = current_distance
    
    temp = initial_temp

    for i in range(num_iterations):
        # Generate a neighbor tour by swapping two cities
        new_tour = current_tour[:]
        i, j = random.sample(range(num_cities), 2)
        new_tour[i], new_tour[j] = new_tour[j], new_tour[i]
        
        new_distance = calculate_total_distance(new_tour, cities)
        
        # Acceptance probability
        if new_distance < current_distance or \
           math.exp((current_distance - new_distance) / temp) > random.random():
            current_tour = new_tour[:]
            current_distance = new_distance
            
        # Update the best solution found so far
        if current_distance < best_distance:
            best_tour = current_tour[:]
            best_distance = current_distance
            
        # Cool down
        temp *= cooling_rate
        
    return best_tour, best_distance

def plot_tour(tour, cities, title):
    """Plots the tour."""
    x = [cities[i][0] for i in tour] + [cities[tour[0]][0]]
    y = [cities[i][1] for i in tour] + [cities[tour[0]][1]]
    plt.plot(x, y, 'o-')
    plt.title(title)
    plt.xlabel("X Coordinate")
    plt.ylabel("Y Coordinate")
    for i, city in enumerate(cities):
        plt.text(city[0], city[1], str(i))
    plt.show()

# --- Main Execution ---
if __name__ == "__main__":
    # 20 important tourist locations in Rajasthan (represented by coordinates)
    rajasthan_cities = {
        i: (random.uniform(0, 100), random.uniform(0, 100)) for i in range(20)
    }

    # Solve TSP
    best_tour_indices, best_distance_val = simulated_annealing(rajasthan_cities)
    
    print(f"Best tour found: {best_tour_indices}")
    print(f"Total distance: {best_distance_val:.2f}")

    # Plot the best tour
    plot_tour(best_tour_indices, rajasthan_cities, "Optimal Tour of Rajasthan")