import os
import numpy as np
from fractions import Fraction

def clear_console():
    """Clear the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def read_vector(dimension, vector_number):
    """Read a vector from the user."""
    while True:
        try:
            print(f"Enter {dimension} values for Vector {vector_number} (space-separated, fractions allowed):")
            input_values = input().strip().split()
            
            if len(input_values) != dimension:
                print(f"Error: Please enter exactly {dimension} values.")
                continue

            vector = np.array([float(Fraction(value)) for value in input_values])
            return vector
        except (ValueError, ZeroDivisionError):
            print("Invalid input. Please enter valid numbers or fractions for the vector.")

def dot_product(v1, v2):
    """Calculate the dot product of two vectors."""
    return np.dot(v1, v2)

def projection(v, u):
    """Calculate the projection of vector v onto vector u."""
    scale = dot_product(v, u) / dot_product(u, u)
    return scale * u

def gram_schmidt(vectors):
    """Apply the Gram-Schmidt process to a set of vectors."""
    orthogonal_vectors = []

    for i, vector in enumerate(vectors):
        orthogonal = vector.copy()

        for prev_orthogonal in orthogonal_vectors:
            orthogonal -= projection(vector, prev_orthogonal)

        orthogonal_vectors.append(orthogonal)

    return orthogonal_vectors

def are_orthogonal(vectors):
    """Check if all vectors in the list are orthogonal to each other."""
    for i in range(len(vectors)):
        for j in range(i + 1, len(vectors)):
            if not np.isclose(dot_product(vectors[i], vectors[j]), 0):
                return False
    return True

def format_vector_as_fraction(vector):
    """Format a vector's components as fractions."""
    return [str(Fraction(val).limit_denominator()) for val in vector]

def normalize_vector(vector):
    """Normalize a vector to have a magnitude of 1."""
    magnitude = np.linalg.norm(vector)
    return vector / magnitude

def main():
    """Main function."""
    while True:
        clear_console()
        print("=== Gram-Schmidt Orthogonalization ===")
        
        try:
            num_vectors = int(input("Enter the number of vectors (minimum 2): "))
            if num_vectors < 2:
                print("Error: You must enter at least 2 vectors.")
                input("Press Enter to retry...")
                continue

            dimension = int(input("Enter the dimension of each vector (minimum 1): "))
            if dimension < 1:
                print("Error: Dimension must be at least 1.")
                input("Press Enter to retry...")
                continue

            vectors = []
            for i in range(num_vectors):
                vectors.append(read_vector(dimension, i + 1))

            if are_orthogonal(vectors):
                print("\nThe input vectors are already orthogonal.")
                orthogonal_vectors = vectors
            else:
                orthogonal_vectors = gram_schmidt(vectors)

            print("\nOrthogonal Vectors (U1, U2, ...):")
            for i, vector in enumerate(orthogonal_vectors):
                formatted_vector = format_vector_as_fraction(vector)
                print(f"U{i + 1} = [{', '.join(formatted_vector)}]")

            # Optional: Normalize the vectors
            normalize = input("\nDo you want to normalize the vectors? (yes/no): ").strip().lower()
            if normalize == 'yes':
                print("\nNormalized Orthogonal Vectors (U1, U2, ...):")
                for i, vector in enumerate(orthogonal_vectors):
                    normalized_vector = normalize_vector(vector)
                    formatted_vector = format_vector_as_fraction(normalized_vector)
                    print(f"U{i + 1} = [{', '.join(formatted_vector)}]")

            retry = input("\nDo you want to try again? (yes/no): ").strip().lower()
            if retry != 'yes':
                break

        except ValueError:
            print("Invalid input. Please enter a valid number.")
            input("Press Enter to retry...")

if __name__ == "__main__":
    main()