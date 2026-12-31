# Simulation (Python, no commercial cloud needed)
cd sim && pip install -r requirements.txt && python run_all.py
- Edit sim/config.py to match YOUR design. Outputs go to ../04_Testing/results/.
- fabric.py: spine-leaf, ECMP, failure analysis, oversubscription
- traffic.py: north-south vs east-west model
- loadbalancer.py: round robin / random / least connections
- growth.py: 5-year scalability projection
Understand every file before submitting: you must be able to explain it.
