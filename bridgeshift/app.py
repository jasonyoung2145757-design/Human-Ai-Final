from __future__ import annotations

import base64
from pathlib import Path

import streamlit as st


st.set_page_config(
    page_title="BridgeShift AI Prototype",
    page_icon="B",
    layout="wide",
    initial_sidebar_state="expanded",
)


BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"


DEMO_SCENARIOS = {
    "vip-leak": {
        "label": "VIP room leak and crib request",
        "department": "Housekeeping",
        "language": "Spanish",
        "shift": "Night shift",
        "property": "Harbor & Finch Hotel",
        "room": "1842",
        "urgency": "High",
        "guest_impact": "VIP guest arrives in 2 hours",
        "note": (
            "Room 1842 still has a slow leak under the bathroom sink. I left extra towels, "
            "but engineering needs to check it before the VIP arrival. Guest also asked for a crib."
        ),
        "transcript": (
            "Room 1842 still has a slow leak under the bathroom sink. I left extra towels, "
            "but engineering needs to check it before the VIP arrival. Guest also asked for a crib."
        ),
        "summary": (
            "BridgeShift detected one maintenance issue, one guest request, and one time-sensitive "
            "handoff that should be routed to both engineering and the front desk."
        ),
        "confidence": 0.93,
        "routing": ["Engineering", "Front Desk Supervisor", "Morning Housekeeping Lead"],
        "entities": {
            "Room": "1842",
            "Issue type": "Water leak",
            "Guest impact": "High",
            "Deadline": "Before 3:00 PM check-in",
        },
        "tasks": [
            {
                "title": "Inspect leak under bathroom sink",
                "owner": "Engineering",
                "priority": "Critical",
                "due": "Within 45 min",
            },
            {
                "title": "Stage crib before guest arrival",
                "owner": "Front Desk / Housekeeping",
                "priority": "High",
                "due": "Before check-in",
            },
            {
                "title": "Confirm room readiness status",
                "owner": "Morning Housekeeping Lead",
                "priority": "Medium",
                "due": "After repair",
            },
        ],
        "exceptions": [
            {
                "id": "ex-101",
                "title": "Potential guest-facing service failure",
                "detail": "VIP arrival plus active water issue in room 1842.",
                "risk": "High",
                "recommendation": "Escalate to engineering now and place room on watchlist.",
                "confidence": 0.96,
            },
            {
                "id": "ex-102",
                "title": "Cross-department dependency",
                "detail": "Crib request depends on room readiness timing.",
                "risk": "Medium",
                "recommendation": "Assign front desk supervisor as owner until room is cleared.",
                "confidence": 0.88,
            },
        ],
        "briefing": {
            "headline": "Room 1842 needs coordinated action before check-in.",
            "start_with": [
                "Engineering inspects the sink leak immediately.",
                "Front desk confirms VIP arrival window and updates guest preferences.",
            ],
            "watch_for": [
                "If repair runs longer than expected, reassign room early.",
                "Make sure the crib is staged only after final room clearance.",
            ],
            "carry_over": [
                "Housekeeping left extra towels as a temporary workaround.",
            ],
        },
    },
    "missing-linen": {
        "label": "Missing linen and minibar restock",
        "department": "Housekeeping",
        "language": "English",
        "shift": "Morning shift",
        "property": "Harbor & Finch Hotel",
        "room": "930",
        "urgency": "Medium",
        "guest_impact": "Family check-in at 1:00 PM",
        "note": (
            "Room 930 is clean, but we are short on towels and the minibar was not restocked. "
            "Please finish both before the family check-in this afternoon."
        ),
        "transcript": (
            "Room 930 is clean, but we are short on towels and the minibar was not restocked. "
            "Please finish both before the family check-in this afternoon."
        ),
        "summary": (
            "BridgeShift detected a ready room with two unresolved service-prep tasks and no repair issue."
        ),
        "confidence": 0.9,
        "routing": ["Housekeeping Supply Runner", "Front Desk"],
        "entities": {
            "Room": "930",
            "Issue type": "Restock / amenity gap",
            "Guest impact": "Moderate",
            "Deadline": "Before 1:00 PM check-in",
        },
        "tasks": [
            {
                "title": "Deliver fresh towels to room 930",
                "owner": "Supply Runner",
                "priority": "High",
                "due": "Before noon",
            },
            {
                "title": "Restock minibar and verify family setup",
                "owner": "Housekeeping",
                "priority": "Medium",
                "due": "Before check-in",
            },
        ],
        "exceptions": [
            {
                "id": "ex-201",
                "title": "Pre-arrival service gap",
                "detail": "Family room is clean but not guest-ready.",
                "risk": "Medium",
                "recommendation": "Assign supply runner and verify completion before noon.",
                "confidence": 0.86,
            }
        ],
        "briefing": {
            "headline": "Room 930 is nearly ready but still needs guest-prep items.",
            "start_with": [
                "Deliver towel bundle to room 930.",
                "Complete minibar restock and update front desk.",
            ],
            "watch_for": [
                "Family check-in is time-sensitive even though no repair is needed.",
            ],
            "carry_over": [
                "No open maintenance work attached to this room.",
            ],
        },
    },
    "ac-noise": {
        "label": "Noisy AC and late checkout overlap",
        "department": "Front Desk",
        "language": "Mandarin",
        "shift": "Evening shift",
        "property": "Harbor & Finch Hotel",
        "room": "1216",
        "urgency": "High",
        "guest_impact": "Repeat guest may complain again",
        "note": (
            "Guest in 1216 reported loud AC noise again. They also requested late checkout tomorrow. "
            "Engineering should inspect tonight if possible because this is the second complaint."
        ),
        "transcript": (
            "Guest in 1216 reported loud AC noise again. They also requested late checkout tomorrow. "
            "Engineering should inspect tonight if possible because this is the second complaint."
        ),
        "summary": (
            "BridgeShift detected a repeat comfort complaint plus a schedule exception that affects room planning."
        ),
        "confidence": 0.91,
        "routing": ["Engineering", "Front Desk Supervisor", "Rooms Controller"],
        "entities": {
            "Room": "1216",
            "Issue type": "HVAC noise complaint",
            "Guest impact": "Repeat complaint",
            "Deadline": "Tonight if possible",
        },
        "tasks": [
            {
                "title": "Inspect AC noise in room 1216",
                "owner": "Engineering",
                "priority": "Critical",
                "due": "Tonight",
            },
            {
                "title": "Confirm late checkout approval",
                "owner": "Front Desk Supervisor",
                "priority": "High",
                "due": "Before end of shift",
            },
            {
                "title": "Adjust next-day room planning",
                "owner": "Rooms Controller",
                "priority": "Medium",
                "due": "Before morning board",
            },
        ],
        "exceptions": [
            {
                "id": "ex-301",
                "title": "Repeat guest complaint",
                "detail": "Same room issue reported more than once.",
                "risk": "High",
                "recommendation": "Escalate to engineering lead and flag guest recovery.",
                "confidence": 0.94,
            },
            {
                "id": "ex-302",
                "title": "Planning conflict",
                "detail": "Late checkout request affects tomorrow's room assignment.",
                "risk": "Medium",
                "recommendation": "Hold room from early assignment until approval is confirmed.",
                "confidence": 0.84,
            },
        ],
        "briefing": {
            "headline": "Room 1216 has a repeat comfort issue and a planning dependency.",
            "start_with": [
                "Send engineering tonight if staffing allows.",
                "Confirm late checkout status before shift close.",
            ],
            "watch_for": [
                "Guest recovery may be needed if noise persists.",
                "Do not release the room into early-turnover inventory tomorrow.",
            ],
            "carry_over": [
                "This is the second complaint on the same comfort issue.",
            ],
        },
    },
}


