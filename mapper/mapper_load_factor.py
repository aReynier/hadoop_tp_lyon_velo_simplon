import sys
print(sys.path)

def mapper_load_factor(data):
    output = map(data)

    return output

def is_status_valid(data):
    status_valid = 0

    if (data['status'] == 'OPEN'
    and 0 <= data['available_bikes']
    and data['available_bikes'] <= data['bike_stands']):
        status_valid = 1

    return status_valid

def compute_load_factor(data):
    #Do further test when it's equal to zero
    if (data['available_bikes'] != 0
        and data['available_bike_stands'] != 0):
        return data['available_bikes'] / (data['available_bikes'] + data['available_bike_stands'])
    return 0

def map(data):
    status_valid = is_status_valid(data)
    load_factor = compute_load_factor(data)

    print(f"station ID is: {data['number']}")
    print(f"Timestamp is: {data['last_update']}")
    print(f"Load factor is: {load_factor}")
    print(f"Status valid is: {status_valid}")

    return f"{data['number']}\t{data['last_update']}\t{load_factor}\t{status_valid}"


if __name__ == "__main__":
    mapper_load_factor()