import threading


class ThreadSafeSingleton:
    """
    Explanation:
        This implementation of the Singleton pattern is thread-safe.
        A class variable `_lock` is introduced, which is a threading lock.
        The `__new__` method is overridden to acquire the lock before checking and creating the singleton instance.
        This ensures that even in a multi-threaded environment, only one instance of the ThreadSafeSingleton class is created.
        The lock prevents race conditions where multiple threads might simultaneously check for the instance and create multiple instances.
        This implementation ensures that only one instance of the Singleton class is created, regardless of how many times the class is instantiated.
    """

    _instance = None
    _lock = threading.Lock()

    def __new__(cls, *args, **kwargs):
        with ThreadSafeSingleton._lock:
            if ThreadSafeSingleton._instance is None:
                ThreadSafeSingleton._instance = super(ThreadSafeSingleton, cls).__new__(cls)    

        return ThreadSafeSingleton._instance
    

if __name__ == "__main__":
    s1 = ThreadSafeSingleton()
    s2 = ThreadSafeSingleton()

    print(s1 is s2)  # Output: True
    print(id(s1), id(s2))  # Output: Same id for both instances


