
import streamlit as st
from pathlib import Path
from password_logic import PasswordGenerator

st.set_page_config(
    page_title="VaultKey | Password Security",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load CSS
css_path = Path(__file__).parent / "style.css"

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text()}</style>",
        unsafe_allow_html=True
    )

# Initialize session state
if "password_history" not in st.session_state:
    st.session_state.password_history = []

if "password_result" not in st.session_state:
    st.session_state.password_result = None

if "confirm_clear_history" not in st.session_state:
    st.session_state.confirm_clear_history = False

# Keep compatibility with history entries from the older version
st.session_state.password_history = [
    {"password": entry, "visible": False}
    if isinstance(entry, str) else entry
    for entry in st.session_state.password_history
]

# Header
st.markdown("""
<div class="hero">
    <div class="eyebrow">✦ PERSONAL SECURITY WORKSPACE</div>
    <h1>Meet <span>VaultKey.</span></h1>
    <p>Strong passwords. Smarter protection. Complete control.</p>
</div>
""", unsafe_allow_html=True)

# Main layout
settings, overview = st.columns([1.35, 0.85], gap="large")

with settings:
    st.markdown("### ⚙ Password Studio")
    st.caption("Configure your password requirements.")

    preset = st.selectbox(
        "Choose a password preset",
        ["Custom", "Balanced", "Strong", "Maximum Security"]
    )

    presets = {
        "Balanced": (12, True, True, True, False),
        "Strong": (20, True, True, True, True),
        "Maximum Security": (32, True, True, True, True)
    }

    defaults = presets.get(
        preset, (16, True, True, True, True)
    )

    length = st.slider(
        "Password Length", 4, 64, defaults[0],
        key=f"length_{preset}"
    )

    st.markdown("**Character composition**")

    col1, col2 = st.columns(2)

    with col1:
        uppercase = st.checkbox(
            "Uppercase (A-Z)", defaults[1],
            key=f"upper_{preset}"
        )
        numbers = st.checkbox(
            "Numbers (0-9)", defaults[3],
            key=f"numbers_{preset}"
        )

    with col2:
        lowercase = st.checkbox(
            "Lowercase (a-z)", defaults[2],
            key=f"lower_{preset}"
        )
        symbols = st.checkbox(
            "Special symbols", defaults[4],
            key=f"symbols_{preset}"
        )

    exclude_ambiguous = st.checkbox(
        "Exclude ambiguous characters (0, O, 1, l, I)"
    )

    count = st.number_input(
        "Number of passwords",
        min_value=1,
        max_value=20,
        value=1,
        step=1
    )

    st.markdown(
        f'<div class="config-summary">'
        f'<b>{length}</b> characters · '
        f'<b>{int(count)}</b> password(s)</div>',
        unsafe_allow_html=True
    )

    generate = st.button(
        "🔐 Generate Secure Passwords",
        use_container_width=True
    )

with overview:
    st.markdown("### 🛡 Security Center")

    st.markdown("""
    <div class="feature-card">
        <span>01 / RANDOMNESS</span>
        <h3>Secure by Design</h3>
        <p>Cryptographically secure generation using Python secrets.</p>
    </div>
    <div class="feature-card">
        <span>02 / FLEXIBILITY</span>
        <h3>Fully Customizable</h3>
        <p>Control length, character types and ambiguous characters.</p>
    </div>
    <div class="feature-card">
        <span>03 / HISTORY</span>
        <h3>Private History</h3>
        <p>Reveal passwords only when you need to see them.</p>
    </div>
    """, unsafe_allow_html=True)

# Generate passwords
if generate:
    if not any([uppercase, lowercase, numbers, symbols]):
        st.error("Select at least one character category.")
    else:
        try:
            generator = PasswordGenerator(
                length, uppercase, lowercase, numbers,
                symbols, exclude_ambiguous
            )

            passwords = generator.generate_multiple_passwords(
                int(count)
            )

            entropy, strength = generator.analyze_strength()

            st.session_state.password_result = {
                "passwords": passwords,
                "entropy": entropy,
                "strength": strength
            }

            # Store passwords as hidden history entries
            for password in passwords:
                st.session_state.password_history.append({
                    "password": password,
                    "visible": False
                })

            # Keep only the latest 20 passwords
            st.session_state.password_history = (
                st.session_state.password_history[-20:]
            )

        except (ValueError, TypeError) as error:
            st.error(str(error))

# Latest generation results
result = st.session_state.password_result

if result:
    st.divider()
    st.markdown("### ✨ Latest Generated Passwords")

    for index, password in enumerate(
        result["passwords"], start=1
    ):
        st.markdown(f"**Password {index}**")
        st.code(password, language=None)

    st.markdown("### 📊 Security Analysis")

    metric1, metric2 = st.columns(2)

    with metric1:
        st.metric(
            "Estimated Entropy",
            f'{result["entropy"]:.2f} bits'
        )

    with metric2:
        st.metric(
            "Strength Classification",
            result["strength"]
        )

    st.progress(
        min(result["entropy"] / 128, 1.0)
    )

    st.caption(
        "Progress represents estimated pool-based entropy "
        "relative to a 128-bit reference, not a probability "
        "of security or a guarantee."
    )

# Password history
st.divider()
st.markdown("### 🕘 Password History")

history = st.session_state.password_history

st.caption(
    f"{len(history)} of 20 recent passwords stored in this session."
)

if history:
    for display_index, entry in enumerate(reversed(history), start=1):
        underlying_index = len(history) - display_index
        password = entry["password"]

        st.markdown(f"**History entry {display_index}**")

        if entry["visible"]:
            st.code(password, language=None)
            button_label = "🙈 Hide Password"
        else:
            st.code("•" * len(password), language=None)
            button_label = "👁 Reveal Password"

        if st.button(
            button_label,
            key=f"history_toggle_{underlying_index}"
        ):
            entry["visible"] = not entry["visible"]
            st.rerun()

    st.divider()

    # Clear history confirmation
    if not st.session_state.confirm_clear_history:
        if st.button("🗑 Clear Password History"):
            st.session_state.confirm_clear_history = True
            st.rerun()

    else:
        st.warning(
            "Are you sure you want to permanently clear "
            "all password history from this session?"
        )

        confirm_col, cancel_col = st.columns(2)

        with confirm_col:
            if st.button("Yes, Clear History", type="primary"):
                st.session_state.password_history = []
                st.session_state.password_result = None
                st.session_state.confirm_clear_history = False
                st.rerun()

        with cancel_col:
            if st.button("Cancel"):
                st.session_state.confirm_clear_history = False
                st.rerun()

else:
    st.info("No password history yet. Generate a password to begin.")

# Footer
st.markdown("""
<div class="footer">
    VAULTKEY · BUILT WITH PYTHON AND STREAMLIT
</div>
""", unsafe_allow_html=True)
