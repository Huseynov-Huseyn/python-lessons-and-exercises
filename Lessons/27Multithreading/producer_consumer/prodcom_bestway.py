import logging
import queue
import random
import threading
import time


def producer(q, stop):
    # Keep producing until the stop flag is raised.
    while not stop.is_set():
        item = random.randint(1, 100)
        try:
            # Don't block forever: if the queue stays full, wake up
            # every 0.5s so we can re-check the stop flag.
            q.put(item, timeout=0.5)
        except queue.Full:
            continue
        logging.info("Produced: %d (queue size=%d)", item, q.qsize())
        time.sleep(random.uniform(0, 0.02))  # simulate irregular arrivals
    logging.info("Producer exiting")


def consumer(q, stop):
    # Keep consuming until stop is set AND the queue has been drained.
    while True:
        try:
            # Don't block forever: if the queue is empty, wake up
            # every 0.5s so we can check whether it's time to quit.
            item = q.get(timeout=0.5)
        except queue.Empty:
            if stop.is_set():
                break  # nothing left and we've been told to stop
            continue  # just idle, keep waiting
        try:
            logging.info("Stored:   %d (queue size=%d)", item, q.qsize())
            time.sleep(0.05)  # simulate a slow database write
        finally:
            q.task_done()  # always mark the item as processed
    logging.info("Consumer exiting")


def main():
    logging.basicConfig(format="%(asctime)s: %(message)s",
                        level=logging.INFO, datefmt="%H:%M:%S")

    q = queue.Queue(maxsize=10)
    stop = threading.Event()

    threads = [
        threading.Thread(target=producer, args=(q, stop), name="producer"),
        threading.Thread(target=consumer, args=(q, stop), name="consumer"),
    ]
    for t in threads:
        t.start()

    try:
        time.sleep(1)  # let the program run for a while
    except KeyboardInterrupt:
        logging.info("Ctrl+C received, shutting down")
    finally:
        stop.set()  # ask both threads to stop
        for t in threads:
            t.join()  # wait until they have really finished

    logging.info("All done. Unprocessed items left in queue: %d", q.qsize())


if __name__ == "__main__":
    main()
