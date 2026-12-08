class Unique(object):
    def __init__(self, items, **kwargs):

        self.ignore_case = kwargs.get('ignore_case', False)

        self.items = iter(items)

        self.seen = list()

    def __next__(self):
        while True:
            item = next(self.items)

            if self.ignore_case and isinstance(item, str):
                key = item.lower()
            else:
                key = item

            if key in self.seen:
                continue

            self.seen.append(key)
            return item

    def __iter__(self):
        return self


if __name__ == '__main__':
    from gen_random import gen_random

    data = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print(list(Unique(data)))

    data = gen_random(10, 1, 3)
    print(list(Unique(data)))

    data = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print(list(Unique(data)))

    print(list(Unique(data, ignore_case=True)))