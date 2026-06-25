"""
BirdTI —— 鸟格测试
基于经典四色性格理论的趣味鸟类性格测试
纯 Streamlit 单页应用
"""

import streamlit as st
import pandas as pd

# =============================================================================
# PAGE CONFIG
# =============================================================================
st.set_page_config(
    page_title="BirdTI 鸟格测试",
    page_icon="🐦",
    layout="centered",
)

# =============================================================================
# CUSTOM CSS
# =============================================================================
st.markdown("""
<style>
    .main .block-container {
        max-width: 720px;
        padding-top: 1.5rem;
    }

    /* ---------- Welcome ---------- */
    .welcome-box {
        text-align: center;
        padding: 1rem 0 2rem 0;
    }
    .welcome-box h1 {
        font-size: 3.2rem;
        font-weight: 800;
        letter-spacing: 0.05em;
        margin-bottom: 0.3rem;
    }
    .welcome-box p {
        font-size: 1.05rem;
        color: #888;
    }

    /* ---------- Question card ---------- */
    .q-card {
        background: #fff;
        border-radius: 14px;
        padding: 1.2rem 1.5rem;
        margin-bottom: 0.6rem;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        border: 1px solid #f0f0f0;
    }
    .q-card .q-num {
        display: inline-block;
        background: #e8f0fe;
        color: #1a73e8;
        font-weight: 700;
        font-size: 0.8rem;
        padding: 2px 10px;
        border-radius: 12px;
        margin-bottom: 0.4rem;
    }
    .q-card .q-text {
        font-weight: 600;
        font-size: 1.05rem;
        margin-top: 0.3rem;
    }

    /* ---------- Result card ---------- */
    .result-card {
        background: linear-gradient(145deg, #fafbfc 0%, #eef1f5 100%);
        border-radius: 24px;
        padding: 2.2rem 1.8rem;
        text-align: center;
        margin: 1.2rem 0;
        box-shadow: 0 10px 40px rgba(0,0,0,0.08);
        border: 2px solid #e0e0e0;
    }
    .result-card .r-emoji {
        font-size: 4rem;
        margin-bottom: 0.3rem;
    }
    .result-card .r-bird {
        font-size: 2.8rem;
        font-weight: 800;
        color: #1e293b;
    }
    .result-card .r-colors {
        display: inline-block;
        margin-top: 0.3rem;
        padding: 4px 16px;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 600;
        background: #fff;
        color: #555;
        box-shadow: 0 1px 4px rgba(0,0,0,0.06);
    }
    .result-card .r-quote {
        font-size: 1.25rem;
        font-style: italic;
        color: #444;
        margin: 1.2rem 0;
        padding: 1rem 1.2rem;
        border-left: 5px solid #fbbf24;
        background: rgba(255,255,255,0.7);
        border-radius: 0 12px 12px 0;
        text-align: left;
    }
    .result-card .r-tags {
        font-size: 0.92rem;
        color: #777;
        line-height: 1.6;
    }

    /* ---------- Misc ---------- */
    .stButton > button {
        border-radius: 14px !important;
        font-weight: 700 !important;
        padding: 0.6rem 2.5rem !important;
        font-size: 1.05rem !important;
        transition: all 0.2s !important;
    }
    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 14px rgba(0,0,0,0.12) !important;
    }

    /* Radio labels more clickable */
    div[role="radiogroup"] label {
        padding: 0.35rem 0 !important;
        font-size: 0.97rem !important;
    }
</style>
""", unsafe_allow_html=True)

