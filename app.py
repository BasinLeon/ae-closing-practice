"""
BASIN::NEXUS AE Closing Practice Tool
Master enterprise deal closing with AI-powered objection handling and MEDDIC tracking.
"""

import streamlit as st
from datetime import datetime
import random
import json

# Page config
st.set_page_config(
    page_title="Closing Practice | BASIN::NEXUS",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium dark theme CSS - Commercial Grade
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&display=swap');
    
    :root {
        --bg-dark: #0a0a0f;
        --bg-card: #12121a;
        --accent-orange: #f59e0b;
        --accent-red: #ef4444;
        --text-primary: #ffffff;
        --text-secondary: #a1a1aa;
        --border-subtle: #27272a;
    }
    
    * { font-family: 'Inter', -apple-system, sans-serif; }
    
    .stApp {
        background: linear-gradient(180deg, #0a0a0f 0%, #0d0d14 100%);
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Premium Header */
    .nexus-header {
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 16px;
        padding: 2rem 2.5rem;
        margin-bottom: 1.5rem;
        position: relative;
        overflow: hidden;
    }
    
    .nexus-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #f59e0b, #ef4444, #ec4899);
    }
    
    .nexus-logo {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 0.75rem;
    }
    
    .nexus-logo-icon {
        width: 44px;
        height: 44px;
        background: linear-gradient(135deg, #f59e0b 0%, #ef4444 100%);
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
    }
    
    .nexus-logo-text {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.9rem;
        color: #a1a1aa;
        letter-spacing: 2px;
    }
    
    .nexus-title {
        font-size: 2.25rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
        line-height: 1.2;
    }
    
    .nexus-subtitle {
        font-size: 1rem;
        color: #a1a1aa;
        margin-top: 0.5rem;
    }
    
    .version-badge {
        position: absolute;
        top: 1.5rem;
        right: 1.5rem;
        background: rgba(245, 158, 11, 0.15);
        color: #f59e0b;
        padding: 0.35rem 0.75rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        font-family: 'JetBrains Mono', monospace;
        border: 1px solid rgba(245, 158, 11, 0.3);
    }
    
    /* Metrics Grid */
    .metrics-row {
        display: flex;
        gap: 1rem;
        margin-bottom: 1.5rem;
    }
    
    .metric-card {
        flex: 1;
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 12px;
        padding: 1.25rem;
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::after {
        content: '';
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #f59e0b 0%, #ef4444 100%);
    }
    
    .metric-value {
        font-size: 1.75rem;
        font-weight: 700;
        color: #ffffff;
        font-family: 'JetBrains Mono', monospace;
    }
    
    .metric-label {
        font-size: 0.75rem;
        color: #71717a;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 0.25rem;
    }
    
    /* Scenario card - enhanced */
    .scenario-card {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.12) 0%, rgba(239, 68, 68, 0.08) 100%);
        border: 1px solid rgba(245, 158, 11, 0.25);
        border-radius: 16px;
        padding: 2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    
    .scenario-title {
        color: #f59e0b;
        font-size: 1.4rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    
    .scenario-subtitle {
        color: #a1a1aa;
        font-size: 0.95rem;
        margin-bottom: 1rem;
    }
    
    /* Deal info */
    .deal-info {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
        gap: 1rem;
        margin: 1.5rem 0;
    }
    
    .deal-metric {
        background: rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
    }
    
    .deal-metric-value {
        color: #f59e0b;
        font-size: 1.5rem;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
    }
    
    .deal-metric-label {
        color: #71717a;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* MEDDIC tracker */
    .meddic-card {
        background: rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 1.25rem;
        margin: 0.5rem 0;
    }
    
    .meddic-item {
        display: flex;
        align-items: center;
        padding: 0.5rem 0;
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    .meddic-item:last-child { border-bottom: none; }
    
    .meddic-letter {
        background: linear-gradient(135deg, #f59e0b 0%, #ef4444 100%);
        color: white;
        width: 32px;
        height: 32px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        margin-right: 1rem;
    }
    
    .meddic-status-complete { background: linear-gradient(135deg, #10b981 0%, #059669 100%); }
    .meddic-status-partial { background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%); }
    .meddic-status-missing { background: linear-gradient(135deg, #6b7280 0%, #4b5563 100%); }
    
    /* Objection card - enhanced */
    .objection-card {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.15) 0%, rgba(239, 68, 68, 0.08) 100%);
        border: 1px solid rgba(239, 68, 68, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
    }
    
    .objection-label {
        color: #ef4444;
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.75rem;
    }
    
    .objection-text {
        color: #e2e8f0;
        font-size: 1.1rem;
        font-style: italic;
        line-height: 1.6;
    }
    
    /* Response options */
    .response-option {
        background: rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.2s ease;
    }
    
    .response-option:hover {
        border-color: rgba(245, 158, 11, 0.5);
        background: rgba(245, 158, 11, 0.1);
        transform: translateY(-1px);
    }
    
    /* Feedback - enhanced */
    .feedback-excellent {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.15) 0%, rgba(16, 185, 129, 0.08) 100%);
        border: 1px solid rgba(16, 185, 129, 0.3);
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
    }
    
    .feedback-good {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.15) 0%, rgba(245, 158, 11, 0.08) 100%);
        border: 1px solid rgba(245, 158, 11, 0.3);
        border-radius: 12px;
        padding: 1.5rem;
    }
    
    .feedback-improve {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.15) 0%, rgba(239, 68, 68, 0.08) 100%);
        border: 1px solid rgba(239, 68, 68, 0.3);
        border-radius: 12px;
        padding: 1.5rem;
    }
    
    /* Score display */
    .score-circle {
        width: 120px;
        height: 120px;
        border-radius: 50%;
        background: linear-gradient(135deg, #f59e0b 0%, #ef4444 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto;
        box-shadow: 0 8px 24px rgba(245, 158, 11, 0.3);
    }
    
    .score-value {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
    }
    
    /* Stakeholder avatar */
    .stakeholder-avatar {
        display: flex;
        align-items: center;
        gap: 1rem;
        padding: 1rem;
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 12px;
        margin: 0.75rem 0;
        transition: all 0.2s ease;
    }
    
    .stakeholder-avatar:hover {
        border-color: rgba(245, 158, 11, 0.4);
    }
    
    .avatar-icon { font-size: 2.5rem; }
    
    .avatar-info h4 {
        color: #e2e8f0;
        margin: 0;
        font-size: 1.1rem;
    }
    
    .avatar-info p {
        color: #71717a;
        margin: 0;
        font-size: 0.9rem;
    }
    
    /* Buttons - premium */
    .stButton > button {
        background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%) !important;
        color: white !important;
        border: none !important;
        padding: 0.875rem 2rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
        width: 100% !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 14px rgba(245, 158, 11, 0.25) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(245, 158, 11, 0.4) !important;
    }
    
    /* Footer - premium */
    .footer {
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        margin-top: 2rem;
    }
    
    .footer a {
        color: #f59e0b;
        text-decoration: none;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .metrics-row { flex-direction: column; }
        .deal-info { grid-template-columns: 1fr; }
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# DEAL SCENARIOS
# ============================================================================

DEAL_SCENARIOS = [
    {
        "id": "enterprise_saas",
        "title": "Enterprise SaaS Platform Deal",
        "company": "GlobalTech Industries",
        "deal_size": "$285,000",
        "acv": "$95,000",
        "timeline": "Q1 Close",
        "stage": "Negotiation",
        "stakeholders": [
            {"role": "VP of Engineering", "name": "Sarah Chen", "icon": "👩‍💻", "priority": "Technical Fit", "disposition": "Champion"},
            {"role": "CFO", "name": "Michael Torres", "icon": "💼", "priority": "ROI/Budget", "disposition": "Skeptic"},
            {"role": "CTO", "name": "David Park", "icon": "🔧", "priority": "Integration", "disposition": "Neutral"},
            {"role": "CEO", "name": "Jennifer Walsh", "icon": "👔", "priority": "Strategic Fit", "disposition": "Decision Maker"}
        ],
        "context": "GlobalTech is evaluating your platform for their engineering team of 500. They've completed a successful POC but the CFO is pushing back on budget. The CTO has concerns about integration with their legacy systems.",
        "meddic": {
            "M": {"status": "complete", "detail": "Pain: Manual processes costing 40+ engineering hours/week"},
            "E": {"status": "complete", "detail": "$1.2M annual cost of current inefficiency"},
            "D": {"status": "partial", "detail": "CEO has final sign-off, but CFO controls budget"},
            "D2": {"status": "complete", "detail": "Need to close by Feb 15 for Q1 budget allocation"},
            "I": {"status": "partial", "detail": "Technical validation done, awaiting security review"},
            "C": {"status": "complete", "detail": "VP of Engineering (Sarah) is internal champion"},
            "C2": {"status": "missing", "detail": "No direct competitor actively in deal"}
        }
    },
    {
        "id": "healthcare_ai",
        "title": "Healthcare AI Implementation",
        "company": "Metro Health Systems",
        "deal_size": "$450,000",
        "acv": "$150,000",
        "timeline": "60 Days",
        "stage": "Proposal Review",
        "stakeholders": [
            {"role": "Chief Medical Officer", "name": "Dr. Amanda Rivera", "icon": "👩‍⚕️", "priority": "Clinical Outcomes", "disposition": "Champion"},
            {"role": "VP of IT", "name": "Robert Kim", "icon": "💻", "priority": "Security/HIPAA", "disposition": "Skeptic"},
            {"role": "CFO", "name": "Lisa Thompson", "icon": "💰", "priority": "ROI Timeline", "disposition": "Neutral"},
            {"role": "CEO", "name": "James Morrison", "icon": "🏥", "priority": "Patient Experience", "disposition": "Decision Maker"}
        ],
        "context": "Metro Health is looking to implement AI-powered documentation to reduce physician burnout. The CMO is a strong champion, but IT has raised HIPAA compliance concerns. The CFO wants to see ROI within 6 months.",
        "meddic": {
            "M": {"status": "complete", "detail": "Physician burnout causing 15% turnover"},
            "E": {"status": "partial", "detail": "Estimated $2M annual cost, needs validation"},
            "D": {"status": "complete", "detail": "CEO makes final call, needs CMO + CFO alignment"},
            "D2": {"status": "complete", "detail": "Must decide by month-end for board approval"},
            "I": {"status": "missing", "detail": "Security review and BAA not yet completed"},
            "C": {"status": "complete", "detail": "CMO (Dr. Rivera) is active champion"},
            "C2": {"status": "partial", "detail": "Competitor quoted 20% lower"}
        }
    },
    {
        "id": "fintech_platform",
        "title": "FinTech Platform Expansion",
        "company": "Apex Financial Services",
        "deal_size": "$680,000",
        "acv": "$170,000",
        "timeline": "90 Days",
        "stage": "Executive Review",
        "stakeholders": [
            {"role": "Head of Product", "name": "Chris Martinez", "icon": "📱", "priority": "Feature Fit", "disposition": "Champion"},
            {"role": "Chief Risk Officer", "name": "Patricia Wong", "icon": "⚖️", "priority": "Compliance", "disposition": "Skeptic"},
            {"role": "CTO", "name": "Andrew Stevens", "icon": "🔐", "priority": "Security/Scale", "disposition": "Neutral"},
            {"role": "CEO", "name": "Marcus Johnson", "icon": "📊", "priority": "Market Position", "disposition": "Decision Maker"}
        ],
        "context": "Apex wants to modernize their trading platform. They're impressed with your demo but the CRO has concerns about regulatory compliance. The CEO is focused on competitive differentiation.",
        "meddic": {
            "M": {"status": "complete", "detail": "Legacy platform limiting growth, losing deals to competitors"},
            "E": {"status": "complete", "detail": "$5M revenue at risk from platform limitations"},
            "D": {"status": "complete", "detail": "CEO + Board approval required for deals >$500K"},
            "D2": {"status": "partial", "detail": "Soft deadline of Q2, but competitor pressure increasing"},
            "I": {"status": "partial", "detail": "Technical fit confirmed, compliance review ongoing"},
            "C": {"status": "complete", "detail": "Head of Product championing internally"},
            "C2": {"status": "complete", "detail": "Two competitors in final evaluation (Azure, AWS)"}
        }
    }
]

# ============================================================================
# OBJECTIONS DATABASE
# ============================================================================

OBJECTIONS = {
    "price": [
        {
            "objection": "Your solution is 30% more expensive than the competition. We need you to match their pricing or we'll have to go with them.",
            "stakeholder": "CFO",
            "responses": [
                {
                    "text": "I understand budget is a key concern. Let me show you the 3-year TCO comparison — when you factor in implementation time, maintenance costs, and the productivity gains our customers typically see, we actually deliver 40% better ROI.",
                    "score": 95,
                    "feedback": "Excellent! You reframed from price to value/TCO, which is the right move with finance stakeholders.",
                    "type": "excellent"
                },
                {
                    "text": "We can look at adjusting the payment terms — perhaps annual instead of upfront — to make the budget impact more manageable in Q1.",
                    "score": 75,
                    "feedback": "Good attempt at creative structuring, but you didn't address the core value proposition. CFOs want to see ROI, not just payment flexibility.",
                    "type": "good"
                },
                {
                    "text": "Let me check with my manager on what discount we can offer to close this deal.",
                    "score": 40,
                    "feedback": "This signals you're willing to discount without defending value. It weakens your position and sets a precedent for future negotiations.",
                    "type": "improve"
                }
            ]
        },
        {
            "objection": "We need a 25% discount to get this approved by finance. Our budget is fixed.",
            "stakeholder": "VP",
            "responses": [
                {
                    "text": "I hear you on the budget constraint. Rather than discounting, let me propose we phase the implementation — start with the core module this quarter, prove ROI, then expand. This way we fit your current budget and build the business case for full deployment.",
                    "score": 90,
                    "feedback": "Strong response! You protected price integrity while offering a creative solution that still gets the deal done.",
                    "type": "excellent"
                },
                {
                    "text": "A 25% discount would be difficult, but I can offer 15% if we can close by end of month and secure a 3-year commitment.",
                    "score": 70,
                    "feedback": "You negotiated instead of caving, but you still led with discount. Consider leading with value first, then negotiating terms.",
                    "type": "good"
                },
                {
                    "text": "I'll need to escalate this to see what we can do on pricing. What's the most you can pay?",
                    "score": 35,
                    "feedback": "Never ask the customer what they can pay — you're inviting them to lowball you. Always lead with value, not price.",
                    "type": "improve"
                }
            ]
        }
    ],
    "timing": [
        {
            "objection": "We love the solution, but we need to push this to next quarter. We're too busy with other initiatives right now.",
            "stakeholder": "VP",
            "responses": [
                {
                    "text": "I understand timing is tight. Help me understand — what's the cost of waiting another quarter? Based on what you shared about the 40 hours/week of manual work, that's roughly $200K in lost productivity. Would it make sense to discuss a lighter implementation approach that requires minimal IT bandwidth?",
                    "score": 92,
                    "feedback": "Excellent! You quantified the cost of inaction and offered a lower-friction path forward. This creates urgency without being pushy.",
                    "type": "excellent"
                },
                {
                    "text": "What if I could guarantee our implementation team could complete the rollout with less than 5 hours of your team's time?",
                    "score": 78,
                    "feedback": "Good attempt to reduce friction, but you didn't create urgency. The customer might still delay because they don't feel the pain of waiting.",
                    "type": "good"
                },
                {
                    "text": "No problem — let's reconnect next quarter. When should I reach back out?",
                    "score": 30,
                    "feedback": "You accepted the delay without creating any urgency. Deals that slip to 'next quarter' often die. Always try to understand and address the real objection.",
                    "type": "improve"
                }
            ]
        }
    ],
    "competition": [
        {
            "objection": "We're also evaluating [Competitor] and their offering looks very similar at a lower price point.",
            "stakeholder": "CTO",
            "responses": [
                {
                    "text": "That's smart to evaluate alternatives. Let me share what we typically hear from customers who've evaluated both: [Competitor] is strong on X, but when it comes to [your differentiator], we're the only solution that [specific capability]. Would it be helpful if I connected you with a customer who evaluated both and can share their decision criteria?",
                    "score": 94,
                    "feedback": "Excellent! You acknowledged the competition professionally, highlighted your differentiation, and offered social proof. Perfect competitive response.",
                    "type": "excellent"
                },
                {
                    "text": "I wouldn't trust [Competitor]'s numbers. They're known for overselling and underdelivering.",
                    "score": 25,
                    "feedback": "Never trash-talk competition. It makes you look desperate and unprofessional. Buyers lose trust in sellers who attack competitors.",
                    "type": "improve"
                },
                {
                    "text": "What specific capabilities are you comparing? I want to make sure we're showing you our full value.",
                    "score": 72,
                    "feedback": "Good discovery question, but you missed the opportunity to proactively position your differentiation. Don't wait — lead with your strengths.",
                    "type": "good"
                }
            ]
        }
    ],
    "authority": [
        {
            "objection": "I'm on board, but I need to get buy-in from my CEO before we can move forward. She's skeptical about new vendors.",
            "stakeholder": "VP",
            "responses": [
                {
                    "text": "That makes sense — CEO buy-in is critical. What specific concerns do you think she'll have? I'd like to help you build the internal business case. Also, would it be valuable if I joined that conversation to address any technical or strategic questions directly?",
                    "score": 88,
                    "feedback": "Great response! You're coaching your champion and offering to support them. Just be careful not to go over their head.",
                    "type": "excellent"
                },
                {
                    "text": "Would it help if I reached out directly to your CEO to share our executive briefing?",
                    "score": 45,
                    "feedback": "Be careful — going around your champion can damage trust. Always ask permission and offer to support, not replace, their internal selling.",
                    "type": "improve"
                },
                {
                    "text": "What does she typically need to see to approve a project like this? Let me make sure we have those materials ready.",
                    "score": 82,
                    "feedback": "Good discovery to understand the CEO's criteria. Consider also offering to coach your champion on how to present the case.",
                    "type": "good"
                }
            ]
        }
    ],
    "technical": [
        {
            "objection": "Our IT team has concerns about security and integration with our existing systems. We can't move forward until those are resolved.",
            "stakeholder": "CTO",
            "responses": [
                {
                    "text": "Absolutely — security is non-negotiable. Let's schedule a technical deep-dive with your IT team and our solutions architects. We'll walk through our SOC 2 compliance, our API architecture, and I'll bring a customer who had similar integration requirements to share their experience. Can we get that scheduled this week?",
                    "score": 93,
                    "feedback": "Excellent! You validated their concern, offered a concrete next step, and added social proof. The time-bound ask keeps momentum.",
                    "type": "excellent"
                },
                {
                    "text": "I can send over our security documentation and integration guides. Would that help address their concerns?",
                    "score": 65,
                    "feedback": "Documentation is a start, but technical concerns usually require conversation. Always try to get your technical team engaged directly.",
                    "type": "good"
                },
                {
                    "text": "What specific security certifications do you need? We can probably get those sorted out.",
                    "score": 55,
                    "feedback": "You're being reactive instead of proactive. Lead with your security credentials and certifications rather than waiting to be told what to provide.",
                    "type": "good"
                }
            ]
        }
    ]
}

# ============================================================================
# SESSION STATE
# ============================================================================

def init_session_state():
    if 'current_scenario' not in st.session_state:
        st.session_state.current_scenario = None
    if 'current_objection' not in st.session_state:
        st.session_state.current_objection = None
    if 'objection_index' not in st.session_state:
        st.session_state.objection_index = 0
    if 'score' not in st.session_state:
        st.session_state.score = 0
    if 'responses_made' not in st.session_state:
        st.session_state.responses_made = 0
    if 'practice_history' not in st.session_state:
        st.session_state.practice_history = []
    if 'show_feedback' not in st.session_state:
        st.session_state.show_feedback = None

init_session_state()

# ============================================================================
# UI COMPONENTS
# ============================================================================

def render_meddic_tracker(meddic_data):
    """Render MEDDIC/MEDDPICC tracker."""
    st.markdown("### 📊 MEDDIC Analysis")
    
    meddic_labels = {
        "M": "Metrics",
        "E": "Economic Buyer",
        "D": "Decision Criteria",
        "D2": "Decision Process",
        "I": "Identify Pain",
        "C": "Champion",
        "C2": "Competition"
    }
    
    for letter, data in meddic_data.items():
        status_class = f"meddic-status-{data['status']}"
        status_icon = "✅" if data['status'] == 'complete' else ("⚠️" if data['status'] == 'partial' else "❌")
        
        col1, col2 = st.columns([1, 5])
        with col1:
            st.markdown(f"**{status_icon} {letter}**")
        with col2:
            st.markdown(f"*{meddic_labels[letter]}*: {data['detail']}")

def render_stakeholder_card(stakeholder):
    """Render a stakeholder card."""
    disposition_colors = {
        "Champion": "🟢",
        "Skeptic": "🔴", 
        "Neutral": "🟡",
        "Decision Maker": "🔵"
    }
    
    st.markdown(f"""
    <div class="stakeholder-avatar">
        <div class="avatar-icon">{stakeholder['icon']}</div>
        <div class="avatar-info">
            <h4>{stakeholder['name']} | {stakeholder['role']}</h4>
            <p>{disposition_colors.get(stakeholder['disposition'], '⚪')} {stakeholder['disposition']} • Priority: {stakeholder['priority']}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

def get_random_objection():
    """Get a random objection from the database."""
    category = random.choice(list(OBJECTIONS.keys()))
    objection = random.choice(OBJECTIONS[category])
    return category, objection

def handle_response(response):
    """Handle user's response selection."""
    st.session_state.show_feedback = response
    st.session_state.score += response['score']
    st.session_state.responses_made += 1
    st.session_state.practice_history.append({
        "objection": st.session_state.current_objection,
        "response": response,
        "timestamp": datetime.now().isoformat()
    })

# ============================================================================
# MAIN APP
# ============================================================================

def main():
    # Premium Header
    st.markdown("""
    <div class="nexus-header">
        <div class="version-badge">v2.0</div>
        <div class="nexus-logo">
            <div class="nexus-logo-icon">🏆</div>
            <span class="nexus-logo-text">BASIN :: NEXUS</span>
        </div>
        <h1 class="nexus-title">AE Closing Practice</h1>
        <p class="nexus-subtitle">Master enterprise deal closing • MEDDIC framework • Objection handling</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Metrics Row
    st.markdown("""
    <div class="metrics-row">
        <div class="metric-card">
            <div class="metric-value">3</div>
            <div class="metric-label">Scenarios</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">MEDDIC</div>
            <div class="metric-label">Framework</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">15+</div>
            <div class="metric-label">Objections</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">100</div>
            <div class="metric-label">Score Max</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### 📈 Your Session")
        
        if st.session_state.responses_made > 0:
            avg_score = st.session_state.score / st.session_state.responses_made
            st.metric("Average Score", f"{avg_score:.0f}/100")
            st.metric("Objections Handled", st.session_state.responses_made)
            
            # Performance grade
            if avg_score >= 85:
                grade = "🏆 Closer"
            elif avg_score >= 70:
                grade = "📈 Solid"
            elif avg_score >= 50:
                grade = "🔄 Learning"
            else:
                grade = "📚 Practice More"
            st.markdown(f"**Grade:** {grade}")
        else:
            st.markdown("*Start practicing to see your stats*")
        
        st.markdown("---")
        st.markdown("### 🎯 Practice Modes")
        mode = st.radio(
            "Select mode:",
            ["Full Deal Scenario", "Objection Handling", "MEDDIC Review"],
            label_visibility="collapsed"
        )
        
        st.markdown("---")
        st.markdown("### 📚 Frameworks")
        st.markdown("""
        **MEDDIC**
        - **M**etrics
        - **E**conomic Buyer
        - **D**ecision Criteria
        - **D**ecision Process
        - **I**dentify Pain
        - **C**hampion
        """)
        
        if st.button("🔄 Reset Session"):
            st.session_state.score = 0
            st.session_state.responses_made = 0
            st.session_state.practice_history = []
            st.session_state.current_objection = None
            st.session_state.show_feedback = None
            st.rerun()
    
    # Main content based on mode
    if mode == "Full Deal Scenario":
        st.markdown("### 🏢 Select a Deal Scenario")
        
        cols = st.columns(3)
        for i, scenario in enumerate(DEAL_SCENARIOS):
            with cols[i % 3]:
                with st.container():
                    st.markdown(f"**{scenario['title']}**")
                    st.markdown(f"*{scenario['company']}*")
                    st.markdown(f"💰 {scenario['deal_size']} | ⏰ {scenario['timeline']}")
                    if st.button(f"Practice This Deal", key=f"scenario_{i}"):
                        st.session_state.current_scenario = scenario
                        st.rerun()
        
        # Show selected scenario
        if st.session_state.current_scenario:
            scenario = st.session_state.current_scenario
            
            st.markdown("---")
            st.markdown(f"""
            <div class="scenario-card">
                <div class="scenario-title">{scenario['title']}</div>
                <div class="scenario-subtitle">{scenario['company']} | {scenario['stage']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            # Deal metrics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Deal Size", scenario['deal_size'])
            with col2:
                st.metric("ACV", scenario['acv'])
            with col3:
                st.metric("Timeline", scenario['timeline'])
            with col4:
                st.metric("Stage", scenario['stage'])
            
            # Context
            st.markdown("### 📋 Situation")
            st.info(scenario['context'])
            
            # Stakeholders
            st.markdown("### 👥 Stakeholders")
            cols = st.columns(2)
            for i, stakeholder in enumerate(scenario['stakeholders']):
                with cols[i % 2]:
                    render_stakeholder_card(stakeholder)
            
            # MEDDIC
            render_meddic_tracker(scenario['meddic'])
            
            # Practice objection
            st.markdown("---")
            st.markdown("### 🎯 Handle This Objection")
            
            if st.button("🎲 Generate Objection", use_container_width=True):
                category, objection = get_random_objection()
                st.session_state.current_objection = objection
                st.session_state.show_feedback = None
                st.rerun()
            
            if st.session_state.current_objection:
                objection = st.session_state.current_objection
                
                st.markdown(f"""
                <div class="objection-card">
                    <div class="objection-label">💬 {objection['stakeholder']} says:</div>
                    <div class="objection-text">"{objection['objection']}"</div>
                </div>
                """, unsafe_allow_html=True)
                
                # Show responses
                if not st.session_state.show_feedback:
                    st.markdown("**How do you respond?**")
                    
                    # Shuffle responses for each display
                    responses = objection['responses'].copy()
                    random.shuffle(responses)
                    
                    for i, response in enumerate(responses):
                        if st.button(response['text'], key=f"response_{i}", use_container_width=True):
                            handle_response(response)
                            st.rerun()
                
                # Show feedback
                if st.session_state.show_feedback:
                    feedback = st.session_state.show_feedback
                    feedback_class = f"feedback-{feedback['type']}"
                    
                    st.markdown(f"""
                    <div class="{feedback_class}">
                        <h4>Score: {feedback['score']}/100 {'🏆' if feedback['score'] >= 85 else ('👍' if feedback['score'] >= 70 else '📚')}</h4>
                        <p>{feedback['feedback']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    if st.button("Next Objection →"):
                        category, objection = get_random_objection()
                        st.session_state.current_objection = objection
                        st.session_state.show_feedback = None
                        st.rerun()
    
    elif mode == "Objection Handling":
        st.markdown("### 🎯 Rapid-Fire Objection Handling")
        st.markdown("Practice responding to common enterprise sales objections.")
        
        # Category filter
        categories = ["All"] + list(OBJECTIONS.keys())
        selected_category = st.selectbox("Filter by category:", categories)
        
        if st.button("🎲 New Objection", use_container_width=True):
            if selected_category == "All":
                category, objection = get_random_objection()
            else:
                objection = random.choice(OBJECTIONS[selected_category])
            st.session_state.current_objection = objection
            st.session_state.show_feedback = None
            st.rerun()
        
        if st.session_state.current_objection:
            objection = st.session_state.current_objection
            
            st.markdown(f"""
            <div class="objection-card">
                <div class="objection-label">💬 {objection['stakeholder']} says:</div>
                <div class="objection-text">"{objection['objection']}"</div>
            </div>
            """, unsafe_allow_html=True)
            
            if not st.session_state.show_feedback:
                st.markdown("**Choose your response:**")
                
                responses = objection['responses'].copy()
                random.shuffle(responses)
                
                for i, response in enumerate(responses):
                    if st.button(response['text'], key=f"obj_response_{i}", use_container_width=True):
                        handle_response(response)
                        st.rerun()
            
            if st.session_state.show_feedback:
                feedback = st.session_state.show_feedback
                feedback_class = f"feedback-{feedback['type']}"
                
                st.markdown(f"""
                <div class="{feedback_class}">
                    <h4>Score: {feedback['score']}/100</h4>
                    <p>{feedback['feedback']}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Show all responses for learning
                st.markdown("### 📚 All Responses Ranked:")
                for r in sorted(objection['responses'], key=lambda x: x['score'], reverse=True):
                    icon = "🏆" if r['score'] >= 85 else ("👍" if r['score'] >= 70 else "📚")
                    st.markdown(f"**{icon} {r['score']}pts:** {r['text'][:100]}...")
    
    elif mode == "MEDDIC Review":
        st.markdown("### 📊 MEDDIC Deal Review")
        st.markdown("Analyze deals through the MEDDIC framework.")
        
        # Show all scenarios for MEDDIC analysis
        for scenario in DEAL_SCENARIOS:
            with st.expander(f"🏢 {scenario['company']} — {scenario['title']}", expanded=False):
                # Quick stats
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Deal Size", scenario['deal_size'])
                with col2:
                    st.metric("Stage", scenario['stage'])
                with col3:
                    # Calculate MEDDIC score
                    complete = sum(1 for m in scenario['meddic'].values() if m['status'] == 'complete')
                    partial = sum(1 for m in scenario['meddic'].values() if m['status'] == 'partial')
                    score = (complete * 100 + partial * 50) / len(scenario['meddic'])
                    st.metric("MEDDIC Score", f"{score:.0f}%")
                
                # MEDDIC breakdown
                render_meddic_tracker(scenario['meddic'])
                
                # Recommendations
                st.markdown("### 🎯 Recommended Actions")
                for letter, data in scenario['meddic'].items():
                    if data['status'] != 'complete':
                        st.warning(f"**{letter}:** {data['detail']}")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div class="footer">
        <strong>BASIN::NEXUS</strong> | AE Closing Practice<br>
        Built by <a href="https://basinleon.com">Leon Basin</a> | 
        <a href="https://github.com/BasinLeon">GitHub</a>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
