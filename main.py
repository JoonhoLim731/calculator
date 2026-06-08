import streamlit as st
import math
import time

# ─── 페이지 설정 ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SIX SEVEN Calculator",
    page_icon="🔢",
    layout="centered",
)

# ─── CSS 스타일 ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&family=VT323&display=swap');

:root {
    --bg: #0a0a0f;
    --panel: #111118;
    --border: #2a2a3a;
    --accent: #00ffc8;
    --accent2: #ff4f7b;
    --accent3: #ffe600;
    --text: #e0e0f0;
    --dim: #555577;
}

html, body, [class*="css"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Share Tech Mono', monospace !important;
}

.stApp {
    background: var(--bg) !important;
    background-image:
        radial-gradient(ellipse at 20% 50%, rgba(0,255,200,0.04) 0%, transparent 60%),
        radial-gradient(ellipse at 80% 20%, rgba(255,79,123,0.04) 0%, transparent 60%);
}

h1, h2, h3 {
    font-family: 'Orbitron', monospace !important;
    color: var(--accent) !important;
    letter-spacing: 0.05em;
    text-shadow: 0 0 20px rgba(0,255,200,0.4);
}

.calc-display {
    background: #050508;
    border: 1px solid var(--accent);
    border-radius: 4px;
    padding: 20px 24px;
    margin-bottom: 20px;
    box-shadow: 0 0 30px rgba(0,255,200,0.1), inset 0 0 20px rgba(0,0,0,0.5);
    font-family: 'VT323', monospace;
    font-size: 2.2rem;
    color: var(--accent);
    text-align: right;
    letter-spacing: 0.05em;
    min-height: 70px;
    word-break: break-all;
}

.result-display {
    background: #050508;
    border: 1px solid var(--accent2);
    border-radius: 4px;
    padding: 16px 24px;
    margin-top: 10px;
    font-family: 'VT323', monospace;
    font-size: 2.8rem;
    color: var(--accent2);
    text-align: right;
    text-shadow: 0 0 15px rgba(255,79,123,0.5);
    min-height: 70px;
}

.section-label {
    font-family: 'Orbitron', monospace;
    font-size: 0.65rem;
    color: var(--dim);
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 6px;
}

/* Streamlit widget overrides */
.stSelectbox > div > div,
.stNumberInput > div > div > input,
.stTextInput > div > div > input {
    background: var(--panel) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    font-family: 'Share Tech Mono', monospace !important;
    border-radius: 4px !important;
}

.stButton > button {
    width: 100%;
    background: var(--panel) !important;
    border: 1px solid var(--border) !important;
    color: var(--accent) !important;
    font-family: 'Orbitron', monospace !important;
    font-size: 0.75rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.1em !important;
    border-radius: 4px !important;
    padding: 10px 8px !important;
    transition: all 0.2s !important;
}

.stButton > button:hover {
    border-color: var(--accent) !important;
    box-shadow: 0 0 15px rgba(0,255,200,0.25) !important;
    color: #fff !important;
    background: rgba(0,255,200,0.08) !important;
}

.btn-calc > .stButton > button {
    background: rgba(0,255,200,0.12) !important;
    border-color: var(--accent) !important;
    font-size: 1rem !important;
}

.btn-danger > .stButton > button {
    border-color: var(--accent2) !important;
    color: var(--accent2) !important;
}

.error-msg {
    color: var(--accent2);
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.9rem;
    padding: 8px 12px;
    border-left: 3px solid var(--accent2);
    background: rgba(255,79,123,0.08);
    margin-top: 8px;
}

.info-box {
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 14px 18px;
    background: var(--panel);
    font-size: 0.82rem;
    color: var(--dim);
    line-height: 1.8;
    margin-top: 10px;
}

.info-box span {
    color: var(--accent3);
}

