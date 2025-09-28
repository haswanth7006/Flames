import streamlit as st
from collections import Counter

st.set_page_config(page_title="FLAMES Game 🔥", page_icon="🔥", layout="centered")

st.title("🔥 FLAMES Relationship Calculator 🔥")
st.write("Enter two names and find out your FLAMES result (Friends, Love, Affection, Marriage, Enemy, or Siblings).")

def count_remaining_letters(name1: str, name2: str) -> int:
    """
    Return the count of letters remaining after removing common characters
    (case-insensitive, ignores spaces).
    """
    # Normalize: lowercase and remove spaces
    n1 = name1.lower().replace(" ", "")
    n2 = name2.lower().replace(" ", "")

    # Use Counter to safely compute common counts
    c1 = Counter(n1)
    c2 = Counter(n2)

    # Subtract the common characters
    common = 0
    # Iterate through the intersection of keys (letters present in both names)
    for ch in (c1.keys() & c2.keys()):
        common += min(c1[ch], c2[ch])

    total_remaining = (len(n1) + len(n2)) - 2 * common
    return total_remaining

def flames_result(count: int) -> str:
    """
    Compute FLAMES result given the number 'count' using the standard elimination method.
    """
    # Handle the edge case where there are no uncommon letters.
    # The game can't proceed with a count of 0.
    if count == 0:
        return "No Result (Names are identical or have no unique letters)"

    flames = ["Friends", "Love", "Affection", "Marriage", "Enemy", "Siblings"]
    
    while len(flames) > 1:
        # Calculate the index to remove. The logic is (start_index + count - 1) % list_length
        # Since we start from the beginning each time, start_index is 0.
        split_index = (count - 1) % len(flames)
        
        # Remove the item at the calculated index
        flames.pop(split_index)
        
    return flames[0]

# ---------------------------
# Input Section
# ---------------------------
# Use st.session_state to hold input values across reruns
if 'p1' not in st.session_state:
    st.session_state.p1 = ""
if 'p2' not in st.session_state:
    st.session_state.p2 = ""

p1 = st.text_input("Enter the first name:", key="p1")
p2 = st.text_input("Enter the second name:", key="p2")

if st.button("Check Relationship"):
    # Use strip() to handle names with only spaces
    if not p1.strip() or not p2.strip():
        st.warning("⚠️ Please enter both names.")
    else:
        # Calculate the count and result
        count = count_remaining_letters(p1, p2)
        result = flames_result(count)
        
        # Display the result
        if "No Result" in result:
             st.info(f" Buchstaben, die nach dem Streichen gemeinsamer Zeichen übrig bleiben: **{count}**")
        else:
             st.success(f"💖 Beziehungsstatus: **{result}**")
             st.write(f" Buchstaben, die nach dem Streichen gemeinsamer Zeichen übrig bleiben: **{count}**")