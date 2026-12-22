from retrieval import cosine_similarity

vector1 = [1, 2, 3]
vector2 = [1, 2, 3]
vector3 = [3, 2, 1]

print("Same vectors:", cosine_similarity(vector1, vector2))
print("Different vectors:", cosine_similarity(vector1, vector3))