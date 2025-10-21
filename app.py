import streamlit as st
import pandas as pd

# Set page configuration
st.set_page_config(
    page_title="DES Encryption Tool",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    .section-header {
        font-size: 1.5rem;
        color: #2e86ab;
        border-bottom: 2px solid #1f77b4;
        padding-bottom: 0.5rem;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .result-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    .round-box {
        background-color: #e8f4f8;
        padding: 0.5rem;
        border-radius: 0.3rem;
        margin: 0.5rem 0;
        border: 1px solid #b8d4e3;
    }
</style>
""", unsafe_allow_html=True)

# DES Implementation Functions
def text_to_binary(text):
    binary = ""
    for char in text:
        ascii_value = ord(char)
        binary_char = format(ascii_value, '08b')
        binary += binary_char
    return binary

def binary_to_text(binary):
    text = ""
    for i in range(0, len(binary), 8):
        byte = binary[i:i+8]
        ascii_value = int(byte, 2)
        text += chr(ascii_value)
    return text

def apply_permutation(bits, table):
    result = ""
    for position in table:
        result += bits[position - 1]
    return result

def left_shift(bits, n):
    return bits[n:] + bits[:n]

def xor_bits(bits1, bits2):
    result = ""
    for i in range(len(bits1)):
        if bits1[i] == bits2[i]:
            result += "0"
        else:
            result += "1"
    return result

def apply_sboxes(bits):
    result = ""
    for i in range(8):
        chunk = bits[i*6 : (i+1)*6]
        row = int(chunk[0] + chunk[5], 2)
        col = int(chunk[1:5], 2)
        value = S[i][row][col]
        result += format(value, '04b')
    return result

def f_function(right, round_key):
    expanded = apply_permutation(right, E)
    xored = xor_bits(expanded, round_key)
    substituted = apply_sboxes(xored)
    result = apply_permutation(substituted, P)
    return result

# DES Tables
IP = [58, 50, 42, 34, 26, 18, 10, 2,
      60, 52, 44, 36, 28, 20, 12, 4,
      62, 54, 46, 38, 30, 22, 14, 6,
      64, 56, 48, 40, 32, 24, 16, 8,
      57, 49, 41, 33, 25, 17, 9, 1,
      59, 51, 43, 35, 27, 19, 11, 3,
      61, 53, 45, 37, 29, 21, 13, 5,
      63, 55, 47, 39, 31, 23, 15, 7]

IP_INV = [40, 8, 48, 16, 56, 24, 64, 32,
          39, 7, 47, 15, 55, 23, 63, 31,
          38, 6, 46, 14, 54, 22, 62, 30,
          37, 5, 45, 13, 53, 21, 61, 29,
          36, 4, 44, 12, 52, 20, 60, 28,
          35, 3, 43, 11, 51, 19, 59, 27,
          34, 2, 42, 10, 50, 18, 58, 26,
          33, 1, 41, 9, 49, 17, 57, 25]

PC1 = [57, 49, 41, 33, 25, 17, 9,
       1, 58, 50, 42, 34, 26, 18,
       10, 2, 59, 51, 43, 35, 27,
       19, 11, 3, 60, 52, 44, 36,
       63, 55, 47, 39, 31, 23, 15,
       7, 62, 54, 46, 38, 30, 22,
       14, 6, 61, 53, 45, 37, 29,
       21, 13, 5, 28, 20, 12, 4]

PC2 = [14, 17, 11, 24, 1, 5,
       3, 28, 15, 6, 21, 10,
       23, 19, 12, 4, 26, 8,
       16, 7, 27, 20, 13, 2,
       41, 52, 31, 37, 47, 55,
       30, 40, 51, 45, 33, 48,
       44, 49, 39, 56, 34, 53,
       46, 42, 50, 36, 29, 32]

E = [32, 1, 2, 3, 4, 5,
     4, 5, 6, 7, 8, 9,
     8, 9, 10, 11, 12, 13,
     12, 13, 14, 15, 16, 17,
     16, 17, 18, 19, 20, 21,
     20, 21, 22, 23, 24, 25,
     24, 25, 26, 27, 28, 29,
     28, 29, 30, 31, 32, 1]

P = [16, 7, 20, 21, 29, 12, 28, 17,
     1, 15, 23, 26, 5, 18, 31, 10,
     2, 8, 24, 14, 32, 27, 3, 9,
     19, 13, 30, 6, 22, 11, 4, 25]

S = [
    [[14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
     [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
     [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
     [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]],
    [[15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
     [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
     [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
     [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]],
    [[10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
     [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
     [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
     [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]],
    [[7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
     [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
     [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
     [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]],
    [[2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
     [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
     [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
     [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3]],
    [[12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
     [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
     [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
     [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]],
    [[4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
     [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
     [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
     [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12]],
    [[13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
     [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
     [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
     [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11]]
]

SHIFT_SCHEDULE = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]

def generate_round_keys(key_binary):
    after_pc1 = apply_permutation(key_binary, PC1)
    C = after_pc1[:28]
    D = after_pc1[28:]
    
    round_keys = []
    for round_num in range(16):
        C = left_shift(C, SHIFT_SCHEDULE[round_num])
        D = left_shift(D, SHIFT_SCHEDULE[round_num])
        CD = C + D
        round_key = apply_permutation(CD, PC2)
        round_keys.append(round_key)
    return round_keys

def des_encrypt(plaintext_binary, round_keys):
    after_ip = apply_permutation(plaintext_binary, IP)
    L = after_ip[:32]
    R = after_ip[32:]
    
    round_details = []
    for round_num in range(16):
        L_new = R
        R_new = xor_bits(L, f_function(R, round_keys[round_num]))
        L = L_new
        R = R_new
        round_details.append((f"L{round_num + 1}", L, f"R{round_num + 1}", R))
    
    combined = R + L
    ciphertext_binary = apply_permutation(combined, IP_INV)
    return ciphertext_binary, round_details

def des_decrypt(ciphertext_binary, round_keys):
    after_ip = apply_permutation(ciphertext_binary, IP)
    L = after_ip[:32]
    R = after_ip[32:]
    
    round_details = []
    for round_num in range(16):
        L_new = R
        R_new = xor_bits(L, f_function(R, round_keys[15 - round_num]))
        L = L_new
        R = R_new
        round_details.append((f"L{round_num + 1}", L, f"R{round_num + 1}", R))
    
    combined = R + L
    decrypted_binary = apply_permutation(combined, IP_INV)
    return decrypted_binary, round_details

# Streamlit UI
def main():
    st.markdown('<div class="main-header">DES Encryption/Decryption Tool</div>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### About DES")
        st.info("""
        The Data Encryption Standard (DES) is a symmetric-key algorithm 
        that uses 56-bit keys and 16 rounds of encryption.
        
        **Features:**
        - 64-bit block size
        - 56-bit effective key length
        - 16 rounds of Feistel network
        - 8 S-boxes for substitution
        """)
        
        st.markdown("### Instructions")
        st.write("""
        1. Enter 8-character plaintext
        2. Enter 8-character key
        3. View encryption process
        4. See decryption results
        """)
    
    # Main content
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="section-header">Input Parameters</div>', unsafe_allow_html=True)
        
        plaintext = st.text_input("Plaintext (8 characters):", "ABCD1234", max_chars=8,
                                 help="Must be exactly 8 characters long")
        key = st.text_input("Key (8 characters):", "KEY12345", max_chars=8,
                           help="Must be exactly 8 characters long")
        
        if st.button("Run DES Encryption", type="primary"):
            if len(plaintext) != 8 or len(key) != 8:
                st.error("Both plaintext and key must be exactly 8 characters long!")
                return
            
            # Convert to binary
            plaintext_binary = text_to_binary(plaintext)
            key_binary = text_to_binary(key)
            
            # Display initial conversion
            st.markdown('<div class="section-header">Initial Conversion</div>', unsafe_allow_html=True)
            
            col_a, col_b = st.columns(2)
            with col_a:
                st.markdown('<div class="result-box">', unsafe_allow_html=True)
                st.write("**Plaintext:**")
                st.write(f"Text: {plaintext}")
                st.write(f"Binary: {plaintext_binary}")
                st.write(f"Hex: {hex(int(plaintext_binary, 2))[2:].zfill(16).upper()}")
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col_b:
                st.markdown('<div class="result-box">', unsafe_allow_html=True)
                st.write("**Key:**")
                st.write(f"Text: {key}")
                st.write(f"Binary: {key_binary}")
                st.write(f"Hex: {hex(int(key_binary, 2))[2:].zfill(16).upper()}")
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Generate round keys
            st.markdown('<div class="section-header">Round Key Generation</div>', unsafe_allow_html=True)
            round_keys = generate_round_keys(key_binary)
            
            # Display round keys in a table
            key_data = []
            for i, round_key in enumerate(round_keys):
                key_data.append({
                    "Round": i + 1,
                    "Key (Binary)": round_key,
                    "Key (Hex)": hex(int(round_key, 2))[2:].zfill(12).upper()
                })
            
            st.dataframe(pd.DataFrame(key_data), use_container_width=True)
            
            # Encryption
            st.markdown('<div class="section-header">Encryption Process</div>', unsafe_allow_html=True)
            ciphertext_binary, encrypt_rounds = des_encrypt(plaintext_binary, round_keys)
            
            # Display encryption rounds
            with st.expander("View Encryption Rounds (L & R values)"):
                for i, (l_label, l_val, r_label, r_val) in enumerate(encrypt_rounds):
                    st.markdown(f'<div class="round-box"><strong>Round {i+1}:</strong> {l_label}={l_val[:8]}... {r_label}={r_val[:8]}...</div>', unsafe_allow_html=True)
            
            # Display ciphertext
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.write("**Encryption Result:**")
            st.write(f"Ciphertext (Binary): {ciphertext_binary}")
            st.write(f"Ciphertext (Hex): {hex(int(ciphertext_binary, 2))[2:].zfill(16).upper()}")
            
            try:
                ciphertext_text = binary_to_text(ciphertext_binary)
                st.write(f"Ciphertext (Text): {repr(ciphertext_text)}")
            except:
                st.write("Ciphertext (Text): [Non-printable characters]")
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Decryption
            st.markdown('<div class="section-header">Decryption Process</div>', unsafe_allow_html=True)
            decrypted_binary, decrypt_rounds = des_decrypt(ciphertext_binary, round_keys)
            
            # Display decryption rounds
            with st.expander("View Decryption Rounds (L & R values)"):
                for i, (l_label, l_val, r_label, r_val) in enumerate(decrypt_rounds):
                    st.markdown(f'<div class="round-box"><strong>Round {i+1}:</strong> {l_label}={l_val[:8]}... {r_label}={r_val[:8]}...</div>', unsafe_allow_html=True)
            
            # Display decrypted result
            decrypted_text = binary_to_text(decrypted_binary)
            
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.write("**Decryption Result:**")
            st.write(f"Decrypted (Binary): {decrypted_binary}")
            st.write(f"Decrypted (Hex): {hex(int(decrypted_binary, 2))[2:].zfill(16).upper()}")
            st.write(f"Decrypted (Text): {decrypted_text}")
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Verification
            st.markdown('<div class="section-header">Verification</div>', unsafe_allow_html=True)
            if plaintext == decrypted_text:
                st.markdown('<div class="success-box">SUCCESS: Decryption matches original plaintext</div>', unsafe_allow_html=True)
            else:
                st.error("ERROR: Decryption does not match original plaintext")
            
            col_x, col_y = st.columns(2)
            with col_x:
                st.markdown('<div class="result-box">', unsafe_allow_html=True)
                st.write("**Original:**")
                st.write(plaintext)
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col_y:
                st.markdown('<div class="result-box">', unsafe_allow_html=True)
                st.write("**Decrypted:**")
                st.write(decrypted_text)
                st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="section-header">DES Algorithm Overview</div>', unsafe_allow_html=True)
        
        st.markdown("""
        **DES Algorithm Steps:**
        
        1. **Initial Permutation (IP):** Rearranges the 64 bits of plaintext
        2. **Key Generation:** Creates 16 subkeys (48 bits each)
        3. **16 Rounds of Feistel Network:**
           - Expansion (32-bit → 48-bit)
           - XOR with round key
           - S-box substitution (48-bit → 32-bit)
           - P-box permutation
        4. **Final Permutation (IP⁻¹):** Produces ciphertext
        
        **Key Features:**
        - Symmetric key algorithm
        - Block size: 64 bits
        - Key size: 56 bits (+8 parity bits)
        - 16 rounds of encryption
        - Uses 8 substitution boxes (S-boxes)
        """)
        
        # Display S-boxes
        st.markdown('<div class="section-header">S-Box Tables</div>', unsafe_allow_html=True)
        
        sbox_tabs = st.tabs([f"S-Box {i+1}" for i in range(8)])
        
        for i, tab in enumerate(sbox_tabs):
            with tab:
                sbox_df = pd.DataFrame(S[i], 
                                     index=[f"Row {j}" for j in range(4)],
                                     columns=[f"Col {j}" for j in range(16)])
                st.dataframe(sbox_df, use_container_width=True)
        
        # Technical details
        st.markdown('<div class="section-header">Technical Details</div>', unsafe_allow_html=True)
        
        st.markdown("""
        **Permutation Tables:**
        - IP: Initial Permutation (64 bits)
        - IP⁻¹: Final Permutation (64 bits)  
        - PC-1: Permuted Choice 1 (64-bit key → 56 bits)
        - PC-2: Permuted Choice 2 (56 bits → 48-bit round key)
        - E: Expansion (32 bits → 48 bits)
        - P: P-box permutation (32 bits)
        
        **Security Note:**
        DES is considered insecure for modern applications due to its 56-bit key size.
        This implementation is for educational purposes.
        """)

if __name__ == "__main__":
    main()
