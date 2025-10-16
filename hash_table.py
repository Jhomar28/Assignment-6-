# hash_table.py
# Implementation of a simple hash table using separate chaining
# Compatible with main.py performance testing
# Author: (your name)
# GitHub-style clean and documented version

class HashTable:
    MAX_LOAD_FACTOR = 0.7
    GROWTH_FACTOR = 2

    def __init__(self, slots=10):
        """Initialize hash table with a given number of slots."""
        self.slots = slots
        self.num_items = 0
        self.backing_store = [[] for _ in range(slots)]

    def _hash(self, key):
        """Compute index based on Python's built-in hash function."""
        return hash(key) % self.slots

    def insert(self, key, value):
        """Insert or update a key-value pair in the hash table."""
        index = self._hash(key)
        chain = self.backing_store[index]

        # Update if key already exists
        for i, (k, v) in enumerate(chain):
            if k == key:
                chain[i] = (key, value)
                return

        # Otherwise, append new pair
        chain.append((key, value))
        self.num_items += 1

        # Resize if load factor exceeded
        if self.load_factor() > self.MAX_LOAD_FACTOR:
            self._resize()

    def get(self, key):
        """Retrieve the value for a key; return None if not found."""
        index = self._hash(key)
        chain = self.backing_store[index]

        for k, v in chain:
            if k == key:
                return v
        return None

    def remove(self, key):
        """Remove a key-value pair if present."""
        index = self._hash(key)
        chain = self.backing_store[index]

        for i, (k, v) in enumerate(chain):
            if k == key:
                del chain[i]
                self.num_items -= 1
                return True
        return False

    def _resize(self):
        """Resize the hash table and rehash all items."""
        old_store = self.backing_store
        self.slots *= self.GROWTH_FACTOR
        self.backing_store = [[] for _ in range(self.slots)]
        self.num_items = 0

        for chain in old_store:
            for key, value in chain:
                self.insert(key, value)

    def load_factor(self):
        """Return the current load factor."""
        return self.num_items / self.slots

    def __str__(self):
        """String representation for debugging."""
        return str(self.backing_store)
