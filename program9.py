def avg_values(*data):
    total = sum(data)
    avg = total/len(data)
    return avg

rel = avg_values(10,30,455)
print(rel)

print(avg_values(45,56,28,458,2,20,4520,45,39))