STATUS_COLORS = {
    "Pending": "#9a6c2f",
    "Approved": "#1f7a72",
    "Escalated": "#b4583a",
    "Needs clarification": "#6c5a8f",
}


def encode_image(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode("utf-8")


def inject_css() -> None:
    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(circle at top right, rgba(31, 122, 114, 0.10), transparent 22%),
                linear-gradient(180deg, #fbf7f0 0%, #f5ecdf 100%);
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #173b3a 0%, #0f2728 100%);
        }
        [data-testid="stSidebar"] * {
            color: #f6efe4 !important;
        }
        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
        }
        .bridge-card {
            background: rgba(255, 252, 247, 0.92);
            border: 1px solid rgba(21, 78, 73, 0.12);
            border-radius: 24px;
            padding: 1.2rem 1.25rem;
            box-shadow: 0 20px 40px rgba(38, 33, 24, 0.08);
        }
        .bridge-card-dark {
            background: linear-gradient(180deg, rgba(23, 59, 58, 0.98), rgba(15, 39, 40, 0.98));
            color: #f8f2e7;
            border-radius: 26px;
            padding: 1.4rem;
            box-shadow: 0 24px 48px rgba(15, 39, 40, 0.22);
        }
        .eyebrow {
            color: #1f7a72;
            font-size: 0.78rem;
            letter-spacing: 0.16em;
            text-transform: uppercase;
            font-weight: 700;
        }
        .hero-title {
            font-size: 3rem;
            line-height: 1.0;
            margin: 0.3rem 0 0.8rem 0;
            color: #132f2f;
        }
        .hero-copy {
            font-size: 1.05rem;
            line-height: 1.7;
            color: #425252;
        }
        .metric {
            font-size: 2rem;
            font-weight: 700;
            color: #173b3a;
            margin-bottom: 0.15rem;
        }
        .metric-label {
            color: #5e6968;
            font-size: 0.9rem;
        }
        .pill {
            display: inline-block;
            padding: 0.32rem 0.7rem;
            margin: 0.1rem 0.35rem 0.25rem 0;
            border-radius: 999px;
            background: rgba(31, 122, 114, 0.10);
            color: #15504b;
            border: 1px solid rgba(31, 122, 114, 0.15);
            font-size: 0.85rem;
            font-weight: 600;
        }
        .task-row {
            border-top: 1px solid rgba(21, 78, 73, 0.10);
            padding-top: 0.8rem;
            margin-top: 0.8rem;
        }
        .task-title {
            font-weight: 700;
            color: #173b3a;
        }
        .task-meta {
            color: #61706e;
            font-size: 0.92rem;
        }
        .briefing-list {
            margin: 0.4rem 0 0 0;
            padding-left: 1rem;
            color: #41504f;
            line-height: 1.8;
        }
        .status-chip {
            display: inline-block;
            padding: 0.35rem 0.7rem;
            border-radius: 999px;
            font-size: 0.82rem;
            font-weight: 700;
            color: white;
        }
        .mini-label {
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #73807f;
            font-weight: 700;
        }
        .screen-preview {
            border-radius: 28px;
            overflow: hidden;
            border: 10px solid #132f2f;
            box-shadow: 0 24px 60px rgba(19, 47, 47, 0.16);
            background: #fffaf4;
        }
        .screen-inner {
            padding: 1rem 1rem 1.2rem 1rem;
            background: linear-gradient(180deg, #fffaf3 0%, #f5ecdf 100%);
        }
        .queue-divider {
            border-top: 1px solid rgba(21, 78, 73, 0.12);
            margin: 0.9rem 0;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def init_state() -> None:
    if "scenario_key" not in st.session_state:
        st.session_state.scenario_key = "vip-leak"
    if "review_statuses" not in st.session_state:
        st.session_state.review_statuses = {}
    sync_scenario(st.session_state.scenario_key, force=True)


def sync_scenario(key: str, force: bool = False) -> None:
    scenario = DEMO_SCENARIOS[key]
    if force or st.session_state.get("analysis_key") != key:
        st.session_state.scenario_key = key
        st.session_state.analysis_key = key
        st.session_state.current_note = scenario["note"]
        st.session_state.current_department = scenario["department"]
        st.session_state.current_language = scenario["language"]
        st.session_state.current_room = scenario["room"]
        st.session_state.current_urgency = scenario["urgency"]
        st.session_state.review_statuses = {
            item["id"]: st.session_state.review_statuses.get(item["id"], "Pending")
            for item in scenario["exceptions"]
        }


def current_scenario() -> dict:
    return DEMO_SCENARIOS[st.session_state.scenario_key]


def status_chip(status: str) -> str:
    color = STATUS_COLORS.get(status, "#61706e")
    return f'<span class="status-chip" style="background:{color};">{status}</span>'


def metric_card(value: str, label: str) -> None:
    st.markdown(
        f"""
        <div class="bridge-card">
            <div class="metric">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_pills(values: list[str]) -> None:
    html = "".join(f'<span class="pill">{value}</span>' for value in values)
    st.markdown(html, unsafe_allow_html=True)


def render_task_list(tasks: list[dict]) -> None:
    rows = []
    for task in tasks:
        rows.append(
            f"""
            <div class="task-row">
                <div class="task-title">{task['title']}</div>
                <div class="task-meta">{task['owner']} · {task['priority']} priority · {task['due']}</div>
            </div>
            """
        )
    st.markdown(f'<div class="bridge-card">{"".join(rows)}</div>', unsafe_allow_html=True)


def render_visual_panel(image_name: str, eyebrow: str, title: str, body: str, height: int = 220) -> None:
    image_b64 = encode_image(ASSETS_DIR / image_name)
    st.markdown(
        f"""
        <div style="
            border-radius: 26px;
            overflow: hidden;
            min-height: {height}px;
            background-image:
                linear-gradient(90deg, rgba(19, 47, 47, 0.72) 0%, rgba(19, 47, 47, 0.35) 46%, rgba(19, 47, 47, 0.08) 100%),
                url('data:image/png;base64,{image_b64}');
            background-size: cover;
            background-position: center;
            box-shadow: 0 22px 44px rgba(38, 33, 24, 0.12);">
            <div style="padding: 1.5rem; max-width: 460px;">
                <div class="eyebrow" style="color:#ead8a9;">{eyebrow}</div>
                <h3 style="margin:0.35rem 0 0.75rem 0; color:#fff7ea;">{title}</h3>
                <p style="margin:0; color:#f3eadc; line-height:1.75;">{body}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_overview() -> None:
    hero_b64 = encode_image(ASSETS_DIR / "hero-cover.png")
    st.markdown(
        f"""
        <div style="
            position: relative;
            border-radius: 30px;
            overflow: hidden;
            min-height: 360px;
            background-image:
                linear-gradient(90deg, rgba(246, 239, 228, 0.95) 0%, rgba(246, 239, 228, 0.82) 45%, rgba(19, 47, 47, 0.18) 100%),
                url('data:image/png;base64,{hero_b64}');
            background-size: cover;
            background-position: center;">
            <div style="padding: 2.4rem 2.6rem; max-width: 650px;">
                <div class="eyebrow">Prototype walkthrough</div>
                <div class="hero-title">BridgeShift AI</div>
                <div class="hero-copy">
                    A high-fidelity prototype for multilingual hotel shift handoffs. This demo shows how
                    one voice note becomes a structured handoff, a supervisor exception queue, and a clean
                    next-shift briefing.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    c1, c2, c3 = st.columns(3)
    with c1:
        metric_card("30 sec", "Target handoff capture time")
    with c2:
        metric_card("3 roles", "One workflow for staff, supervisor, next shift")
    with c3:
        metric_card("2 languages+", "Prototype framed around multilingual teams")

    st.write("")
    left, right = st.columns([1.2, 1])
    with left:
        st.markdown(
            """
            <div class="bridge-card">
                <div class="eyebrow">What this prototype proves</div>
                <h3 style="margin:0.35rem 0 0.8rem 0; color:#173b3a;">The AI shows up in the workflow, not as a chatbot</h3>
                <p style="color:#455352; line-height:1.8;">
                    This prototype focuses on realistic hotel operations. Instead of asking frontline staff to type
                    long reports, the interface centers on voice capture, structured extraction, exception routing,
                    and clean briefings for the next team.
                </p>
                <div class="mini-label">Core screens</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        render_pills(
            [
                "Frontline capture",
                "AI extraction",
                "Supervisor review",
                "Shift briefing",
                "Cross-department routing",
                "Guest-impact awareness",
            ]
        )
    with right:
        st.markdown(
            """
            <div class="bridge-card-dark">
                <div class="eyebrow" style="color:#e6d4a9;">Suggested demo flow</div>
                <h3 style="margin:0.4rem 0 1rem 0;">1. Record a handoff</h3>
                <p style="line-height:1.75;">Choose a scenario, tweak the note, and run the AI analysis.</p>
                <div class="queue-divider"></div>
                <h3 style="margin:0.4rem 0 1rem 0;">2. Review exceptions</h3>
                <p style="line-height:1.75;">Show how supervisors only see the items that actually need judgment.</p>
                <div class="queue-divider"></div>
                <h3 style="margin:0.4rem 0 1rem 0;">3. Open next-shift briefing</h3>
                <p style="line-height:1.75;">End with a concise, execution-ready summary for the incoming team.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_capture() -> None:
    scenario = current_scenario()
    st.markdown('<div class="eyebrow">Frontline capture</div>', unsafe_allow_html=True)
    st.title("Record a shift handoff")
    st.caption("Designed to feel faster than paper notes, hallway memory, or a group chat.")

    left, right = st.columns([0.9, 1.1], gap="large")

    with left:
        st.markdown(
            """
            <div class="screen-preview">
                <div class="screen-inner">
                    <div class="mini-label">Worker-facing mobile view</div>
                    <h3 style="margin:0.35rem 0 0.8rem 0; color:#173b3a;">Record Handoff</h3>
                    <div class="bridge-card" style="padding:0.9rem 1rem;">
                        <div class="mini-label">Live capture mode</div>
                        <p style="margin:0.45rem 0 0.35rem 0; color:#425252;">Press once, speak naturally, attach a room photo if needed.</p>
                        <div style="height:10px; background:#e5ddd0; border-radius:999px; overflow:hidden;">
                            <div style="width:72%; height:10px; background:#1f7a72;"></div>
                        </div>
                    </div>
                    <div style="height:0.8rem;"></div>
                    <div class="bridge-card" style="padding:0.9rem 1rem;">
                        <div class="mini-label">AI after capture</div>
                        <p style="margin:0.4rem 0; color:#425252;">Room, urgency, and owner suggestions appear before the worker submits.</p>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write("")
        render_visual_panel(
            "solution-scene.png",
            "Prototype context",
            scenario["label"],
            f"{scenario['property']} · {scenario['shift']} · Guest impact: {scenario['guest_impact']}",
            height=210,
        )

    with right:
        scenario_key = st.selectbox(
            "Scenario",
            options=list(DEMO_SCENARIOS.keys()),
            format_func=lambda key: DEMO_SCENARIOS[key]["label"],
            index=list(DEMO_SCENARIOS.keys()).index(st.session_state.scenario_key),
        )
        if scenario_key != st.session_state.scenario_key:
            sync_scenario(scenario_key, force=True)
            scenario = current_scenario()

        c1, c2, c3 = st.columns(3)
        with c1:
            st.selectbox(
                "Department",
                options=["Housekeeping", "Front Desk", "Engineering"],
                index=["Housekeeping", "Front Desk", "Engineering"].index(st.session_state.current_department),
                key="current_department",
            )
        with c2:
            st.selectbox(
                "Spoken language",
                options=["English", "Spanish", "Mandarin"],
                index=["English", "Spanish", "Mandarin"].index(st.session_state.current_language),
                key="current_language",
            )
        with c3:
            st.selectbox(
                "Urgency",
                options=["Low", "Medium", "High"],
                index=["Low", "Medium", "High"].index(st.session_state.current_urgency),
                key="current_urgency",
            )

        st.text_input("Room or location", key="current_room")
        st.text_area(
            "Voice note transcript preview",
            key="current_note",
            height=180,
            help="In the real product this text would be generated from voice, then previewed before submission.",
        )
        st.file_uploader(
            "Optional room photo",
            type=["png", "jpg", "jpeg"],
            help="This demo does not process the image, but the upload helps mimic a realistic capture workflow.",
        )

        if st.button("Run AI handoff analysis", type="primary", use_container_width=True):
            st.session_state.analysis_key = st.session_state.scenario_key

        st.write("")
        analysis = current_scenario()
        mc1, mc2, mc3, mc4 = st.columns(4)
        with mc1:
            metric_card(analysis["entities"]["Room"], "Detected room")
        with mc2:
            metric_card(analysis["entities"]["Issue type"], "Detected issue")
        with mc3:
            metric_card(analysis["urgency"], "Detected urgency")
        with mc4:
            metric_card(f"{int(analysis['confidence'] * 100)}%", "AI confidence")

        st.write("")
        summary_col, entities_col = st.columns([1.2, 0.9], gap="large")
        with summary_col:
            st.markdown(
                f"""
                <div class="bridge-card">
                    <div class="mini-label">AI summary</div>
                    <h4 style="margin:0.35rem 0 0.65rem 0; color:#173b3a;">Structured handoff generated</h4>
                    <p style="color:#4d5d5b; line-height:1.8;">{analysis['summary']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            render_task_list(analysis["tasks"])
        with entities_col:
            st.markdown(
                """
                <div class="bridge-card">
                    <div class="mini-label">Detected fields</div>
                """,
                unsafe_allow_html=True,
            )
            for key, value in analysis["entities"].items():
                st.markdown(
                    f"""
                    <div style="display:flex; justify-content:space-between; padding:0.4rem 0; border-bottom:1px solid rgba(21,78,73,0.10);">
                        <span style="color:#71807f;">{key}</span>
                        <span style="color:#173b3a; font-weight:700;">{value}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            st.markdown("</div>", unsafe_allow_html=True)
            st.write("")
            st.markdown(
                f"""
                <div class="bridge-card">
                    <div class="mini-label">AI routing</div>
                    <h4 style="margin:0.35rem 0 0.6rem 0; color:#173b3a;">Next owners</h4>
                </div>
                """,
                unsafe_allow_html=True,
            )
            render_pills(analysis["routing"])


def update_exception_status(issue_id: str, status: str) -> None:
    st.session_state.review_statuses[issue_id] = status


def render_supervisor_review() -> None:
    scenario = current_scenario()
    st.markdown('<div class="eyebrow">Supervisor review</div>', unsafe_allow_html=True)
    st.title("Review only the exceptions that need judgment")
    st.caption("BridgeShift keeps low-risk handoffs out of the way and surfaces the issues with guest impact, ambiguity, or dependencies.")

    statuses = st.session_state.review_statuses
    pending_count = sum(1 for value in statuses.values() if value == "Pending")
    escalated_count = sum(1 for value in statuses.values() if value == "Escalated")
    approved_count = sum(1 for value in statuses.values() if value == "Approved")

    c1, c2, c3 = st.columns(3)
    with c1:
        metric_card(str(pending_count), "Pending supervisor decisions")
    with c2:
        metric_card(str(escalated_count), "Escalated issues")
    with c3:
        metric_card(str(approved_count), "Approved AI recommendations")

    issue_titles = {item["title"]: item for item in scenario["exceptions"]}
    selected_title = st.radio(
        "Exception queue",
        options=list(issue_titles.keys()),
        horizontal=True,
    )
    issue = issue_titles[selected_title]

    left, right = st.columns([1.05, 0.95], gap="large")
    with left:
        for item in scenario["exceptions"]:
            current_status = statuses.get(item["id"], "Pending")
            st.markdown(
                f"""
                <div class="bridge-card">
                    <div style="display:flex; justify-content:space-between; gap:1rem; align-items:center;">
                        <div>
                            <div class="mini-label">{item['risk']} risk</div>
                            <h4 style="margin:0.35rem 0 0.4rem 0; color:#173b3a;">{item['title']}</h4>
                        </div>
                        <div>{status_chip(current_status)}</div>
                    </div>
                    <p style="color:#4d5d5b; line-height:1.7;">{item['detail']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            b1, b2, b3 = st.columns(3)
            with b1:
                if st.button("Approve", key=f"approve-{item['id']}", use_container_width=True):
                    update_exception_status(item["id"], "Approved")
                    st.rerun()
            with b2:
                if st.button("Escalate", key=f"escalate-{item['id']}", use_container_width=True):
                    update_exception_status(item["id"], "Escalated")
                    st.rerun()
            with b3:
                if st.button("Clarify", key=f"clarify-{item['id']}", use_container_width=True):
                    update_exception_status(item["id"], "Needs clarification")
                    st.rerun()
            st.write("")

    with right:
        render_visual_panel(
            "problem-scene.png",
            "Why supervisors look here",
            "High-impact issues rise to the top",
            "The queue is intentionally narrow: guest-facing failures, cross-team dependencies, or unresolved ambiguity.",
            height=220,
        )
        st.write("")
        st.markdown(
            f"""
            <div class="bridge-card-dark">
                <div class="eyebrow" style="color:#e6d4a9;">Selected case file</div>
                <h3 style="margin:0.35rem 0 0.8rem 0;">{issue['title']}</h3>
                <p style="line-height:1.8; color:#f2e9db;">{issue['detail']}</p>
                <div class="queue-divider"></div>
                <div class="mini-label" style="color:#d7ddd7;">AI recommendation</div>
                <p style="line-height:1.8; color:#f2e9db;">{issue['recommendation']}</p>
                <div class="queue-divider"></div>
                <div class="mini-label" style="color:#d7ddd7;">Confidence</div>
                <p style="line-height:1.8; color:#f2e9db;">{int(issue['confidence'] * 100)}% confidence based on guest impact, issue type, and timing.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")
        st.markdown(
            f"""
            <div class="bridge-card">
                <div class="mini-label">Operational context</div>
                <h4 style="margin:0.35rem 0 0.7rem 0; color:#173b3a;">Why the model flagged this handoff</h4>
                <p style="color:#4d5d5b; line-height:1.7;">
                    This case crossed the threshold for supervisor review because it combines {scenario['entities']['Issue type'].lower()},
                    {scenario['guest_impact'].lower()}, and a deadline that may affect service recovery.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_briefing() -> None:
    scenario = current_scenario()
    briefing = scenario["briefing"]
    st.markdown('<div class="eyebrow">Next-shift briefing</div>', unsafe_allow_html=True)
    st.title("Turn raw updates into an execution-ready briefing")
    st.caption("The incoming shift sees priorities, dependencies, and only the context that matters.")

    top_left, top_right = st.columns([1.2, 0.8], gap="large")
    with top_left:
        render_visual_panel(
            "solution-scene.png",
            "Shift-ready output",
            "A calmer briefing for the incoming team",
            "The final view removes transcript noise and keeps only what the next team needs to execute.",
            height=190,
        )
        st.write("")
        st.markdown(
            f"""
            <div class="bridge-card-dark">
                <div class="eyebrow" style="color:#e6d4a9;">Incoming shift headline</div>
                <h2 style="margin:0.35rem 0 0.9rem 0;">{briefing['headline']}</h2>
                <p style="line-height:1.8; color:#f2e9db;">
                    Generated from the frontline note, supervisor decisions, and routing rules for {scenario['property']}.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with top_right:
        status_summary = ", ".join(
            f"{item['title']}: {st.session_state.review_statuses.get(item['id'], 'Pending')}"
            for item in scenario["exceptions"]
        )
        st.markdown(
            f"""
            <div class="bridge-card">
                <div class="mini-label">Supervisor status snapshot</div>
                <p style="margin-top:0.55rem; color:#4d5d5b; line-height:1.75;">{status_summary}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")
    filter1, filter2, filter3 = st.columns(3)
    with filter1:
        st.selectbox("Department view", ["All departments", "Housekeeping", "Front Desk", "Engineering"], index=0)
    with filter2:
        st.selectbox("Shift", ["Morning", "Afternoon", "Night"], index=0)
    with filter3:
        st.selectbox("Sort by", ["Priority", "Deadline", "Room number"], index=0)

    st.write("")
    col1, col2, col3 = st.columns(3, gap="large")
    with col1:
        st.markdown('<div class="bridge-card"><div class="mini-label">Start with</div>', unsafe_allow_html=True)
        st.markdown(
            "<ul class='briefing-list'>" + "".join(f"<li>{item}</li>" for item in briefing["start_with"]) + "</ul></div>",
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown('<div class="bridge-card"><div class="mini-label">Watch for</div>', unsafe_allow_html=True)
        st.markdown(
            "<ul class='briefing-list'>" + "".join(f"<li>{item}</li>" for item in briefing["watch_for"]) + "</ul></div>",
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown('<div class="bridge-card"><div class="mini-label">Carry over</div>', unsafe_allow_html=True)
        st.markdown(
            "<ul class='briefing-list'>" + "".join(f"<li>{item}</li>" for item in briefing["carry_over"]) + "</ul></div>",
            unsafe_allow_html=True,
        )

    st.write("")
    st.subheader("Action queue")
    render_task_list(scenario["tasks"])


def main() -> None:
    inject_css()
    init_state()

    with st.sidebar:
        st.markdown("## BridgeShift AI")
        st.caption("High-fidelity hospitality handoff prototype")
        view = st.radio(
            "Prototype screens",
            options=[
                "Overview",
                "Frontline Capture",
                "Supervisor Review",
                "Next Shift Briefing",
            ],
        )
        st.write("")
        st.markdown(
            """
            <div class="bridge-card-dark">
                <div class="eyebrow" style="color:#e6d4a9;">Design direction</div>
                <p style="line-height:1.7; margin-top:0.6rem;">
                    Boutique hotel warmth, low-friction operations, and AI that quietly structures work
                    instead of acting like a generic chatbot.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if view == "Overview":
        render_overview()
    elif view == "Frontline Capture":
        render_capture()
    elif view == "Supervisor Review":
        render_supervisor_review()
    else:
        render_briefing()


if __name__ == "__main__":
    main()
