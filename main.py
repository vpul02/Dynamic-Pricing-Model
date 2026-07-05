import numpy as np
from instances.fashion_store import FashionStore
from solvers.ato_solver import ATO
from solvers.surface_response import SurfaceResponseOptimizer
import json


file_path = './settings/XL_fashion_solver.json'
try:
    with open(file_path, "r", encoding="utf-8") as file:
        params = json.load(file)
except FileNotFoundError:
    print(f"Error: file '{file_path}' not found.")
except json.JSONDecodeError:
    print(f"Error: file '{file_path}' does not contain valid JSON.")

def custom_demand_distribution(prices: np.ndarray):
    """
    Returns a custom function that simulates demand based on given prices.
    """
    prices = np.array(prices).reshape(-1, 1)

    def simulate(n_scenarios: int, seed: int = None) -> np.ndarray:
        """Simulates the demand given the number of scenarios and seed."""
        np.random.seed(seed)
        demand_perturbation = np.random.normal(loc=0, scale=0.5, size=(5, n_scenarios))
        demand = 50/(prices-55) + demand_perturbation
        return np.round(np.clip(demand, a_min=0, a_max=np.inf))
    
    return simulate


fashion_store = FashionStore(params, 'gruppo4', 'casual', 'Turin')
fashion_store.register_demand_distribution('custom', custom_demand_distribution)
fashion_store.set_demand_distribution('custom')
ato = ATO(store=fashion_store, n_scenarios=150)
optimizer = SurfaceResponseOptimizer(ranges=[(60, 90), (60, 90), (60, 90), (60, 90), (60, 90)],
                                     bounds=[(50, 120), (50, 120), (50, 120), (50, 120), (50, 120)], n_reps=1, step=5)
best_x, max_y = optimizer.optimize(ato.run_simulation)
print(f'best prices: {best_x}, revenue: {max_y}')
# optimizer.plot_response_surface()
print(f'calculated revenue: {ato.run_simulation(np.array(best_x))}', 337517)
print(f'calculated revenue: {ato.run_simulation(np.array(best_x), 343572)}')
