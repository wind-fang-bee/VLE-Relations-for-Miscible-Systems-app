import streamlit as st

# --- 页面设置 ---
st.set_page_config(page_title="Ch6-2: 互溶系统VLE关系式", layout="centered")

# --- 侧边栏：老师模式 ---
st.sidebar.title("🔧 调试设置")
unlock_all = st.sidebar.checkbox("我是老师 (一键解锁所有关卡)", value=False)

# --- 初始化状态 ---
if 'level_vle' not in st.session_state:
    st.session_state.level_vle = 1 
if 'q_status_vle' not in st.session_state:
    st.session_state.q_status_vle = {} 

# --- 核心函数 ---
def create_question(q_id, q_text, options, correct_idx, recall_title, recall_content):
    st.markdown(f"#### Q{q_id}: {q_text}")
    key = f"q_{q_id}_vle"
    user_choice = st.radio("请选择：", options, key=key, index=None)
    submit = st.button(f"提交 Q{q_id}", key=f"btn_{q_id}_vle")
    
    is_correct = False
    if submit and user_choice:
        if options.index(user_choice) == correct_idx:
            st.success("✅ 正确！")
            st.session_state.q_status_vle[q_id] = True
            is_correct = True
        else:
            st.error("❌ 错误")
            st.session_state.q_status_vle[q_id] = False
            with st.expander(f"💡 {recall_title} (点我补课)", expanded=True):
                st.info(recall_content)
    elif st.session_state.q_status_vle.get(q_id, False):
        st.success("✅ 已通过")
        is_correct = True
    st.markdown("---")
    return is_correct

# --- 标题区 ---
st.title("⚗️ 第六章 第2节：互溶系统的汽液平衡关系式")
st.write("起点总是 $\\hat{f}_i^V = \\hat{f}_i^L$。但如何计算这两个 f？我们有两条路线。")
st.info("🎯 **任务**：掌握活度系数法 (Gamma-Phi) 的完整公式及其简化形式。")

# ==========================================
# 关卡 1：两条路线 (Methodology) - 4题
# ==========================================
st.header("第一关：方法论的选择 🛤️")
st.caption("状态方程法 vs 活度系数法，选哪个？")

# Q1: 起点
q1_ok = create_question(
    q_id=1,
    q_text="所有 VLE 计算的共同起点是相平衡判据：",
    options=[
        "y_i = x_i",
        "P^V = P^L",
        "f_i^V (气相逸度) = f_i^L (液相逸度)",
        "H^V = H^L"
    ],
    correct_idx=2,
    recall_title="逸度相等",
    recall_content="**Fugacity Equality**\n\n"
                   "无论用什么方法，我们都是为了解这个方程：$\\hat{f}_i^V = \\hat{f}_i^L$。"
)

# Q2: 状态方程法 (EOS Method)
q2_ok = create_question(
    q_id=2,
    q_text="**状态方程法 (phi-phi 法)**：气相和液相都用逸度系数 $\\hat{\\phi}_i$ 来表示。即 $y_i P \\hat{\\phi}_i^V = x_i P \\hat{\\phi}_i^L$。这种方法主要适用于：",
    options=[
        "低压下的极性液体（如乙醇-水）",
        "高压体系或包含超临界气体的体系（如烃类高压分离）",
        "电解质溶液",
        "常压蒸馏"
    ],
    correct_idx=1,
    recall_title="高压首选",
    recall_content="**Symmetric Approach**\n\n"
                   "在接近临界点或高压下，气液差别变小，用同一个方程（如 SRK, PR）同时描述气液两相是最合理的。\n"
                   "而且高压下也没有合适的标准态给活度系数法用。"
)

# Q3: 活度系数法 (Activity Coeff Method)
q3_ok = create_question(
    q_id=3,
    q_text="**活度系数法 (gamma-phi 法)**：液相用 $\\gamma$ 表示，气相用 $\\phi$ 表示。这种方法最适合：",
    options=[
        "低压到中压下的非理想液体混合物（化工常见体系）",
        "临界点附近的计算",
        "纯气体的计算",
        "任何情况"
    ],
    correct_idx=0,
    recall_title="化工最常用",
    recall_content="**Asymmetric Approach**\n\n"
                   "对于大多数化工分离（常压/减压精馏），液体分子间作用力复杂（氢键等），用活度系数模型（Wilson, NRTL）描述液相非常准确。\n"
                   "气相则按非理想气体处理。"
)

# Q4: 为什么要有活度系数法？
q4_ok = create_question(
    q_id=4,
    q_text="为什么不干脆全用状态方程法？主要原因是：",
    options=[
        "状态方程太难算了",
        "通用的立方型状态方程 (如 PR) 在描述强极性液体的体积和混合行为时，往往不够准确",
        "活度系数法公式更简单",
        "为了增加考试难度"
    ],
    correct_idx=1,
    recall_title="EOS的短板",
    recall_content="**液体太复杂**\n\n"
                   "简单的 EOS（如 PR 方程）很难处理像水、乙醇这种强极性物质的液相密度和混合性质。\n"
                   "虽然现在有高级 EOS，但在传统工程中，活度系数法仍是处理极性液体的金标准。"
    )