# =============================================================================
# DATA: 12 Questions
# =============================================================================
QUESTIONS = [
    {
        "id": 1,
        "question": "朋友聚会时，你通常会？",
        "A": "主动组织并带领大家玩游戏",
        "B": "安静观察，分析每个人的言行举止",
        "C": "成为全场焦点，讲笑话逗大家开心",
        "D": "默默帮忙准备食物，照顾大家的感受",
    },
    {
        "id": 2,
        "question": "工作中遇到一个紧急任务，你的第一反应是？",
        "A": "立刻行动，速战速决",
        "B": "先仔细分析风险，制定详细计划",
        "C": "召集大家头脑风暴，快速想出新点子",
        "D": "安抚团队情绪，确保大家步调一致",
    },
    {
        "id": 3,
        "question": "做重要决定时，你最依赖什么？",
        "A": "直觉和果断的判断力",
        "B": "数据和逻辑分析",
        "C": "灵感和创造力",
        "D": "大家的一致意见与和谐氛围",
    },
    {
        "id": 4,
        "question": "如果选择一种周末活动，你会选？",
        "A": "竞技运动，比如篮球或攀岩",
        "B": "拼图、解谜或密室逃脱",
        "C": "参加音乐节或热闹的派对",
        "D": "在家泡茶看书，享受宁静时光",
    },
    {
        "id": 5,
        "question": "别人对你的评价，最接近以下哪一项？",
        "A": "有领导力，做事雷厉风行",
        "B": "思维缜密，但有时过于较真",
        "C": "活泼开朗，总能给身边人带来欢乐",
        "D": "温和友善，让人如沐春风",
    },
    {
        "id": 6,
        "question": "面对 deadline 的巨大压力时，你倾向于？",
        "A": "集中精力一口气冲刺完成",
        "B": "严格按计划表逐一击破",
        "C": "靠灵光一闪用创意弯道超车",
        "D": "保持冷静，安抚周围人的焦虑情绪",
    },
    {
        "id": 7,
        "question": "出去旅行时，你更喜欢哪种方式？",
        "A": "勇闯无人区，探索未知的刺激",
        "B": "提前做好详细攻略，按计划逐项打卡",
        "C": "随性而行，和旅途中新认识的朋友一起冒险",
        "D": "找一个风景好的地方慢慢发呆放空",
    },
    {
        "id": 8,
        "question": "如果团队内部发生了冲突，你通常会？",
        "A": "直接出面拍板，快速平息争端",
        "B": "逐一分析双方对错，理性调解",
        "C": "用幽默化解尴尬，转移大家注意力",
        "D": "耐心倾听各方心声，寻找平衡点",
    },
    {
        "id": 9,
        "question": "选择一份工作时，你最看重什么？",
        "A": "权力和上升空间",
        "B": "稳定性和专业对口",
        "C": "有趣和创造性",
        "D": "和谐的团队氛围",
    },
    {
        "id": 10,
        "question": "收到一份意外的礼物时，你的反应是？",
        "A": "直接问对方「为什么突然送我东西？」",
        "B": "在心里分析对方送礼的动机和目的",
        "C": "开心得跳起来，立刻拍照发朋友圈",
        "D": "感动地感谢对方，用心珍藏这份心意",
    },
    {
        "id": 11,
        "question": "在社交场合遇到陌生人，你通常会？",
        "A": "主动上前攀谈，交换联系方式",
        "B": "先观察对方，等合适的时机再交流",
        "C": "自来熟，三分钟聊成多年老友",
        "D": "报以微笑，自然地融入群体之中",
    },
    {
        "id": 12,
        "question": "用一句话形容你的人生观，你选？",
        "A": "干就完了！",
        "B": "凡事预则立，不预则废。",
        "C": "人生苦短，必须性感！",
        "D": "岁月静好，知足常乐。",
    },
]

# Option letter → Color name
OPTION_COLOR = {"A": "Red", "B": "Blue", "C": "Yellow", "D": "Green"}

# Tie-breaking priority (higher index = wins ties)
COLOR_PRIORITY = ["Red", "Blue", "Yellow", "Green"]

# Display helpers
COLOR_LABEL = {
    "Red": "🔥 红色",
    "Blue": "💙 蓝色",
    "Yellow": "🌟 黄色",
    "Green": "🌿 绿色",
}

COLOR_SCORE_COLOR = {
    "Red": "#ef4444",
    "Blue": "#3b82f6",
    "Yellow": "#facc15",
    "Green": "#22c55e",
}

