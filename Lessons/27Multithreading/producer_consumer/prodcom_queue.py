import concurrent.futures
import logging
import queue
import random
import threading
import time


def producer(q, event):
    # Pretend we're getting a message from the network.
    # Keeps producing messages until the event is set.
    while not event.is_set():
        message = random.randint(1, 101)
        logging.info("Producer got message: %s", message)
        q.put(message)  # blocks here if the queue is full (maxsize)

    logging.info("Producer received event. Exiting")


def consumer(q, event):
    # Pretend we're saving a number in the database.
    # The loop ends only when the event is set AND the queue is empty.
    while not event.is_set() or not q.empty():
        message = q.get()  # blocks here if the queue is empty
        logging.info(
            "Consumer storing message: %s (queue size=%d)", message, q.qsize()
        )
        time.sleep(0.01)  # simulate a slow database write

    logging.info("Consumer received event. Exiting")


if __name__ == "__main__":
    format = "%(asctime)s: %(message)s"
    logging.basicConfig(format=format, level=logging.INFO,
                        datefmt="%H:%M:%S")

    pipeline = queue.Queue(maxsize=10)  # holds at most 10 messages
    event = threading.Event()  # stop signal

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
        executor.submit(producer, pipeline, event)
        executor.submit(consumer, pipeline, event)

        time.sleep(0.1)  # let them run for a bit
        logging.info("Main: about to set event")
        event.set()  # tell both threads to stop
