class Recipe:
    def __init__(self, name, ingredients):
        self.name = name
        self.ingredients = set(ingredients)

    def union(self, other):
        return self.ingredients.union(other.ingredients)

    def intersection(self, other):
        return self.ingredients.intersection(other.ingredients)

    def difference(self, other):
        return self.ingredients.difference(other.ingredients)

    def symmetric_difference(self, other):
        return self.ingredients.symmetric_difference(other.ingredients)

# Define two recipes as tuples
recipe1 = ('Recipe 1', ('egg', 'flour', 'sugar', 'milk'))
recipe2 = ('Recipe 2', ('egg', 'flour', 'butter', 'salt'))

# Create Recipe objects
r1 = Recipe(recipe1[0], recipe1[1])
r2 = Recipe(recipe2[0], recipe2[1])

# Compare recipes using set operations
print('Union:', r1.union(r2))
print('Intersection:', r1.intersection(r2))
print('Difference (Recipe 1 - Recipe 2):', r1.difference(r2))
print('Difference (Recipe 2 - Recipe 1):', r2.difference(r1))
print('Symmetric Difference:', r1.symmetric_difference(r2))