# =============================================================================
# DATA: Result mapping — 12 bird personalities
# =============================================================================
BIRD_MAP = {
    ("Red", "Blue"): {
        "bird": "海鸥",
        "emoji": "🕊️",
        "quote": "走，去码头整点薯条吧~",
        "tags": "自由散漫但内心戏极多 / 乐天派的细节控",
    },
    ("Red", "Yellow"): {
        "bird": "红隼",
        "emoji": "🦅",
        "quote": "你见到我最好吃的朋友了吗？",
        "tags": "热情好胜 / 活力四射的捕猎者心态",
    },
    ("Red", "Green"): {
        "bird": "柳莺",
        "emoji": "🌿",
        "quote": "姑娘可知小生的名字？",
        "tags": "浪漫多情 / 随和且讨人喜欢的社交达人",
    },
    ("Blue", "Red"): {
        "bird": "喜鹊",
        "emoji": "🪶",
        "quote": "来啊谁怕谁！",
        "tags": "表面严谨内心闷骚 / 理智与激情的矛盾体",
    },
    ("Blue", "Yellow"): {
        "bird": "伯劳",
        "emoji": "🦜",
        "quote": "师傅帮我烤俩串谢谢。",
        "tags": "毒舌锐利 / 追求完美的效率主义者",
    },
    ("Blue", "Green"): {
        "bird": "白鹡鸰",
        "emoji": "🐦",
        "quote": "你要来份冰激凌吗？",
        "tags": "治愈系细节控 / 严谨而温柔的默默陪伴者",
    },
    ("Yellow", "Red"): {
        "bird": "乌鸫",
        "emoji": "🎵",
        "quote": "天才音乐家。",
        "tags": "掌控全场 / 极具魅力的野心家与艺术家",
    },
    ("Yellow", "Blue"): {
        "bird": "红尾水鸲",
        "emoji": "💎",
        "quote": "蓝莓蓝莓~",
        "tags": "冷酷果断 / 目标明确的精密执行机器",
    },
    ("Yellow", "Green"): {
        "bird": "知更鸟",
        "emoji": "🐣",
        "quote": "Robin。",
        "tags": "外刚内柔 / 有原则的和平使者",
    },
    ("Green", "Red"): {
        "bird": "珠颈斑鸠",
        "emoji": "🕊️",
        "quote": "咕咕咕咕咕咕。",
        "tags": "终极鸽王 / 随缘生活 / 气氛祥和的代名词",
    },
    ("Green", "Blue"): {
        "bird": "勺嘴鹬",
        "emoji": "🥄",
        "quote": "自带勺筷，干饭很快~",
        "tags": "低调务实 / 专注自我的干饭干活两不误",
    },
    ("Green", "Yellow"): {
        "bird": "丝光椋鸟",
        "emoji": "🎸",
        "quote": "摇滚音乐会马上开始！",
        "tags": "闷声发大财 / 平时佛系关键时刻惊艳全场",
    },
}

# =============================================================================
# HELPERS
# =============================================================================


