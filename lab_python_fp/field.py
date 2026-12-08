def field(items, *args):
    if len(args) == 0:
        raise ValueError("Надо хотя бы 1 ключ")
    if len(args) == 1:
        key = args[0]
        for item in items:
            value = item.get(key)
            if value is not None:
                yield value
    else:
        for item in items:
            result = {k: item[k] for k in args if item.get(k) is not None}
            if result:
                yield result

if __name__ == '__main__':
    transport = [
        {'name': 'Автомобиль', 'fuel': 8.5, 'speed': 90},
        {'name': 'Поезд', 'fuel': None, 'speed': 120},
        {'name': 'Экспресс', 'fuel': 5.0, 'speed': 200},
    ]

    print(list(field(transport, 'fuel')))
    print(list(field(transport, 'name')))
    print(list(field(transport, 'name', 'fuel')))
