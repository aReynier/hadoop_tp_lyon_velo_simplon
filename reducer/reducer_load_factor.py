from mapper.mapper_load_factor import mapper_load_factor
from utils.get_input import get_input
import statistics

def reducer_load_factor():
    mapped_data = get_mapped_data(get_input())
    print(mapped_data)
    reduced_data = compute_aggregations(mapped_data)
    print(reduced_data)
    return reduced_data

#L'output doit être OUTPUT : station_id|avg_load_factor|std_load|nb_samples_valides|total_samples

def compute_aggregations(data):
    get_avg_load_factor = avg_load_factor(data)
    get_std_load = std_load(data)
    get_samples = nb_samples_valides(data)

    return f"{data[0]}\t{get_avg_load_factor}\t{get_std_load}\t{get_samples}"

def get_mapped_data(data):
    mapped_data = []
    for row in data:
        mapped_data.append(mapper_load_factor(row))
    return mapped_data

#avg_load_factor (sur échantillons status_valide=1 uniquement)
def avg_load_factor(data):
    total = []
    for row in data:
        total.append(1)
    data_average = sum(total) / len(total)
    return data_average


#std_load (écart-type load_factor) standard deviation
def std_load(data):
    total = []
    for row in data:
        total.append(1)
    data_std = statistics.stdev(total)
    return data_std

#nb_samples_valides / total_samples
def nb_samples_valides(data):
    valid_count = 0
    for row in data:
        if row != 0:
            valid_count += 1
    return f"{valid_count}/{len(data)}"


if __name__ == "__main__":
    reducer_load_factor()