# Week 18: Basic Python for QA
# Assignment: Reverse a string and test it

# Function to reverse a string
def reverse_string(text: str) -> str:
    return text[::-1]

# --- Testing the function ---
if __name__ == "__main__":
    # Sample input
    original = "QualityAssurance"
    reversed_str = reverse_string(original)

    print("Original String:", original)
    print("Reversed String:", reversed_str)

    # Simple test cases
    assert reverse_string("hello") == "olleh"
    assert reverse_string("QA") == "AQ"
    assert reverse_string("") == ""   # empty string case

    print("All tests passed ✅")
