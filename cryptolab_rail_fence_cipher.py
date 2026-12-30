"""Rail fence cipher: a transposition cipher written in a zigzag pattern.

Educational only -- transposition alone provides no real security.
"""


def rail_pattern(length: int, rails: int) -> list[int]:
    """Rail index for each position, bouncing between top and bottom."""
    if rails < 2:
        return [0] * length
    pattern, rail, step = [], 0, 1
    for _ in range(length):
        pattern.append(rail)
        if rail == 0:
            step = 1
        elif rail == rails - 1:
            step = -1
        rail += step
    return pattern


def encrypt(text: str, rails: int) -> str:
    if rails < 2 or rails >= len(text):
        return text
    rows: list[list[str]] = [[] for _ in range(rails)]
    for ch, rail in zip(text, rail_pattern(len(text), rails)):
        rows[rail].append(ch)
    return ''.join(''.join(row) for row in rows)


def decrypt(ciphertext: str, rails: int) -> str:
    if rails < 2 or rails >= len(ciphertext):
        return ciphertext
    pattern = rail_pattern(len(ciphertext), rails)
    counts = [pattern.count(r) for r in range(rails)]
    rows, start = [], 0
    for count in counts:
        rows.append(list(ciphertext[start:start + count]))
        start += count
    return ''.join(rows[rail].pop(0) for rail in pattern)


def visualise(text: str, rails: int) -> str:
    grid = [['.' for _ in text] for _ in range(rails)]
    for i, rail in enumerate(rail_pattern(len(text), rails)):
        grid[rail][i] = text[i]
    return '\n'.join(' '.join(row) for row in grid)


def demo() -> None:
    message = "WE ARE DISCOVERED FLEE AT ONCE"
    rails = 3
    ciphertext = encrypt(message, rails)
    print("=== Rail Fence Cipher ===")
    print(f"Plaintext ({rails} rails): {message}\n")
    print(visualise(message, rails))
    print(f"\nCiphertext: {ciphertext}")
    print(f"Decrypted : {decrypt(ciphertext, rails)}")
    assert decrypt(ciphertext, rails) == message

    print("\nSame message, different rail counts:")
    for r in range(2, 7):
        ct = encrypt(message, r)
        assert decrypt(ct, r) == message
        print(f"  {r} rails: {ct}")
    print("All round-trips verified. Note letter frequencies are unchanged --")
    print("transposition only rearranges, which is why it leaks statistics.")


if __name__ == "__main__":
    demo()
