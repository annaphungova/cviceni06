def compute_score_delta(score, baseline, multiplier=1.0, round_to=2):
    return round((score - baseline) * multiplier, round_to)


print(compute_score_delta(1540, 1200, round_to=1))
print(compute_score_delta(1540, 1200, 0.5, round_to=3))
def normalize_signal(values, min_value=0, max_value=1):
    low = min(values)
    high = max(values)
    scale = high - low
    return [min_value + (v - low) * (max_value - min_value) / scale for v in values]


print(normalize_signal([2, 4, 6], max_value=100))
print(normalize_signal([2, 4, 6], 0, 100))

def basic_stats(values):
    return min(values), max(values), round(sum(values) / len(values), 2)


min_v, max_v, avg_v = basic_stats([1200, 980, 1430, 1600, 890])
print(min_v, max_v, avg_v)

stats = basic_stats([1200, 980, 1430, 1600, 890])
print(stats)      # (890, 1600, 1220.0)
print(stats[0])   # min
print(stats[1])   # max
print(stats[2])   # avg

def local_demo():
    value = "local"
    print("uvnitř funkce:", value)


local_demo()
# print(value)  # NameError: value mimo funkci neexistuje

import signal_ops