/* ── SIX SEVEN 애니메이션 ───────────────────────────────────────────────── */
@keyframes glitch {
    0%   { text-shadow: 2px 0 #ff0000, -2px 0 #00ffff; transform: translate(0); }
    20%  { text-shadow: -3px 0 #ff0000, 3px 0 #00ffff; transform: translate(-3px, 1px) skewX(-2deg); }
    40%  { text-shadow: 3px 0 #ff0000, -3px 0 #00ffff; transform: translate(3px, -1px) skewX(2deg); }
    60%  { text-shadow: -2px 0 #ff0000, 2px 0 #00ffff; transform: translate(-2px); }
    80%  { text-shadow: 2px 0 #ff0000, -2px 0 #00ffff; transform: translate(2px, 1px); }
    100% { text-shadow: 2px 0 #ff0000, -2px 0 #00ffff; transform: translate(0); }
}

@keyframes scanline {
    0%   { background-position: 0 0; }
    100% { background-position: 0 100px; }
}

@keyframes fadeInScale {
    0%   { opacity: 0; transform: scale(0.6) rotate(-5deg); }
    60%  { opacity: 1; transform: scale(1.08) rotate(1deg); }
    100% { opacity: 1; transform: scale(1) rotate(0deg); }
}

@keyframes fadeOut {
    0%   { opacity: 1; }
    80%  { opacity: 1; }
    100% { opacity: 0; pointer-events: none; }
}

@keyframes neonPulse {
    0%, 100% { box-shadow: 0 0 40px #ff4f7b, 0 0 80px #ff4f7b, inset 0 0 40px rgba(255,79,123,0.2); }
    50%       { box-shadow: 0 0 80px #ffe600, 0 0 160px #ff4f7b, inset 0 0 60px rgba(255,230,0,0.2); }
}

@keyframes letterBounce {
    0%   { transform: translateY(0) scale(1); }
    30%  { transform: translateY(-20px) scale(1.1); }
    60%  { transform: translateY(5px) scale(0.95); }
    100% { transform: translateY(0) scale(1); }
}

.six-seven-overlay {
    position: fixed;
    inset: 0;
    z-index: 9999;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    background: rgba(0, 0, 0, 0.92);
    animation: fadeOut 5s ease forwards;
}

.six-seven-overlay::before {
    content: '';
    position: absolute;
    inset: 0;
    background: repeating-linear-gradient(
        0deg,
        rgba(0,0,0,0.15) 0px,
        rgba(0,0,0,0.15) 1px,
        transparent 1px,
        transparent 3px
    );
    animation: scanline 0.5s linear infinite;
    pointer-events: none;
}

.six-seven-box {
    border: 3px solid #ff4f7b;
    border-radius: 12px;
    padding: 50px 80px;
    text-align: center;
    animation: fadeInScale 0.5s cubic-bezier(0.34, 1.56, 0.64, 1) forwards,
               neonPulse 1.5s ease-in-out infinite;
    background: rgba(10, 5, 15, 0.95);
    position: relative;
}

.six-seven-title {
    font-family: 'Orbitron', monospace;
    font-size: clamp(1rem, 3vw, 1.4rem);
    color: var(--accent3);
    letter-spacing: 0.4em;
    text-transform: uppercase;
    margin-bottom: 20px;
    opacity: 0.85;
}

.six-seven-text {
    font-family: 'VT323', monospace;
    font-size: clamp(5rem, 18vw, 10rem);
    color: #fff;
    line-height: 1;
    animation: glitch 0.3s infinite;
    display: flex;
    gap: 0.15em;
    justify-content: center;
}

.six-seven-text .letter {
    display: inline-block;
}

.six-seven-text .letter:nth-child(1) { animation: letterBounce 0.6s 0.1s ease both, glitch 0.3s infinite; color: #ffe600; }
.six-seven-text .letter:nth-child(2) { animation: letterBounce 0.6s 0.2s ease both, glitch 0.35s 0.1s infinite; color: #ff4f7b; }
.six-seven-text .letter:nth-child(3) { animation: letterBounce 0.6s 0.3s ease both, glitch 0.3s 0.05s infinite; color: #00ffc8; }
.six-seven-text .letter:nth-child(4) { animation: letterBounce 0.6s 0.4s ease both, glitch 0.38s infinite; color: #ffe600; }
.six-seven-text .letter:nth-child(5) { animation: letterBounce 0.6s 0.5s ease both, glitch 0.32s 0.15s infinite; color: #ff4f7b; }
.six-seven-text .letter:nth-child(6) { animation: letterBounce 0.6s 0.6s ease both, glitch 0.28s 0.08s infinite; color: #00ffc8; }
.six-seven-text .letter:nth-child(7) { animation: letterBounce 0.6s 0.7s ease both, glitch 0.35s 0.12s infinite; color: #fff; }

.six-seven-sub {
    font-family: 'Share Tech Mono', monospace;
    font-size: 1.1rem;
    color: var(--dim);
    margin-top: 24px;
    letter-spacing: 0.15em;
}

.six-seven-sub em {
    color: var(--accent);
    font-style: normal;
}

.countdown-bar {
    width: 100%;
    height: 3px;
    background: var(--border);
    margin-top: 28px;
    border-radius: 2px;
    overflow: hidden;
    position: relative;
}

.countdown-bar::after {
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(90deg, var(--accent), var(--accent2), var(--accent3));
    animation: countdown 5s linear forwards;
    transform-origin: left;
}

@keyframes countdown {
    from { transform: scaleX(1); }
    to   { transform: scaleX(0); }
}
</style>
""", unsafe_allow_html=True)

# ─── 세션 상태 초기화 ─────────────────────────────────────────────────────────
if "result" not in st.session_state:
    st.session_state.result = None
if "error" not in st.session_state:
    st.session_state.error = None
if "expr_str" not in st.session_state:
    st.session_state.expr_str = ""
if "show_67" not in st.session_state:
    st.session_state.show_67 = False

# ─── 헤더 ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; padding: 10px 0 30px;">
    <div style="font-family:'Orbitron',monospace; font-size:0.65rem; letter-spacing:0.4em; color:#555577; margin-bottom:8px;">SCIENTIFIC</div>
    <h1 style="margin:0; font-size:2rem; line-height:1;">LOG · EXP · CALCULATOR</h1>
    <div style="font-family:'Share Tech Mono',monospace; font-size:0.75rem; color:#555577; margin-top:6px; letter-spacing:0.1em;">POWERED BY PYTHON · STREAMLIT</div>
</div>
""", unsafe_allow_html=True)

# ─── SIX SEVEN 애니메이션 트리거 ─────────────────────────────────────────────
if st.session_state.show_67:
    st.markdown("""
    <div class="six-seven-overlay" id="sixsevenOverlay">
        <div class="six-seven-box">
            <div class="six-seven-title">⚠ &nbsp; ALERT &nbsp; ⚠</div>
            <div class="six-seven-text">
                <span class="letter">S</span><span class="letter">I</span><span class="letter">X</span>
                <span class="letter"> </span>
                <span class="letter">S</span><span class="letter">E</span><span class="letter">V</span><span class="letter">E</span><span class="letter">N</span>
            </div>
            <div class="six-seven-sub">결과값 = <em>67</em> · SIX SEVEN 감지됨</div>
            <div class="countdown-bar"></div>
        </div>
    </div>
    <script>
        setTimeout(function() {
            var el = document.getElementById('sixsevenOverlay');
            if (el) el.remove();
        }, 5000);
    </script>
    """, unsafe_allow_html=True)
    # 5초 후 자동으로 세션 상태 초기화 (재렌더링 없이)
    st.session_state.show_67 = False

# ─── 탭 구성 ─────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs(["🔢 로그", "📈 지수", "📊 상용로그", "🧮 고급"])

# ─── 공통 함수 ────────────────────────────────────────────────────────────────
def check_and_display(result_val, expr_label=""):
    """결과를 세션에 저장하고 67 체크"""
    st.session_state.result = result_val
    st.session_state.expr_str = expr_label
    st.session_state.error = None
    try:
        if abs(result_val - 67) < 1e-9:
            st.session_state.show_67 = True
    except Exception:
        pass

def show_result_box():
    if st.session_state.error:
        st.markdown(f'<div class="error-msg">⚠ {st.session_state.error}</div>', unsafe_allow_html=True)
    elif st.session_state.result is not None:
        st.markdown('<div class="section-label">결과</div>', unsafe_allow_html=True)
        val = st.session_state.result
        # 정수면 정수로 표시
        if isinstance(val, float) and val.is_integer():
            display_val = f"{int(val)}"
        else:
            display_val = f"{val:.10g}"
        expr = st.session_state.expr_str
        st.markdown(f"""
        <div style="font-family:'Share Tech Mono',monospace; font-size:0.8rem; color:#555577; margin-bottom:4px;">{expr}</div>
        <div class="result-display">{display_val}</div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 · 로그 (임의 밑)
# ══════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown('<div class="section-label">자연로그 / 임의 밑 로그</div>', unsafe_allow_html=True)
    
    col_a, col_b = st.columns(2)
    with col_a:
        log_x = st.number_input("진수 (x)", value=math.e, format="%.6f", key="log_x")
    with col_b:
        log_base = st.number_input("밑 (base) — 비워두면 자연로그(e)", value=math.e, format="%.6f", key="log_base")

    st.markdown('<div class="section-label">계산 모드</div>', unsafe_allow_html=True)
    log_mode = st.selectbox("", ["자연로그 ln(x)", "임의 밑 log_b(x)"], key="log_mode", label_visibility="collapsed")

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([2, 1, 1])
    with c1:
        with st.container():
            st.markdown('<div class="btn-calc">', unsafe_allow_html=True)
            calc_btn = st.button("▶ 계산", key="btn_log")
            st.markdown('</div>', unsafe_allow_html=True)
    with c2:
        clear_btn = st.button("CLR", key="clr_log")

    if calc_btn:
        try:
            if log_x <= 0:
                raise ValueError("진수(x)는 0보다 커야 합니다.")
            if log_mode == "자연로그 ln(x)":
                res = math.log(log_x)
                check_and_display(res, f"ln({log_x:.6g})")
            else:
                if log_base <= 0 or log_base == 1:
                    raise ValueError("밑(base)은 0보다 크고 1이 아니어야 합니다.")
                res = math.log(log_x, log_base)
                check_and_display(res, f"log_{log_base:.6g}({log_x:.6g})")
        except Exception as e:
            st.session_state.error = str(e)
            st.session_state.result = None

    if clear_btn:
        st.session_state.result = None
        st.session_state.error = None

    show_result_box()

    st.markdown("""
    <div class="info-box">
        <span>ln(x)</span> = 자연로그 (밑 e ≈ 2.71828…)<br>
        <span>log_b(x)</span> = 밑이 b인 로그 = ln(x) / ln(b)<br>
        조건: x &gt; 0, b &gt; 0, b ≠ 1
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 · 지수
# ══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-label">지수 계산</div>', unsafe_allow_html=True)

    exp_mode = st.selectbox("모드 선택", [
        "e^x  (자연지수)",
        "a^x  (임의 밑 지수)",
        "x^n  (거듭제곱)",
        "√x   (제곱근)",
        "x^(1/n)  (n제곱근)"
    ], key="exp_mode")

    col_e1, col_e2 = st.columns(2)
    with col_e1:
        exp_x = st.number_input("x 값", value=1.0, format="%.6f", key="exp_x")
    with col_e2:
        exp_n = st.number_input("n (지수 / 근 차수)", value=2.0, format="%.6f", key="exp_n")

    exp_a = st.number_input("밑 a (a^x 모드에서 사용)", value=2.0, format="%.6f", key="exp_a")

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns([3, 1])
    with c1:
        st.markdown('<div class="btn-calc">', unsafe_allow_html=True)
        calc_exp = st.button("▶ 계산", key="btn_exp")
        st.markdown('</div>', unsafe_allow_html=True)
    with c2:
        st.button("CLR", key="clr_exp", on_click=lambda: (
            setattr(st.session_state, 'result', None),
            setattr(st.session_state, 'error', None)
        ))

    if calc_exp:
        try:
            mode = exp_mode
            if "e^x" in mode:
                res = math.exp(exp_x)
                check_and_display(res, f"e^{exp_x:.6g}")
            elif "a^x" in mode:
                res = math.pow(exp_a, exp_x)
                check_and_display(res, f"{exp_a:.6g}^{exp_x:.6g}")
            elif "x^n" in mode:
                res = math.pow(exp_x, exp_n)
                check_and_display(res, f"{exp_x:.6g}^{exp_n:.6g}")
            elif "√x" in mode:
                if exp_x < 0:
                    raise ValueError("음수의 제곱근은 실수가 아닙니다.")
                res = math.sqrt(exp_x)
                check_and_display(res, f"√{exp_x:.6g}")
            elif "1/n" in mode:
                if exp_n == 0:
                    raise ValueError("n은 0이 될 수 없습니다.")
                res = exp_x ** (1 / exp_n)
                check_and_display(res, f"{exp_x:.6g}^(1/{exp_n:.6g})")
        except Exception as e:
            st.session_state.error = str(e)
            st.session_state.result = None

    show_result_box()

    st.markdown("""
    <div class="info-box">
        <span>e^x</span>: 자연지수함수 (e ≈ 2.71828)<br>
        <span>a^x</span>: 임의 밑 지수 (밑 a, 지수 x)<br>
        <span>x^n</span>: x의 n제곱<br>
        <span>√x</span>: 제곱근 (x ≥ 0)<br>
        <span>x^(1/n)</span>: n제곱근
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 3 · 상용로그
# ══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-label">상용로그 (밑 = 10)</div>', unsafe_allow_html=True)

    col_c1, col_c2 = st.columns(2)
    with col_c1:
        com_x = st.number_input("진수 x", value=100.0, format="%.6f", key="com_x")
    with col_c2:
        com_mode = st.selectbox("계산 유형", [
            "log₁₀(x)",
            "10^x",
            "로그의 덧셈  log(a) + log(b)",
            "로그의 뺄셈  log(a) - log(b)",
            "로그의 지수  n × log(x)"
        ], key="com_mode")

    col_c3, col_c4 = st.columns(2)
    with col_c3:
        com_a = st.number_input("a 값", value=10.0, format="%.6f", key="com_a")
    with col_c4:
        com_b = st.number_input("b 값 / n 값", value=10.0, format="%.6f", key="com_b")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="btn-calc">', unsafe_allow_html=True)
    calc_com = st.button("▶ 계산", key="btn_com")
    st.markdown('</div>', unsafe_allow_html=True)

    if calc_com:
        try:
            mode = com_mode
            if "log₁₀(x)" in mode:
                if com_x <= 0:
                    raise ValueError("x > 0 이어야 합니다.")
                res = math.log10(com_x)
                check_and_display(res, f"log₁₀({com_x:.6g})")
            elif "10^x" in mode:
                res = 10 ** com_x
                check_and_display(res, f"10^{com_x:.6g}")
            elif "덧셈" in mode:
                if com_a <= 0 or com_b <= 0:
                    raise ValueError("a, b > 0 이어야 합니다.")
                res = math.log10(com_a) + math.log10(com_b)
                check_and_display(res, f"log({com_a:.6g}) + log({com_b:.6g})")
            elif "뺄셈" in mode:
                if com_a <= 0 or com_b <= 0:
                    raise ValueError("a, b > 0 이어야 합니다.")
                res = math.log10(com_a) - math.log10(com_b)
                check_and_display(res, f"log({com_a:.6g}) - log({com_b:.6g})")
            elif "지수" in mode:
                if com_x <= 0:
                    raise ValueError("x > 0 이어야 합니다.")
                res = com_b * math.log10(com_x)
                check_and_display(res, f"{com_b:.6g} × log({com_x:.6g})")
        except Exception as e:
            st.session_state.error = str(e)
            st.session_state.result = None

    show_result_box()

    st.markdown("""
    <div class="info-box">
        <span>log₁₀(x)</span> = 상용로그 (밑 10)<br>
        <span>log(a) + log(b)</span> = log(a × b)<br>
        <span>log(a) − log(b)</span> = log(a / b)<br>
        <span>n × log(x)</span> = log(xⁿ)
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 4 · 고급 (수식 직접 입력)
# ══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown('<div class="section-label">수식 직접 입력 (Python math 모듈 사용)</div>', unsafe_allow_html=True)
    
    expr_input = st.text_input(
        "수식",
        value="log(100, 10)",
        placeholder="예: log(1000, 10)  /  exp(4)  /  sqrt(49)  /  log10(1000)",
        key="expr_input",
        label_visibility="collapsed"
    )
    
    st.markdown("""
    <div class="info-box" style="margin-bottom:14px;">
        사용 가능 함수: <span>log(x, base)</span> · <span>log10(x)</span> · <span>log2(x)</span> · <span>exp(x)</span> · 
        <span>sqrt(x)</span> · <span>pow(a,b)</span> · <span>sin/cos/tan</span> · <span>pi</span> · <span>e</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="btn-calc">', unsafe_allow_html=True)
    calc_adv = st.button("▶ 계산", key="btn_adv")
    st.markdown('</div>', unsafe_allow_html=True)

    if calc_adv:
        try:
            # 안전한 네임스페이스
            safe_ns = {k: getattr(math, k) for k in dir(math) if not k.startswith('_')}
            safe_ns['__builtins__'] = {}
            res = eval(expr_input, safe_ns)
            if not isinstance(res, (int, float)):
                raise ValueError("수식의 결과가 숫자가 아닙니다.")
            check_and_display(float(res), expr_input)
        except Exception as e:
            st.session_state.error = f"계산 오류: {e}"
            st.session_state.result = None

    show_result_box()

# ─── 푸터 ────────────────────────────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center; font-family:'Share Tech Mono',monospace; font-size:0.7rem; color:#333355; letter-spacing:0.15em;">
    SIX SEVEN CALCULATOR · PYTHON + STREAMLIT · <span style="color:#00ffc8">결과가 67이면 특별한 일이 일어납니다</span>
</div>
""", unsafe_allow_html=True)
