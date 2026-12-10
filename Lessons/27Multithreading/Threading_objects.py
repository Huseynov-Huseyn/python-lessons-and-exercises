import threading
import time

# ---------- 1. Semaphore: at most N threads at the same time ----------
slots = threading.Semaphore(2)  # only 2 threads may be inside at once


def semaphore_worker(name):
    with slots:  # waits here if both slots are taken
        print(f"[Semaphore] {name} inside")
        time.sleep(0.5)
    print(f"[Semaphore] {name} left")


# ---------- 2. Timer: run a function after a delay ----------
def reminder():
    print("[Timer] 1 second passed, reminder fired")


# ---------- 3. Barrier: wait until everyone is ready ----------
barrier = threading.Barrier(3)  # 3 threads must arrive


def barrier_worker(name):
    time.sleep(0.1 * int(name))  # each thread needs different prep time
    print(f"[Barrier] {name} is ready, waiting for others")
    barrier.wait()  # blocks until all 3 have arrived
    print(f"[Barrier] {name} starts main work")


if __name__ == "__main__":
    # Semaphore demo: 4 threads, but only 2 run at a time
    threads = [threading.Thread(target=semaphore_worker, args=(str(i),))
               for i in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    # Timer demo
    timer = threading.Timer(1.0, reminder)
    timer.start()
    # timer.cancel()                    # uncomment to cancel before it fires
    timer.join()

    # Barrier demo
    threads = [threading.Thread(target=barrier_worker, args=(str(i),))
               for i in range(1, 4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
