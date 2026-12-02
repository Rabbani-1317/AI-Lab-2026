
import random
import math

# Calculate attacking queen pairs
def calculate_cost(state):
    cost = 0
    for i in range(8):
        for j in range(i + 1, 8):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                cost += 1
    return cost


# Generate neighbouring state
def generate_neighbor(state):
    new_state = state.copy()
    col = random.randint(0, 7)
    row = random.randint(0, 7)

    while row == new_state[col]:
        row = random.randint(0, 7)

    new_state[col] = row
    return new_state


# Display chess board
def display_board(state):
    for row in range(8):
        for col in range(8):
            if state[col] == row:
                print(" Q ", end="")
            else:
                print(" . ", end="")
        print()


# Simulated Annealing
def simulated_annealing():

    current_state = [0, 4, 7, 5, 2, 6, 0, 0]

    initial_cost = calculate_cost(current_state)
    temperature = 100
    cooling_rate = 0.95

    print("Initial State:", current_state)
    print("Initial Cost:", initial_cost)
    print("Initial Temp:", temperature)

    iteration = 1

    while True:

        current_cost = calculate_cost(current_state)

        if current_cost == 0:
            print("\nSolution Found!")
            print("Final State:", current_state)
            print("Final Cost:", current_cost)
            print("\nFinal Chess Board:")
            display_board(current_state)
            break

        new_state = generate_neighbor(current_state)
        new_cost = calculate_cost(new_state)

        delta_E = current_cost - new_cost

        if delta_E > 0:
            current_state = new_state
            status = "Accepted"

        else:
            probability = math.exp(delta_E / temperature)

            if random.random() < probability:
                current_state = new_state
                status = "Accepted"
            else:
                status = "Rejected"

        print("\nIteration", iteration, ":")
        print("State:", current_state)
        print("Cost:", calculate_cost(current_state))
        print("Temp:", round(temperature, 2))
        print("Status:", status)

        temperature = temperature * cooling_rate
        iteration += 1

        if temperature < 0.01:
            temperature = 100

# Main
simulated_annealing()
