import parallel
import time

<<<<<<< HEAD
porta = parallel.Parallel()

try: 
    while True:
        porta.setDataStrobe(1)
        time.sleep(1)

        porta.setDataStrobe(0)
        time.sleep(1)
except KeyboardInterrupt:
    setDataStrobe(0)
=======
# Initialize the parallel port (usually LPT1 / port 0)
p = parallel.Parallel()

print("Blinking LED on Pin 2... Press Ctrl+C to stop.")

try:
    while True:
        p.setData(1)   # Turn Pin 2 ON (Binary 00000001)
        time.sleep(0.5)
        p.setData(0)   # Turn Pin 2 OFF (Binary 00000000)
        time.sleep(0.5)
except KeyboardInterrupt:
    p.setData(0)       # Clean up and turn off LED
    print("\nDone.")
>>>>>>> 16829c59a88b63b5ae3ea2d27e561657793e4fe0
