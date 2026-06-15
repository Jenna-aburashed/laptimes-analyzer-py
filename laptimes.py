import sys
if len(sys.argv) < 2:
    print(f"Usage: python {sys.argv[0]} <filename>")
    sys.exit(1)

filename = sys.argv[1]
laps = []
try:
    with open(filename, 'r') as file:
        for lap in file:
            if lap.strip():
                laps.append(lap.strip())
                
except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found.")


laptimes = [float(lap) for lap in laps]
fastest = min(laptimes)
slowest = max(laptimes)
average = sum(laptimes) / len(laptimes)
difference_avg = [lap- average for lap in laptimes]
sqrdiff = [d * d for d in difference_avg]
avg_d = sum(sqrdiff) / len(sqrdiff)
sqroot = avg_d ** 0.5 
cv = sqroot / average


print(f"""
          fastest : {fastest:.3f} 
          slowest : {slowest:.3f}
          average : {average:.3f} 
          consisitency score : {cv:.3f} (the lower the better)
          standard deviation : {sqroot:.3f}
""")

upper = average + 2*sqroot
lower = average - 2*sqroot
for lap in laptimes:
    if lap > upper or lap < lower:
        print(f"laptime {lap} likely during pit-stop or safety-car lap")
