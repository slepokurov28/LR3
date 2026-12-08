import time
from time import sleep
from contextlib import contextmanager



class cm_timer_1:

    def __enter__(self):

        self.start = time.time()
        return self

    def __exit__(self, e1, e2, e3):

        elpsd = time.time() - self.start
        print(f"time: {elpsd:.1f}")



@contextmanager
def cm_timer_2():

    start = time.time()

    try:
        yield

    finally:
        elpsd = time.time() - start
        print('- - -')
        print(f"time: {elpsd:.1f}")


if __name__ == '__main__':

    print("Тест 1 (класс):")

    with cm_timer_1():
        sleep(1.5)

    print("Тест 2 (contextlib):")

    with cm_timer_2():
        sleep(1.5)