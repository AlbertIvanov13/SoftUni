def logged(function):
    def wrapper(*args, **kwargs):
        result = list()
        result.append(f"you called {function.__name__}{args if len(args) > 0 else ''}{kwargs if len(kwargs) > 0 else ''}")
        result.append(f"it returned {function(*args, **kwargs)}")
        return '\n'.join(result)
    return wrapper


@logged
def func(*args):
    return 3 + len(args)
print(func(4, 4, 4))
print("=================")
@logged
def sum_func(a, b):
    return a + b
print(sum_func(1, 4))