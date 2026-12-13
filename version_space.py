

REFERENCE = ("triangle", "white", "large")

TRAINING_DATA = [
    (REFERENCE, True),
    (("square", "blue", "large"), True),
    (("circle", "yellow", "middle"), False),
    (("square", "white", "large"), True),
    (("triangle", "white", "small"), False),
]


def generate_hypotheses(n):
    
    hypotheses=set()
    for i in range(2**n):
        binary=bin(i)[2:].zfill(n)
        hypotheses.add(binary)
    return hypotheses


def encode_example(reference, example):
    binary=''
    for i in range(len(reference)):
        if reference[i]==example[i]:
            binary+='1'
        else:
            binary+='0'
    return binary
    


def covers(hypothesis, mask):
    for i in range(len(hypothesis)):
        if hypothesis[i]=='1' and hypothesis[i] != mask[i]:
            return False
    
    return True

def update_version_space(candidates, mask, positive):
    surviving = set()

    for hypothesis in candidates:
        prediction = covers(hypothesis, mask)

        if prediction == positive:
            surviving.add(hypothesis)

    return surviving


def main():
    candidates = generate_hypotheses(len(REFERENCE))
    for index, (example, positive) in enumerate(TRAINING_DATA, 1):
        mask = encode_example(REFERENCE, example)
        candidates = update_version_space(candidates, mask, positive)
        label = "Positive" if positive else "Negative"
        print(f"ID {index}: {mask} ({label}) -> {sorted(candidates, reverse=True)}")
    print("Final:", sorted(candidates))


if __name__ == "__main__":
    main()
