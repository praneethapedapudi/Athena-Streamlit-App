import streamlit as st

st.set_page_config(page_title="Athena Numeral Explorer", layout="centered")
st.title("Athena: Global Numeral Systems Explorer")

MENU = ["🔢 Converter", "📚 Numeral System Library", "🧩 Puzzles"]
page = st.sidebar.radio("Navigation", MENU)

# --- Converter Logic (Unchanged) ---
def to_roman(num):
    val = [1000,900,500,400,100,90,50,40,10,9,5,4,1]
    syb = ["M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"]
    res = ""; n = num
    for i in range(len(val)):
        while n >= val[i]: res += syb[i]; n -= val[i]
    steps = f"Subtract symbol value until 0 (input: {num})."
    return res, steps

def from_roman(s):
    rom = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    prev = 0; total = 0; seq = []
    for char in reversed(s.upper()):
        val = rom.get(char,0)
        if val<prev: total-=val
        else: total+=val
        prev=val
        seq.append((char,val,total))
    steps = f"Right-to-left: Add; if smaller before larger, subtract ({[(c,v) for c,v,t in seq]})"
    return total, steps

def to_chinese(num):
    digits = ['', '一','二','三','四','五','六','七','八','九']
    units = ['', '十', '百', '千']
    s, n = '', str(num)
    for i,d in enumerate(n[::-1]):
        if d!='0': s = digits[int(d)]+units[i]+s
    explain = f"Each digit → [Chinese numeral]+[unit], highest first."
    return s or '零', explain

def to_mayan(num):
    if num == 0: return '𝟘', 'Shell symbol for zero.'
    out = []
    n, original = num, num
    while n > 0:
        d = n % 20
        bars = '—'*(d//5); dots = '.'*(d%5); shell = '𝟘' if d == 0 else ''
        out.append(shell or bars+dots)
        n //= 20
    exp = f"Stacked base-20. Each group: bars=5, dots=1 (input: {original})"
    return ' | '.join(out[::-1]), exp

def fake_to_yoruba(num):
    s = f"{num} (simplified demo)"
    exp = "Prototype: just appends number and Yoruba label."
    return s, exp

if page == MENU[0]:
    st.header("Numeral System Converter")
    c1, c2 = st.columns([2,2])
    with c1:
        direction = st.radio("Direction", ["Arabic → System", "System → Arabic"])
        sys = st.selectbox("Numeral System", ["Roman","Chinese","Mayan","Yoruba"])
    with c2:
        if direction=="Arabic → System":
            n = st.number_input("Enter Arabic number", min_value=1, max_value=3999, step=1)
            convert = st.button("Convert")
            if convert:
                if sys=="Roman":
                    out, exp = to_roman(int(n))
                elif sys=="Chinese":
                    out, exp = to_chinese(int(n))
                elif sys=="Mayan":
                    out, exp = to_mayan(int(n))
                else:
                    out, exp = fake_to_yoruba(int(n))
                st.success(out)
                st.caption(exp)
        else:
            sysnum = st.text_input("Enter system numeral")
            convert_back = st.button("Convert to Arabic")
            if convert_back:
                if sys == "Roman":
                    output, exp = from_roman(sysnum)
                    st.success(output)
                    st.caption(exp)
                else:
                    st.info("Reverse conversion not implemented in prototype.")

elif page == MENU[1]:
    st.header("Numeral System Library")
    with st.expander("Roman Numerals"):
        st.write("""
**Short history:** Used in Ancient Rome and medieval Europe, Roman numerals are now found on clocks, outlines, and more.

**Base structure:** Decimal (base-10); symbols I, V, X, L, C, D, M.

**Formation:** Numbers combine symbols in additive (VII=7) and subtractive patterns (IX=9).

**Examples:**
- 4 → IV
- 19 → XIX
- 2023 → MMXXIII
""")
        st.markdown("[Learn more](https://en.wikipedia.org/wiki/Roman_numerals)")
    with st.expander("Chinese Numerals"):
        st.write("""
**Short history:** Used in China for two millennia, still present in finance and calligraphy.

**Base structure:** Decimal (base-10); characters for units (一, 十, 百, 千...)

**Formation:** Layer digits with unit characters, most significant first. E.g., 三十四 = 30 + 4.

**Examples:**
- 7 → 七
- 34 → 三十四
- 512 → 五百一十二
""")
        st.markdown("[Learn more](https://en.wikipedia.org/wiki/Chinese_numerals)")
    with st.expander("Mayan Numerals"):
        st.write("""
**Short history:** Developed by Maya civilization (Mesoamerica, 1st millennium CE); used for calendars and astronomy.

**Base structure:** Vigesimal (base-20); dots=1, bars=5, shell=0.

**Formation:** Numbers stacked vertically: lowest order at the bottom, each layer is 20× higher.

**Examples:**
- 0 → 𝟘 (shell)
- 7 → —..
- 23 → . | ...
""")
        st.markdown("[Learn more](https://en.wikipedia.org/wiki/Maya_numerals)")
    with st.expander("Yoruba Numerals"):
        st.write("""
**Short history:** Used by the Yoruba people of West Africa. Notable for unique counting logic with subtractions from multiples of 20.

**Base structure:** Vigesimal (base-20).

**Formation:** Build numbers with 20s as anchors, often subtracting to form values (e.g., 45 as 50-5).

**Examples:**
- 20: ogún
- 45: ogójì ará marún
- 80: ogójì (4×20)
""")
        st.markdown("[Learn more](https://en.wikipedia.org/wiki/Yoruba_numerals)")

else:
    st.header("Puzzles")
    st.markdown("**1. What is the Roman numeral after XLIX?**")
    with st.expander("Show answer"):
        st.write("L (50)")
    st.markdown("**2. Mayan bar-dot: What does —... represent?**")
    with st.expander("Show answer"):
        st.write("8 (one bar, three dots)")
    st.info("More logic puzzles coming soon.")
