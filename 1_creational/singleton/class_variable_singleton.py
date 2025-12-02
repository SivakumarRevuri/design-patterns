class Singleton:
    """
    Explanation:
    In this implementation, the Singleton class uses a class variable `_instance` to store the single instance of the class.
        The `__new__` method is overridden to control the instantiation process.
        When a new instance is requested, it checks if `_instance` is None.
        If it is, it creates a new instance and assigns it to `_instance`.
        If `_instance` is already set, it simply returns the existing instance.
        This ensures that only one instance of the Singleton class is created, regardless of how many times the class is instantiated.
        This implementation ensures that only one instance of the Singleton class is created.
    """
    _instance = None

    def __new__(cls, *args, **kwargs):
        if Singleton._instance is None:
            Singleton._instance = super(Singleton, cls).__new__(cls)
        return Singleton._instance


if __name__ == "__main__":
    s1 = Singleton()
    s2 = Singleton()

    print(s1 is s2)  # Output: True
    print(id(s1), id(s2))  # Output: Same id for both instances




# Further control using __init__ method

class SingletonWithInit:
    """
    Explanation:
        In this enhanced implementation, the SingletonWithInit class also uses a class variable `_instance` to store the single instance.
            The `__new__` method is overridden to ensure that only one instance is created.
            Additionally, the `__init__` method is modified to include a check using an `_initialized` attribute.
            This attribute ensures that the initialization code inside `__init__` runs only once, during the first instantiation.

            Subsequent instantiations will not reinitialize the instance, preserving the original state.
            This approach allows for controlled initialization of the singleton instance while still enforcing the singleton pattern.
            This implementation ensures that only one instance of the Singleton class is created, regardless of how many times the class is instantiated.
    """


    _instance = None

    def __new__(cls, *args, **kwargs):
        if SingletonWithInit._instance is None:
            SingletonWithInit._instance = super(SingletonWithInit, cls).__new__(cls)
            SingletonWithInit._instance._initialized = False

        return SingletonWithInit._instance
    
    def __init__(self, value):
        if hasattr(self, '_initialized') and not self._initialized:
            # Perform initialization here
            self.value = value  # Example initialization
            self._initialized = True


if __name__ == "__main__":
    s1 = SingletonWithInit(10)
    s2 = SingletonWithInit(20)

    print(s1 is s2)  # Output: True
    print(s1.value)  # Output: 10
    print(s2.value)  # Output: 10
    print(id(s1), id(s2))  # Output: Same id for both instances



