class Dataset:
    def __init__(self, name, source, category, size):
        self.name = name
        self.source = source
        self.category = category
        self.size = size

    def update_category(self, new_category):
        self.category = new_category

    def update_size(self, new_size):
        self.size = new_size

    def to_tuple(self):
        return (self.name, self.source, self.category, self.size)

    def __str__(self):
        return f"Dataset({self.name}, {self.category}, {self.size}MB)"
