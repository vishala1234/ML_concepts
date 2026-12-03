from scipy.spatial.distance import euclidean

A = (1, 1)
B = (4, 5)

distance = euclidean(A, B)

print("Distance between A and B:", distance)