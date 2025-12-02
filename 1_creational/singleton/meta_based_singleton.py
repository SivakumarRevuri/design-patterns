class SingletonMeta(type):
    """
    A thread-safe implementation of Singleton using a metaclass.
    """
    _instances = {}
    _lock = None

    def __call__(cls, *args, **kwargs):
        import threading
        if cls._lock is None:
            cls._lock = threading.Lock()

        with cls._lock:
            if cls not in cls._instances:
                instance = super().__call__(*args, **kwargs)
                cls._instances[cls] = instance
        return cls._instances[cls]
    

class Singleton(metaclass=SingletonMeta):
    """
    Explanation:
        This implementation of the Singleton pattern uses a metaclass called `SingletonMeta`.
        The metaclass overrides the `__call__` method to control the instantiation of classes that use it.
        A class variable `_instances` is used to store the single instance of each class.
        A threading lock `_lock` is introduced to ensure thread safety during instance creation.
        When a class with this metaclass is instantiated, the `__call__` method checks if an instance already exists in the `_instances` dictionary.
        If it does not exist, it creates a new instance and stores it in the dictionary.
        This ensures that only one instance of the Singleton class is created, even in a multi-threaded environment.
    """
    pass


if __name__ == "__main__":
    s1 = Singleton()
    s2 = Singleton()

    print(s1 is s2)  # Output: True
    print(id(s1), id(s2))  # Output: Same id for both instances