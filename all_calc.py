import subprocess

# Create and start the processes
proc1 = subprocess.Popen(['python', 'add.py'])
proc2 = subprocess.Popen(['python', 'divide.py'])
proc3 = subprocess.Popen(['python', 'multiply.py'])
proc4 = subprocess.Popen(['python', 'subtract.py'])
