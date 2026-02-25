import random as rnd
import timeit as tm
import matplotlib.pyplot as plt

#insert

def mini_sort(data):
    for idx in range(1, len(data)):
        val = data[idx]
        prev = idx - 1
        # shift items over to make room for val
        while prev >= 0 and data[prev] > val:
            data[prev + 1] = data[prev]
            prev -= 1
        data[prev + 1] = val
    return data

# merge 
def join_piles(left_side, right_side):
    final = []
    lp = rp = 0
    
    
    # compare heads of both piles
    while lp < len(left_side) and rp < len(right_side):
        if left_side[lp] <= right_side[rp]:
            final.append(left_side[lp])
            lp += 1
        else:
            final.append(right_side[rp])
            rp += 1
            
            
    # dump whatever is left in the arrays
    final.extend(left_side[lp:])
    final.extend(right_side[rp:])
    return final
  
  
  
  

# tim sort 
# used help from https://en.wikipedia.org/wiki/Timsort
def smart_sort(items, k_limit):
  
  
    # use the simple sort if the list is small enough cuz its faster
    if len(items) <= k_limit:
      
        return mini_sort(items)
    
    
    
    mid_pt = len(items) // 2
    
    
    # split and recurse w the same k limit
    
    
    l_half = smart_sort(items[:mid_pt], k_limit)
    r_half = smart_sort(items[mid_pt:], k_limit)
    
    return join_piles(l_half, r_half)




# setup for the k testing phase
k_range = list(range(5, 101, 5))
timing_results = []









# try different k values to find best val
for k_val in k_range:
    total_time = 0
    
    
    
    # run a few trials for better accuracy
    for x in range(3):
      
      
      
        # random gen pattern from https://numpy.org/doc/stable/reference/random/generated/numpy.random.randint.html
        test_arr = [rnd.randint(0, 9999) for x in range(1000)]
        
        
        
        
        # measure how long the hybrid sort takes w this k
        total_time += tm.timeit(lambda: smart_sort(test_arr.copy(), k_val), number=10) / 10
    
    
    
    
    avg_run = total_time / 3
    
    
    # taking the avg run time of the 3 runs
    timing_results.append(avg_run)



# pick the winner for k
best_k_found = k_range[timing_results.index(min(timing_results))]







# plotting the k test results
# styling guides from https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.plot.html
plt.figure(figsize=(8, 4))
plt.plot(k_range, timing_results, color='darkcyan', marker='o', linestyle='-', linewidth=1)
plt.axvline(x=best_k_found, color='red', linestyle='--', label=f'best k: {best_k_found}')
plt.title('k cutoff trial results')
plt.xlabel('k value')
plt.grid(True, axis='y', alpha=0.3)
plt.legend()
plt.show()






# compare the three different approaches now
data_sizes = [100, 500, 1000, 2000, 5000]
ins_times, mer_times, hyb_times = [], [], []





for size in data_sizes:
  
  
    sample = [rnd.randint(0, 9999) for _ in range(size)]
    
    
    
    
    # decide how many times to repeat based on list 
    loop_count = 10 if size >= 1000 else 50
    
    
    
    # record times for each method
    ins_times.append(tm.timeit(lambda: mini_sort(sample.copy()), number=loop_count) / loop_count)
    
    
    # for pure merge sort we just set k to 1
    mer_times.append(tm.timeit(lambda: smart_sort(sample.copy(), 1), number=loop_count) / loop_count)
    hyb_times.append(tm.timeit(lambda: smart_sort(sample.copy(), best_k_found), number=loop_count) / loop_count)





# log scale docs: https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.yscale.html
plt.figure(figsize=(8, 4))
plt.plot(data_sizes, ins_times, 'k--', label='inser sort')
plt.plot(data_sizes, mer_times, 'g-s', label='merge sort', markersize=4)
plt.plot(data_sizes, hyb_times, 'b-p', label='hybrid version', markersize=6)
plt.title('speed comparison across sizes')
plt.ylabel('seconds')
plt.xlabel('n size')
plt.yscale('log') 
plt.grid(True, which="both", ls="-", alpha=0.2)
plt.legend()
plt.show()