"""TruthLens AI 2.0 — Premium Navbar (v3 blue deep-space style)."""
import streamlit as st

NAV_ITEMS = ["Home", "Detection", "Forensics", "Analytics", "Dashboard", "About"]


def render_navbar():
    # Invisible marker so CSS :has() can target this row
    st.markdown('<div class="nav-marker" style="display:none"></div>', unsafe_allow_html=True)

    col_brand, c1, c2, c3, c4, c5, c6, c_space = st.columns(
        [2.4, 0.95, 1.10, 1.10, 1.10, 1.35, 0.95, 0.4]
    )

    with col_brand:
        st.markdown(
            """
            <div style="display:flex;align-items:center;gap:10px;padding:14px 0 10px;">
              <div style="
                width:34px;height:34px;border-radius:9px;
                background:linear-gradient(135deg,#3B82F6,#8B5CF6);
                display:flex;align-items:center;justify-content:center;
                font-family:'Space Grotesk',sans-serif;font-size:15px;font-weight:800;color:#fff;
                box-shadow:0 0 24px rgba(59,130,246,0.40),0 4px 12px rgba(0,0,0,0.4);
                flex-shrink:0;
              ">T</div>
              <span style="
                font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:1.02rem;
                color:#F8FAFC;letter-spacing:-0.01em;
              ">TruthLens <span style="color:#60A5FA;">AI</span></span>
              <span style="
                font-size:0.55rem;font-weight:700;letter-spacing:0.10em;
                background:rgba(59,130,246,0.15);border:1px solid rgba(59,130,246,0.30);
                color:#60A5FA;padding:2px 7px;border-radius:4px;
              ">v2.0</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    current = st.session_state.get("page", "Home")

    for col, label in zip([c1, c2, c3, c4, c5, c6], NAV_ITEMS):
        with col:
            if current == label:
                st.markdown(
                    f'<div class="nav-active-item">{label}</div>',
                    unsafe_allow_html=True,
                )
            else:
                if st.button(label, key=f"nav_{label}", use_container_width=True):
                    st.session_state.page = label
                    st.rerun()

    st.markdown("<hr class='nav-separator'>", unsafe_allow_html=True)
