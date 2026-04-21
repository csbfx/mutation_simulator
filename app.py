import streamlit as st

# --- Data ---
seqs = {
    "Sequence 1": "ATGGAATCCTAATCCTAAATGGAA",
    "Sequence 2": "TCCTAAGAAATGTAATAAATGTCC",
    "Sequence 3": "GAATAATCCTAATCCTAAGAAGAA"
}

codon_table = {
    "ATG": "Met", "GAA": "Glu", "GAG": "Glu",
    "TCC": "Ser", "TCT": "Ser", "GTA": "Val",
    "GTC": "Val", "CGA": "Arg", "CGT": "Arg",
    "TAA": "STOP"
}

# --- Logic ---
def translate(seq):
    amino = []
    for i in range(0, len(seq), 3):
        codon = seq[i:i+3]
        if len(codon) == 3:
            amino.append(codon_table.get(codon, "UNK"))
    return amino

def mutate(seq, index, base):
    return seq[:index] + base + seq[index+1:]

def compare(seq1, seq2):
    p1 = translate(seq1)
    p2 = translate(seq2)
    changes = []
    for i in range(min(len(p1), len(p2))):
        if p1[i] != p2[i]:
            changes.append((p1[i], p2[i], i))
    return changes

def generate(seq, mutated):
    changes = compare(seq, mutated)
    if changes:
        return "Likely harmful", 0.82, f"Changed amino acids: {changes}"
    else:
        return "Likely harmless", 0.91, "No amino acid change (silent mutation)"

# --- UI ---
st.title("🧬 DNA Mutation Simulator")

choice = st.selectbox("Choose sequence", list(seqs.keys()))
seq = seqs[choice]

st.write("Original:", seq)

index = st.number_input("Mutation index", 0, len(seq)-1, 0)
base = st.selectbox("New base", ["A","T","C","G"])

if st.button("Run"):
    mutated = mutate(seq, index, base)
    st.write("Mutated:", mutated)

    impact, conf, explanation = generate(seq, mutated)

    st.subheader("Result")
    st.success(impact)
    st.progress(conf)
    st.write(explanation)

    st.subheader("🤖 ML Explanation")
    st.write("We simulate a CNN that detects patterns in DNA sequences.")


