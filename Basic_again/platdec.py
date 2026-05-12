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

def preprocess_ciphertext(text):
    text = text.upper().replace(" ", "")
    # Ensure even length by adding X if needed
    if len(text) % 2 != 0:
        text += 'X'
    digraphs = []
    for i in range(0, len(text), 2):
        digraphs.append(text[i] + text[i+1])
    return digraphs

def playfair_decrypt():
    print("Playfair Cipher Decryption")
    ciphertext = input("Enter ciphertext: ").strip()
    keyword = input("Enter keyword: ").strip()
    
    key_matrix = generate_key_matrix(keyword)
    print("\nKey Matrix:")
    for row in key_matrix:
        print(" ".join(row))
    
    digraphs = preprocess_ciphertext(ciphertext)
    print("\nDigraphs:", digraphs)
    
    plaintext_digraphs = []
    for pair in digraphs:
        a, b = pair[0], pair[1]
        r1, c1 = find_position(key_matrix, a)
        r2, c2 = find_position(key_matrix, b)
        
        if r1 == r2:  # Same row → left
            decrypted_pair = key_matrix[r1][(c1 - 1) % 5] + key_matrix[r2][(c2 - 1) % 5]
        elif c1 == c2:  # Same column → above
            decrypted_pair = key_matrix[(r1 - 1) % 5][c1] + key_matrix[(r2 - 1) % 5][c2]
        else:  # Rectangle
            decrypted_pair = key_matrix[r1][c2] + key_matrix[r2][c1]
        
        plaintext_digraphs.append(decrypted_pair)
    
    plaintext = "".join(plaintext_digraphs)
    print("\nDecrypted Plaintext:", plaintext)

# Run the decryption function
playfair_decrypt()