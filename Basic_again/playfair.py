def generate_key_matrix(keyword):
    keyword = keyword.upper().replace("J", "I")
    matrix = []
    used = set()
    # Add keyword letters first
    for ch in keyword:
        if ch.isalpha() and ch not in used:
            matrix.append(ch)
            used.add(ch)
    # Add remaining letters (A-Z, J excluded)
    for ch in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if ch not in used:
            matrix.append(ch)
            used.add(ch)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_position(matrix, ch):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == ch:
                return r, c
    return None

def preprocess_text(text):
    text = text.upper().replace("J", "I")
    text = "".join([ch for ch in text if ch.isalpha()])
    digraphs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'X'
        if a == b:  # Insert 'X' between duplicate letters
            digraphs.append(a + 'X')
            i += 1
        else:
            digraphs.append(a + b)
            i += 2
    return digraphs

def playfair_encrypt():
    plaintext = input("Enter plaintext: ").strip()
    keyword = input("Enter keyword: ").strip()
    key_matrix = generate_key_matrix(keyword)
    print("\nKey Matrix:")
    for row in key_matrix:
        print(" ".join(row))
    
    digraphs = preprocess_text(plaintext)
    print("\nDigraphs:", digraphs)
    
    ciphertext_digraphs = []
    for pair in digraphs:
        a, b = pair[0], pair[1]
        r1, c1 = find_position(key_matrix, a)
        r2, c2 = find_position(key_matrix, b)
        
        if r1 == r2:  # Same row → right
            c1_new = (c1 + 1) % 5
            c2_new = (c2 + 1) % 5
            encrypted_pair = key_matrix[r1][c1_new] + key_matrix[r2][c2_new]
        elif c1 == c2:  # Same column → below
            r1_new = (r1 + 1) % 5
            r2_new = (r2 + 1) % 5
            encrypted_pair = key_matrix[r1_new][c1] + key_matrix[r2_new][c2]
        else:  # Rectangle
            encrypted_pair = key_matrix[r1][c2] + key_matrix[r2][c1]
        
        ciphertext_digraphs.append(encrypted_pair)
    
    ciphertext = " ".join(ciphertext_digraphs)
    print("\nCiphertext:", ciphertext)

# Run the function
playfair_encrypt()