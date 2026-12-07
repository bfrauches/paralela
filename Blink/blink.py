import parallel
import time

porta = parallel.Parallel()

try: 
    while True:
        porta.setDataStrobe(1)
        time.sleep(1)

        porta.setDataStrobe(0)
        time.sleep(1)
except KeyboardInterrupt:
    setDataStrobe(0)