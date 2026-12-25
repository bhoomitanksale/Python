import psutil  # ps process util utilization
import platform  #os info

print("Processor:", platform.processor())
print("Architecture:", platform.machine())
print("Physical Cores:", psutil.cpu_count(logical=False))

print("logical Cores:", psutil.cpu_count(logical=True))

#no of cores meansd 
""" 2bhk means 2 cores

"""