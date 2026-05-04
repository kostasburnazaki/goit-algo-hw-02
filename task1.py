from queue import Queue
import time
import random

# Створюємо чергу
request_queue = Queue()

# Лічильник для унікальних ID
request_id = 0


def generate_request():
    global request_id
    request_id += 1

    request = {
        "id": request_id,
        "type": random.choice(["payment", "support", "refund"])
    }

    request_queue.put(request)
    print(f"Створено заявку: {request}")


def process_request():
    if not request_queue.empty():
        request = request_queue.get()
        print(f"Обробка заявки: {request}")
        time.sleep(1)  # імітація обробки
    else:
        print("Черга порожня")


def main():
    try:
        while True:
            # випадково генеруємо заявки
            if random.random() < 0.7:
                generate_request()

            process_request()

            time.sleep(0.5)

    except KeyboardInterrupt:
        print("\nПрограма завершена")


if __name__ == "__main__":
    main()