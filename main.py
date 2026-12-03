from calculator import add, divide
from text_utils import word_count

if __name__ == "__main__":
    print(
        add(2, 3),
        divide(10, 2),
        word_count("git clone git@github.com:vlflex/PR-1.git person1"),
    )