# --- 判定 1 ---
if (q1_ok and q2_ok and q3_ok and q4_ok) or unlock_all:
    if st.session_state.level_vle < 2:
        st.session_state.level_vle = 2
    st.success("🎉 第一关通关！\n总结：\n- 高压/烃类 -> EOS法 (phi-phi)\n- 低压/极性 -> 活度法 (gamma-phi)")
else:
    st.warning("🔒 下一关已锁定。")

# ==========================================
# 关卡 2：公式拆解 (Deconstruction)
# ==========================================
if st.session_state.level_vle >= 2 or unlock_all:
    st.header("第二关：活度系数法详解 🧩")
    st.caption("公式：$\\hat{f}_i^V = \\hat{f}_i^L$。让我们把它拆开看。")

    # Q5: 气相部分
    q5_ok = create_question(
        q_id=5,
        q_text="在活度系数法中，**气相逸度** $\\hat{f}_i^V$ 通常表示为：",
        options=[
            "y_i P",
            "y_i P * phi_i_sat",
            "y_i P * phi_hat_i (混合物逸度系数)",
            "x_i gamma_i"
        ],
        correct_idx=2,
        recall_title="气相非理想性",
        recall_content="**Vapor Phase**\n\n"
                   "$\\hat{f}_i^V = y_i \\hat{\\phi}_i P$。\n"
                   "这里的 $\\hat{\\phi}_i$ 是组分 i 在气相混合物中的逸度系数，通常用 Virial 方程或 SRK/PR 方程计算。"
    )

    # Q6: 液相部分 (标准态)
    q6_ok = create_question(
        q_id=6,
        q_text="在活度系数法中，**液相逸度** $\\hat{f}_i^L$ 表示为 $x_i \\gamma_i f_i^\\circ$。通常选取的标准态逸度 $f_i^\\circ$ 是：",
        options=[
            "1 bar",
            "系统温度 T，压力 P 下的纯液体逸度",
            "亨利常数",
            "临界压力"
        ],
        correct_idx=1,
        recall_title="LR 标准态",
        recall_content="**纯液体的逸度**\n\n"
                   "对于可冷凝组分，我们选择同温、同压下的纯液体作为标准态。\n"
                   "所以 $\\hat{f}_i^L = x_i \\gamma_i f_i^L(T, P)$。"
    )

    if (q5_ok and q6_ok) or unlock_all:
        if st.session_state.level_vle < 3:
            st.session_state.level_vle = 3
        st.success("🎉 第二关通关！左右两边都对上了，接下来看细节修正。")
    else:
        st.warning("🔒 最终关已锁定。")

# ==========================================
# 关卡 3：严格形式与简化 (Rigorous vs Simplified)
# ==========================================
if st.session_state.level_vle >= 3 or unlock_all:
    st.header("第三关：从严格到简化 📉")
    st.caption("完整的公式很长，但工程上常用简化版。")

    # Q7: Poynting 因子
    q7_ok = create_question(
        q_id=7,
        q_text="严格公式中包含 Poynting 因子 $\\exp(\\frac{V_i^L(P - P_i^{sat})}{RT})$。这一项的作用是：",
        options=[
            "修正气相的非理想性",
            "将纯液体标准态逸度从饱和压力 P_sat 修正到系统压力 P",
            "修正活度系数模型的误差",
            "单位换算"
        ],
        correct_idx=1,
        recall_title="压力修正",
        recall_content="**Pressure Correction**\n\n"
                   "我们要的是 $f_i^L(T, P)$，但我们查表只能查到饱和下的 $f_i^L(T, P_i^{sat}) \\approx P_i^{sat}$。\n"
                   "液体不可压缩，逸度随压力的变化就是 $\\int V dP$。\n"
                   "这就是 Poynting 因子，通常接近 1，除非压力很高。"
    )

    # Q8: 修正的 Raoult 定律
    q8_ok = create_question(
        q_id=8,
        q_text="在中低压下，假设气相是理想气体 ($\\phi=1$)，忽略 Poynting 因子，公式简化为**修正的 Raoult 定律**：",
        options=[
            "y_i P = x_i P_i_sat",
            "y_i P = x_i gamma_i P_i_sat",
            "y_i P = x_i H_i",
            "P = Σ x_i P_i_sat"
        ],
        correct_idx=1,
        recall_title="最常用的公式",
        recall_content="**Modified Raoult's Law**\n\n"
                   "$y_i P = x_i \\gamma_i P_i^{sat}$\n"
                   "这是本章计算题出现频率最高的公式。\n"
                   "- 左边：理想气体分压\n"
                   "- 右边：非理想溶液修正后的拉乌尔定律"
    )

    if (q7_ok and q8_ok) or unlock_all:
        st.success("🏆 全通关！\n\n"
                   "**最终完整公式**：\n"
                   "$y_i \\hat{\\phi}_i P = x_i \\gamma_i P_i^{sat} \\phi_i^{sat} \\text{Poynting}$\n\n"
                   "**最常用简化 (Modified Raoult)**：\n"
                   "$y_i P = x_i \\gamma_i P_i^{sat}$")
