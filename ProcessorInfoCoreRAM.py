import psutil  # ps process util utilization
import platform  #os info

print("Processor:", platform.processor())
print("Architecture:", platform.machine())
print("Physical Cores:", psutil.cpu_count(logical=False))

print("logical Cores:", psutil.cpu_count(logical=True))

#no of cores meansd 
""" 2bhk means 2 cores

"""

ram =  psutil.virtual_memory()
print("Total RAM", ram.total/(1024** 3), "GB")

HDD = psutil.disk_usage("/") #/ is a route

print("Total Disk size", HDD.total / (1024 ** 3), "GB")
print("Used Disk size", HDD.used / (1024 ** 3), "GB")
print("free Disk size", HDD.free / (1024 ** 3), "GB")

