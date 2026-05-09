
def main():
    mean,min_val,max_val, variance , total_count = get_start_from_datafile()
    print(f"(A) the mean is:     {mean}")
    print(f"(B) the variance is: {variance}")
    print(f"(C) the min_val is:  {min_val}")
    print(f"(C) the max_val is:  {max_val}")

    percentile_70 = seventyth_percentile(min_val,max_val, total_count)
    print(f"(D) the 70th percentile is:  {percentile_70}")

# -------------------------------- A B C -------------------------------------#

def get_start_from_datafile():
    sum_of_numbers = 0
    Count_of_numbers = 0
    sum_of_squares= 0
    min_val = float('inf')
    max_val = float('-inf')

    with open("DataFile.txt", "r") as file:
        for line in file: # go over each row
            numbers_in_line = line.split()
            for num_str in numbers_in_line: # go over each number in the row
                # get for mean
                current_number = float(num_str)
                sum_of_numbers += current_number
                Count_of_numbers += 1

                # sum the numbers for the sigma
                sum_of_squares += current_number ** 2

                # get min and max
                if current_number < min_val:
                    min_val = current_number

                if current_number > max_val:
                    max_val = current_number

    mean = sum_of_numbers / Count_of_numbers

    variance = (sum_of_squares - Count_of_numbers * (mean ** 2)) / Count_of_numbers

    return mean, min_val, max_val, variance, Count_of_numbers

# ---------------------------------- D ---------------------------------------#
def seventyth_percentile(min_val, max_val, total_count):
    target_count = total_count * 0.70 # the number of numbers inder our number
    low = min_val
    high = max_val

    while (high - low) > 0.0001:
        mid = (low + high) / 2
        count_smaller_or_equal = 0

        with open("DataFile.txt", "r") as file:
            for line in file:
                numbers_in_line = line.split()
                for num_str in numbers_in_line:
                    current_number = float(num_str)

                    if current_number <= mid:
                        count_smaller_or_equal += 1
        if count_smaller_or_equal < target_count:
            low = mid
        else:
            high = mid

    return mid

# --------------------------------- MAIN -------------------------------------#
main()