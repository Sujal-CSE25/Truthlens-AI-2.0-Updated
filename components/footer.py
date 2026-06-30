"""TruthLens AI 2.0 — Premium Footer."""
import streamlit as st


def render_footer():
    st.markdown('<div class="footer-wrap">', unsafe_allow_html=True)

    f1, f2, f3, f4 = st.columns([2, 1.2, 1.2, 1.2])

    with f1:
        st.markdown(
            """
            <div class="footer-brand-name">TruthLens AI</div>
            <div class="footer-brand-desc">
              A production-grade multi-agent misinformation and deepfake
              verification platform. Built by Team HackManthan, DDUGU Gorakhpur.
            </div>
            <div class="footer-contact">
              <div>team@truthlens.ai</div>
              <div>DDUGU Gorakhpur, UP, India</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with f2:
        st.markdown('<div class="footer-heading">Platform</div>', unsafe_allow_html=True)
        for item in ["Text Detection", "Image Forensics", "Document Verify", "Analytics", "Dashboard"]:
            st.markdown(f'<div class="footer-link-item">{item}</div>', unsafe_allow_html=True)

    with f3:
        st.markdown('<div class="footer-heading">System</div>', unsafe_allow_html=True)
        for item in ["Architecture", "6-Agent Pipeline", "RAG Evidence", "Explainability", "Continuous Learning"]:
            st.markdown(f'<div class="footer-link-item">{item}</div>', unsafe_allow_html=True)

    with f4:
        st.markdown('<div class="footer-heading">Team</div>', unsafe_allow_html=True)
        for item in ["Sujal Kumar Patwa", "Aayush Mani Tripathi", "Om Narayan", "Ritesh Kumar Gautam"]:
            st.markdown(f'<div class="footer-link-item">{item}</div>', unsafe_allow_html=True)

    st.markdown(
        """
          <div class="footer-bottom">
            <div class="footer-copy">&copy; 2025 TruthLens AI &mdash; Team HackManthan, DDUGU Gorakhpur. All rights reserved.</div>
            <div class="footer-team">Built for HackManthan &middot; Powered by Gemini 2.0</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