def init_session():
    """Set default session_state values if not present."""
    defaults = {
        "page": "welcome",                     # "welcome" | "quiz" | "result"
        "answers": {},                          # {question_id: "A"|"B"|"C"|"D"}
        "scores": None,                         # computed dict {Red, Blue, Yellow, Green}
        "primary": None,
        "secondary": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def compute_result():
    """Calculate color scores, determine primary & secondary with tie-breaking."""
    scores = {"Red": 0, "Blue": 0, "Yellow": 0, "Green": 0}
    for q_id, choice in st.session_state.answers.items():
        color = OPTION_COLOR[choice]
        scores[color] += 1

    # Sort by (score descending, priority descending)
    ranked = sorted(
        scores.items(),
        key=lambda kv: (
            kv[1],                                   # score
            -COLOR_PRIORITY.index(kv[0]),            # tie-break: Red > Blue > Yellow > Green
        ),
        reverse=True,
    )

    primary = ranked[0][0]
    secondary = ranked[1][0]

    st.session_state.scores = scores
    st.session_state.primary = primary
    st.session_state.secondary = secondary
    st.session_state.page = "result"


def reset_test():
    """Reset all state and go back to welcome."""
    st.session_state.page = "welcome"
    st.session_state.answers = {}
    st.session_state.scores = None
    st.session_state.primary = None
    st.session_state.secondary = None


# =============================================================================
# PAGES
# =============================================================================


def show_welcome():
    """Welcome / landing page."""
    st.markdown("""
    <div class="welcome-box">
        <h1>🐦 BirdTI <span style="font-size:1.8rem;">鸟格测试</span></h1>
        <p>12 道题，看看你是哪种小鸟 —— 基于经典四色性格理论</p>
    </div>
    """, unsafe_allow_html=True)

    # Fun bird illustration
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="text-align:center; font-size:5rem; line-height:1.2; margin:1.5rem 0;">
            🦅&nbsp;🦜&nbsp;🕊️<br>
            🐣&nbsp;🦉&nbsp;🐦
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    _, c, _ = st.columns([1, 2, 1])
    with c:
        if st.button("🚀  开始测试", use_container_width=True, key="start_btn"):
            st.session_state.page = "quiz"
            st.rerun()


def show_quiz():
    """Quiz page — all 12 questions with a submit button."""
    st.markdown("## 🧐 请回答以下 12 道题")

    # For tracking which questions have been answered
    answered_count = len(st.session_state.answers)
    st.progress(answered_count / 12, text=f"已完成 {answered_count} / 12")

    st.markdown("<br>", unsafe_allow_html=True)

    # Track if all are answered
    all_answered = True

    # Render each question in a card-like container
    for q in QUESTIONS:
        qid = q["id"]
        with st.container():
            st.markdown(f"""
            <div class="q-card">
                <span class="q-num">第 {qid} 题</span>
                <div class="q-text">{q["question"]}</div>
            </div>
            """, unsafe_allow_html=True)

            options = [f"{k}. {q[k]}" for k in ["A", "B", "C", "D"]]
            # We need to know which index is currently selected
            current_val = st.session_state.answers.get(qid)

            # Build index-based radio
            index = None
            if current_val is not None:
                index = ["A", "B", "C", "D"].index(current_val)

            choice = st.radio(
                f"q{qid}",
                options,
                index=index,
                key=f"radio_{qid}",
                label_visibility="collapsed",
                horizontal=False,
            )

            if choice is not None:
                letter = choice[0]   # "A. ..." → "A"
                st.session_state.answers[qid] = letter
            else:
                all_answered = False

            st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    # Submit button
    disabled = not all_answered
    _, c, _ = st.columns([1, 2, 1])
    with c:
        if st.button(
            "🔍  查看我的鸟类人格",
            use_container_width=True,
            disabled=disabled,
            key="submit_quiz",
        ):
            compute_result()
            st.rerun()

    if disabled:
        st.caption("⚠️ 请完成全部 12 道题后再查看结果哦～")

    # Back link
    st.button("← 返回首页", key="back_welcome", on_click=reset_test)


def show_result():
    """Result page — bird personality reveal."""
    primary = st.session_state.primary
    secondary = st.session_state.secondary
    scores = st.session_state.scores
    bird_info = BIRD_MAP[(primary, secondary)]

    # ---------- Hero card ----------
    st.markdown(f"""
    <div class="result-card">
        <div class="r-emoji">{bird_info["emoji"]}</div>
        <div class="r-bird">{bird_info["bird"]}</div>
        <div class="r-colors">
            {COLOR_LABEL[primary]} 主色 &nbsp;·&nbsp; {COLOR_LABEL[secondary]} 辅色
        </div>
        <div class="r-quote">「 {bird_info["quote"]} 」</div>
        <div class="r-tags">🏷️ {bird_info["tags"]}</div>
    </div>
    """, unsafe_allow_html=True)

    # ---------- Bar chart ----------
    st.markdown("### 📊 你的四色性格雷达")

    df = pd.DataFrame(
        {
            "颜色": [COLOR_LABEL[c] for c in ["Red", "Blue", "Yellow", "Green"]],
            "得分": [scores[c] for c in ["Red", "Blue", "Yellow", "Green"]],
        }
    )
    df = df.set_index("颜色")

    # Use Streamlit's built-in bar_chart with custom colors is limited,
    # so we render a horizontal bar chart
    st.bar_chart(df, horizontal=True, height=280)

    # ---------- Score breakdown ----------
    st.markdown("### 🎯 得分明细")
    cols = st.columns(4)
    for i, color in enumerate(["Red", "Blue", "Yellow", "Green"]):
        with cols[i]:
            is_primary = color == primary
            is_secondary = color == secondary
            suffix = ""
            if is_primary:
                suffix = " 👑"
            elif is_secondary:
                suffix = " ✨"
            st.metric(
                label=COLOR_LABEL[color] + suffix,
                value=f"{scores[color]} 分",
            )

    # ---------- Fun interpretation ----------
    st.markdown("---")
    st.markdown("### 💬 趣味解读")
    st.info(_get_interpretation(primary, secondary, bird_info["bird"]))

    # ---------- Actions ----------
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        st.button("🔄  重新测试", use_container_width=True, key="reset_btn", on_click=reset_test)

    st.caption("📸 截图保存你的鸟类人格卡片，分享给朋友吧！")


def _get_interpretation(primary: str, secondary: str, bird: str) -> str:
    """Generate a fun interpretation paragraph based on the color combo."""
    templates = {
        ("Red", "Blue"): (
            f"你是一只自由不羁的**{bird}**！表面上大大咧咧、想做就做，"
            "但内心其实细腻敏感，总在不经意间注意到别人忽略的细节。"
            "你享受随性生活，却也有一套自己的小坚持——"
            "就像海鸥，看似在码头闲逛，其实目标明确：整点薯条！"
        ),
        ("Red", "Yellow"): (
            f"你是一只热血满满的**{bird}**！行动力超强，热情似火，"
            "看到目标就像捕猎一样全神贯注、一击必中。"
            "你不怕竞争，甚至享受竞争带来的刺激——"
            "唯一的软肋是：朋友（和好吃的）在哪，你就想去哪。"
        ),
        ("Red", "Green"): (
            f"你是一只浪漫多情的**{bird}**！热情开朗却不咄咄逼人，"
            "总能恰到好处地融入各种圈子。你就像朋友圈里的「万人迷」，"
            "人缘好到令人嫉妒——而且这不是刻意为之，你就是天生自带亲和力光环。"
        ),
        ("Blue", "Red"): (
            f"你是一只表里不一的**{bird}**！外表冷静克制、逻辑清晰，"
            "但内心藏着一团火，关键时刻敢打敢拼、绝不退缩。"
            "你就像喜鹊——黑白分明的外表下，藏着一颗「来啊谁怕谁」的勇敢之心。"
        ),
        ("Blue", "Yellow"): (
            f"你是一只犀利高效的**{bird}**！做事精准、标准极高，"
            "对低效率零容忍。你说话可能有点「毒舌」，"
            "但那是因为你真心希望一切变得更好——"
            "就像伯劳鸟，看似冷酷，其实只是追求极致。"
        ),
        ("Blue", "Green"): (
            f"你是一只温柔坚定的**{bird}**！严谨认真但不古板，"
            "总是在默默照顾身边的人，是大家最信赖的「定心丸」。"
            "你的关怀细腻而不张扬，就像递上一份冰激凌——简单却治愈。"
        ),
        ("Yellow", "Red"): (
            f"你是一只天赋爆表的**{bird}**！拥有极强的个人魅力和创造力，"
            "一站出来就是全场的焦点。你既有艺术家的敏感，又有野心家的魄力——"
            "就像乌鸫鸟，天生一副好嗓子，随时随地开个人演唱会。"
        ),
        ("Yellow", "Blue"): (
            f"你是一只冷静精准的**{bird}**！思维清晰、执行力强，"
            "一旦设定了目标就绝不拖泥带水。你像一台精密运转的机器，"
            "高效、可靠、不掺杂情绪——「蓝莓蓝莓」只是你的暗号，懂的都懂。"
        ),
        ("Yellow", "Green"): (
            f"你是一只有原则的**{bird}**！外表温和、待人友善，"
            "但内心有一把不会轻易动摇的标尺。你知道什么时候该退让，"
            "什么时候该坚守——就像知更鸟，温柔而坚定地唱着属于自己的歌。"
        ),
        ("Green", "Red"): (
            f"你是一只佛系到极致的**{bird}**！随遇而安，不急不躁，"
            "永远保持着「都可以、没关系、你定吧」的祥和气场。"
            "但别被你的外表骗了——你心里门儿清，只是懒得争而已。咕咕！"
        ),
        ("Green", "Blue"): (
            f"你是一只沉稳踏实的**{bird}**！低调务实、不争不抢，"
            "却总能默默把每件事做得妥妥帖帖。你的座右铭是「干饭第一，干活第二」——"
            "等等，干活也是第一！毕竟你自带「勺筷」，天生效率拉满。"
        ),
        ("Green", "Yellow"): (
            f"你是一只深藏不露的**{bird}**！平时低调佛系、不显山不露水，"
            "但到了关键时刻，你会突然爆发出惊人的能量——"
            "就像平时安安静静的丝光椋鸟，一开口就是摇滚演唱会级别的震撼。"
            "真正的「闷声发大财」型选手！"
        ),
    }
    return templates.get(
        (primary, secondary),
        f"你是一只独一无二的**{bird}**！{COLOR_LABEL[primary]}为主、{COLOR_LABEL[secondary]}为辅的搭配，让你拥有独属于自己的光芒。",
    )


# =============================================================================
# MAIN
# =============================================================================


def main():
    init_session()

    if st.session_state.page == "welcome":
        show_welcome()
    elif st.session_state.page == "quiz":
        show_quiz()
    elif st.session_state.page == "result":
        show_result()


if __name__ == "__main__":
    main()
