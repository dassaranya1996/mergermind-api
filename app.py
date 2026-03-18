"""
MergerMind Mock API Server
VodafoneThree Subscriber Migration Orchestrator
================================================
Deploy: Render.com free tier
"""

from flask import Flask, jsonify, request
from datetime import datetime
import random

app = Flask(__name__)

# ========== VODAFONE SUBSCRIBERS ==========
VODAFONE_SUBSCRIBERS = {
    "happy": {
        "VOD-UK-29847561": {
            "subscriber_id": "VOD-UK-29847561", "full_name": "Sarah Mitchell",
            "email": "s.mitchell@email.co.uk", "phone": "+447700123456",
            "source_brand": "Vodafone", "account_type": "Consumer",
            "tenure_months": 48, "current_arpu": 42.50,
            "contract_end_date": "2026-09-15", "loyalty_tier": "Gold",
            "complaint_count_12m": 0, "sim_count": 1,
            "postcode_area": "SW1A", "device_type": "iPhone 16 Pro",
            "billing_address": "42 Victoria Street, London, SW1A 0PW",
            "plan": {"plan_id": "VOD-RED-UNLIM", "plan_name": "Vodafone Red Unlimited", "data_allowance_gb": -1, "voice_minutes": -1, "monthly_price": 45.00, "includes_roaming": True, "is_5g_enabled": True, "contract_type": "PayMonthly", "special_perks": ["YouTube Premium", "Disney+"]},
            "usage_history": {"avg_data_gb_monthly": 18.5, "avg_voice_mins_monthly": 120, "avg_sms_monthly": 45, "roaming_months_12m": 3, "international_calls_monthly": 5}
        },
        "VOD-UK-10234876": {
            "subscriber_id": "VOD-UK-10234876", "full_name": "David Chen",
            "email": "d.chen@gmail.com", "phone": "+447712345678",
            "source_brand": "Vodafone", "account_type": "Consumer",
            "tenure_months": 24, "current_arpu": 28.00,
            "contract_end_date": "2027-01-20", "loyalty_tier": "Silver",
            "complaint_count_12m": 0, "sim_count": 1,
            "postcode_area": "E1", "device_type": "Samsung Galaxy S25",
            "billing_address": "15 Commercial Street, London, E1 6LT",
            "plan": {"plan_id": "VOD-RED-30", "plan_name": "Vodafone Red 30GB", "data_allowance_gb": 30, "voice_minutes": -1, "monthly_price": 28.00, "includes_roaming": True, "is_5g_enabled": True, "contract_type": "PayMonthly", "special_perks": ["Spotify Premium"]},
            "usage_history": {"avg_data_gb_monthly": 12.3, "avg_voice_mins_monthly": 85, "avg_sms_monthly": 20, "roaming_months_12m": 1, "international_calls_monthly": 2}
        }
    },
    "warning": {
        "VOD-UK-55891234": {
            "subscriber_id": "VOD-UK-55891234", "full_name": "Emma Williams",
            "email": "emma.w@outlook.com", "phone": "+447798765432",
            "source_brand": "Vodafone", "account_type": "Consumer",
            "tenure_months": 60, "current_arpu": 55.00,
            "contract_end_date": "2026-05-01", "loyalty_tier": "Gold",
            "complaint_count_12m": 2, "sim_count": 2,
            "postcode_area": "LS1", "device_type": "iPhone 15 Pro Max",
            "billing_address": "88 Briggate, Leeds, LS1 6HD",
            "plan": {"plan_id": "VOD-RED-100", "plan_name": "Vodafone Red 100GB", "data_allowance_gb": 100, "voice_minutes": -1, "monthly_price": 55.00, "includes_roaming": True, "is_5g_enabled": True, "contract_type": "PayMonthly", "special_perks": ["Apple TV+", "Amazon Prime Video"]},
            "usage_history": {"avg_data_gb_monthly": 42.0, "avg_voice_mins_monthly": 200, "avg_sms_monthly": 60, "roaming_months_12m": 4, "international_calls_monthly": 15}
        }
    },
    "crisis": {
        "VOD-UK-99100200": {
            "subscriber_id": "VOD-UK-99100200", "full_name": "Robert Pemberton",
            "email": "r.pemberton@pemberton-group.co.uk", "phone": "+447800999888",
            "source_brand": "Vodafone", "account_type": "Business",
            "tenure_months": 84, "current_arpu": 95.00,
            "contract_end_date": "2026-06-15", "loyalty_tier": "Platinum",
            "complaint_count_12m": 3, "sim_count": 3,
            "postcode_area": "BN1", "device_type": "iPhone 16 Pro Max",
            "billing_address": "7 Ship Street, Brighton, BN1 1AD",
            "plan": {"plan_id": "VOD-BIZ-PREMIUM", "plan_name": "Vodafone Business Premium Unlimited", "data_allowance_gb": -1, "voice_minutes": -1, "monthly_price": 95.00, "includes_roaming": True, "is_5g_enabled": True, "contract_type": "PayMonthly", "special_perks": ["Priority Support", "International Calls 100", "Cloud Storage 1TB"]},
            "usage_history": {"avg_data_gb_monthly": 65.0, "avg_voice_mins_monthly": 380, "avg_sms_monthly": 90, "roaming_months_12m": 8, "international_calls_monthly": 40}
        }
    }
}

# ========== THREE SUBSCRIBERS ==========
THREE_SUBSCRIBERS = {
    "happy": {
        "THREE-CON-78234": {
            "subscriber_id": "THREE-CON-78234", "full_name": "Priya Sharma",
            "email": "priya.sharma@email.com", "phone": "+447923456789",
            "source_brand": "Three", "account_type": "Consumer",
            "tenure_months": 36, "current_arpu": 35.00,
            "contract_end_date": "2026-12-01", "loyalty_tier": "Silver",
            "complaint_count_12m": 0, "sim_count": 1,
            "postcode_area": "B1", "device_type": "Google Pixel 9 Pro",
            "billing_address": "23 New Street, Birmingham, B1 1HQ",
            "plan": {"plan_id": "THREE-UNLIM-5G", "plan_name": "Three Unlimited 5G", "data_allowance_gb": -1, "voice_minutes": -1, "monthly_price": 35.00, "includes_roaming": True, "is_5g_enabled": True, "contract_type": "PayMonthly", "special_perks": ["Go Roam"]},
            "usage_history": {"avg_data_gb_monthly": 25.0, "avg_voice_mins_monthly": 95, "avg_sms_monthly": 30, "roaming_months_12m": 2, "international_calls_monthly": 8}
        },
        "THREE-CON-44001": {
            "subscriber_id": "THREE-CON-44001", "full_name": "Tom Brennan",
            "email": "tom.brennan@proton.me", "phone": "+447456001234",
            "source_brand": "Three", "account_type": "Consumer",
            "tenure_months": 12, "current_arpu": 20.00,
            "contract_end_date": "2027-03-15", "loyalty_tier": "Bronze",
            "complaint_count_12m": 0, "sim_count": 1,
            "postcode_area": "CF10", "device_type": "iPhone SE (2025)",
            "billing_address": "9 St Mary Street, Cardiff, CF10 1AT",
            "plan": {"plan_id": "THREE-ADV-12", "plan_name": "Three Advanced 12GB", "data_allowance_gb": 12, "voice_minutes": -1, "monthly_price": 20.00, "includes_roaming": False, "is_5g_enabled": False, "contract_type": "SIMOnly", "special_perks": []},
            "usage_history": {"avg_data_gb_monthly": 8.5, "avg_voice_mins_monthly": 40, "avg_sms_monthly": 15, "roaming_months_12m": 0, "international_calls_monthly": 0}
        }
    },
    "warning": {
        "THREE-CON-62100": {
            "subscriber_id": "THREE-CON-62100", "full_name": "Aisha Khan",
            "email": "aisha.khan@email.co.uk", "phone": "+447934567890",
            "source_brand": "Three", "account_type": "Consumer",
            "tenure_months": 72, "current_arpu": 48.00,
            "contract_end_date": "2026-07-20", "loyalty_tier": "Gold",
            "complaint_count_12m": 1, "sim_count": 2,
            "postcode_area": "G1", "device_type": "Samsung Galaxy S25 Ultra",
            "billing_address": "30 Buchanan Street, Glasgow, G1 3JX",
            "plan": {"plan_id": "THREE-ADV-100", "plan_name": "Three Advanced 100GB", "data_allowance_gb": 100, "voice_minutes": -1, "monthly_price": 48.00, "includes_roaming": True, "is_5g_enabled": True, "contract_type": "PayMonthly", "special_perks": ["Go Roam", "Netflix Basic"]},
            "usage_history": {"avg_data_gb_monthly": 55.0, "avg_voice_mins_monthly": 250, "avg_sms_monthly": 80, "roaming_months_12m": 5, "international_calls_monthly": 20}
        }
    },
    "crisis": {
        "THREE-BIZ-00384": {
            "subscriber_id": "THREE-BIZ-00384", "full_name": "James Thornton",
            "email": "j.thornton@thornton-corp.co.uk", "phone": "+447911987654",
            "source_brand": "Three", "account_type": "Business",
            "tenure_months": 96, "current_arpu": 128.00,
            "contract_end_date": "2026-04-30", "loyalty_tier": "Platinum",
            "complaint_count_12m": 4, "sim_count": 5,
            "postcode_area": "M1", "device_type": "Samsung Galaxy S25 Ultra",
            "billing_address": "15 Deansgate, Manchester, M1 1SQ",
            "plan": {"plan_id": "THREE-BIZ-UNLIM-MULTI", "plan_name": "Three Business Unlimited Multi-SIM", "data_allowance_gb": -1, "voice_minutes": -1, "monthly_price": 135.00, "includes_roaming": True, "is_5g_enabled": True, "contract_type": "PayMonthly", "special_perks": ["Priority Support", "International Calls 50", "Teams Integration"]},
            "usage_history": {"avg_data_gb_monthly": 85.0, "avg_voice_mins_monthly": 450, "avg_sms_monthly": 120, "roaming_months_12m": 6, "international_calls_monthly": 35}
        }
    }
}

# ========== MOCN COVERAGE ==========
MOCN_COVERAGE = {
    "happy": {
        "SW1A": {"postcode_area": "SW1A", "mocn_status": "Active", "expected_go_live": None, "nearest_active_site_km": 0.0, "current_4g_speed_mbps": 45.2, "post_mocn_projected_speed_mbps": 62.0, "sites_enabled": 12, "total_sites_planned": 12},
        "E1": {"postcode_area": "E1", "mocn_status": "Active", "expected_go_live": None, "nearest_active_site_km": 0.0, "current_4g_speed_mbps": 38.7, "post_mocn_projected_speed_mbps": 55.0, "sites_enabled": 8, "total_sites_planned": 8},
        "B1": {"postcode_area": "B1", "mocn_status": "Active", "expected_go_live": None, "nearest_active_site_km": 0.0, "current_4g_speed_mbps": 32.5, "post_mocn_projected_speed_mbps": 48.0, "sites_enabled": 6, "total_sites_planned": 6},
        "CF10": {"postcode_area": "CF10", "mocn_status": "Active", "expected_go_live": None, "nearest_active_site_km": 0.0, "current_4g_speed_mbps": 28.0, "post_mocn_projected_speed_mbps": 42.0, "sites_enabled": 4, "total_sites_planned": 4},
    },
    "warning": {
        "LS1": {"postcode_area": "LS1", "mocn_status": "Planned", "expected_go_live": "2026-08-01", "nearest_active_site_km": 1.8, "current_4g_speed_mbps": 22.0, "post_mocn_projected_speed_mbps": 40.0, "sites_enabled": 2, "total_sites_planned": 7},
        "G1": {"postcode_area": "G1", "mocn_status": "Planned", "expected_go_live": "2026-07-15", "nearest_active_site_km": 2.1, "current_4g_speed_mbps": 20.5, "post_mocn_projected_speed_mbps": 38.0, "sites_enabled": 3, "total_sites_planned": 9},
    },
    "crisis": {
        "M1": {"postcode_area": "M1", "mocn_status": "Planned", "expected_go_live": "2026-09-01", "nearest_active_site_km": 3.2, "current_4g_speed_mbps": 18.5, "post_mocn_projected_speed_mbps": 32.0, "sites_enabled": 1, "total_sites_planned": 11},
        "BN1": {"postcode_area": "BN1", "mocn_status": "Not Available", "expected_go_live": "2027-01-01", "nearest_active_site_km": 8.5, "current_4g_speed_mbps": 15.0, "post_mocn_projected_speed_mbps": 35.0, "sites_enabled": 0, "total_sites_planned": 5},
    }
}
MOCN_DEFAULT = {"mocn_status": "Active", "expected_go_live": None, "nearest_active_site_km": 0.0, "current_4g_speed_mbps": 30.0, "post_mocn_projected_speed_mbps": 45.0, "sites_enabled": 5, "total_sites_planned": 5}

# ========== UNIFIED PLAN CATALOG ==========
UNIFIED_PLANS = [
    {"plan_id": "VT-ULTIMATE", "plan_name": "VodafoneThree Ultimate", "brand": "VodafoneThree", "data_allowance_gb": -1, "voice_minutes": -1, "monthly_price": 45.00, "includes_roaming": True, "is_5g_enabled": True, "contract_type": "PayMonthly", "special_perks": ["YouTube Premium", "Disney+", "Go Roam"], "available_brands": ["Vodafone", "Three"], "mocn_required": False, "migration_priority": 1},
    {"plan_id": "VT-PLUS-100", "plan_name": "VodafoneThree Plus 100", "brand": "VodafoneThree", "data_allowance_gb": 100, "voice_minutes": -1, "monthly_price": 35.00, "includes_roaming": True, "is_5g_enabled": True, "contract_type": "PayMonthly", "special_perks": ["Netflix Basic"], "available_brands": ["Vodafone", "Three"], "mocn_required": False, "migration_priority": 2},
    {"plan_id": "VT-ESSENTIAL-30", "plan_name": "VodafoneThree Essential 30", "brand": "VodafoneThree", "data_allowance_gb": 30, "voice_minutes": -1, "monthly_price": 28.00, "includes_roaming": True, "is_5g_enabled": True, "contract_type": "PayMonthly", "special_perks": ["Spotify Premium"], "available_brands": ["Vodafone", "Three"], "mocn_required": False, "migration_priority": 3},
    {"plan_id": "VT-STARTER-12", "plan_name": "VodafoneThree Starter 12", "brand": "VodafoneThree", "data_allowance_gb": 12, "voice_minutes": -1, "monthly_price": 18.00, "includes_roaming": False, "is_5g_enabled": False, "contract_type": "SIMOnly", "special_perks": [], "available_brands": ["Vodafone", "Three"], "mocn_required": False, "migration_priority": 4},
    {"plan_id": "VT-BIZ-ENTERPRISE", "plan_name": "VodafoneThree Business Enterprise", "brand": "VodafoneThree", "data_allowance_gb": -1, "voice_minutes": -1, "monthly_price": 85.00, "includes_roaming": True, "is_5g_enabled": True, "contract_type": "PayMonthly", "special_perks": ["Priority Support", "International Calls 100", "Cloud Storage 1TB", "Teams Integration"], "available_brands": ["Vodafone", "Three"], "mocn_required": False, "migration_priority": 1},
    {"plan_id": "VT-BIZ-STANDARD", "plan_name": "VodafoneThree Business Standard", "brand": "VodafoneThree", "data_allowance_gb": -1, "voice_minutes": -1, "monthly_price": 55.00, "includes_roaming": True, "is_5g_enabled": True, "contract_type": "PayMonthly", "special_perks": ["Priority Support", "International Calls 30"], "available_brands": ["Vodafone", "Three"], "mocn_required": False, "migration_priority": 2},
    {"plan_id": "VOXI-45", "plan_name": "VOXI 45GB", "brand": "VOXI", "data_allowance_gb": 45, "voice_minutes": -1, "monthly_price": 20.00, "includes_roaming": False, "is_5g_enabled": True, "contract_type": "SIMOnly", "special_perks": ["Endless Social Media", "Endless Video"], "available_brands": ["VOXI"], "mocn_required": False, "migration_priority": 1},
    {"plan_id": "SMARTY-MONTHLY", "plan_name": "SMARTY Unlimited Monthly", "brand": "SMARTY", "data_allowance_gb": -1, "voice_minutes": -1, "monthly_price": 16.00, "includes_roaming": False, "is_5g_enabled": True, "contract_type": "SIMOnly", "special_perks": [], "available_brands": ["SMARTY"], "mocn_required": False, "migration_priority": 1},
    {"plan_id": "SMARTY-8", "plan_name": "SMARTY 8GB", "brand": "SMARTY", "data_allowance_gb": 8, "voice_minutes": -1, "monthly_price": 6.00, "includes_roaming": False, "is_5g_enabled": False, "contract_type": "SIMOnly", "special_perks": [], "available_brands": ["SMARTY"], "mocn_required": False, "migration_priority": 2},
    {"plan_id": "TM-VALUE-15", "plan_name": "Talkmobile Value 15GB", "brand": "Talkmobile", "data_allowance_gb": 15, "voice_minutes": -1, "monthly_price": 12.00, "includes_roaming": False, "is_5g_enabled": False, "contract_type": "SIMOnly", "special_perks": [], "available_brands": ["Talkmobile"], "mocn_required": False, "migration_priority": 1},
]

# ========== HELPERS ==========
def lookup_subscriber(store, sid, scenario):
    if scenario in store and sid in store[scenario]:
        return store[scenario][sid]
    for sc in ["happy", "warning", "crisis"]:
        if sc in store and sid in store[sc]:
            return store[sc][sid]
    return None

def lookup_mocn(postcode, scenario):
    pc = postcode.upper()
    if scenario in MOCN_COVERAGE and pc in MOCN_COVERAGE[scenario]:
        return MOCN_COVERAGE[scenario][pc]
    for sc in ["happy", "warning", "crisis"]:
        if sc in MOCN_COVERAGE and pc in MOCN_COVERAGE[sc]:
            return MOCN_COVERAGE[sc][pc]
    r = MOCN_DEFAULT.copy()
    r["postcode_area"] = pc
    return r

# ========== ROUTES ==========
@app.route("/", methods=["GET"])
def index():
    return jsonify({"service": "MergerMind Mock API", "version": "1.0.0", "health": "/health"})

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "timestamp": datetime.utcnow().isoformat() + "Z"})

@app.route("/api/vodafone/subscriber/<sid>", methods=["GET"])
def get_vodafone(sid):
    s = request.args.get("scenario", "happy")
    r = lookup_subscriber(VODAFONE_SUBSCRIBERS, sid, s)
    return jsonify(r) if r else (jsonify({"error": "Subscriber not found", "subscriber_id": sid}), 404)

@app.route("/api/three/subscriber/<sid>", methods=["GET"])
def get_three(sid):
    s = request.args.get("scenario", "happy")
    r = lookup_subscriber(THREE_SUBSCRIBERS, sid, s)
    return jsonify(r) if r else (jsonify({"error": "Subscriber not found", "subscriber_id": sid}), 404)

@app.route("/api/mocn/coverage/<postcode>", methods=["GET"])
def get_mocn(postcode):
    s = request.args.get("scenario", "happy")
    return jsonify(lookup_mocn(postcode, s))

@app.route("/api/plans/catalog", methods=["GET"])
def get_plans():
    b = request.args.get("brand")
    plans = [p for p in UNIFIED_PLANS if p["brand"].lower() == b.lower()] if b else UNIFIED_PLANS
    return jsonify({"plans": plans, "catalog_version": "2026.03", "last_updated": "2026-03-15T00:00:00Z", "total_plans": len(plans)})

@app.route("/api/genai/draft-communication", methods=["POST"])
def draft_comms():
    d = request.get_json() or {}
    name = d.get("subscriber_name", "Valued Customer")
    brand = d.get("source_brand", "Vodafone")
    old_plan = d.get("old_plan_name", "your current plan")
    old_price = d.get("old_plan_price", 0)
    new_plan = d.get("new_plan_name", "your new plan")
    new_price = d.get("new_plan_price", 0)
    changes = d.get("changes_summary", "")
    risk = d.get("risk_category", "Low")

    voices = {
        "Vodafone": ("professional and confident", "Dear", "Warm regards,\nThe Vodafone Team"),
        "Three": ("friendly and straightforward", "Hi", "Cheers,\nTeam Three"),
        "VOXI": ("young, casual and fun", "Hey", "Stay connected!\nVOXI crew"),
        "SMARTY": ("simple and direct", "Hello", "Thanks,\nSMARTY"),
        "Talkmobile": ("value-focused and clear", "Dear", "Best wishes,\nTalkmobile Team")
    }
    tone, greet, sign = voices.get(brand, voices["Vodafone"])

    diff = new_price - old_price
    price_msg = (
        f"Your monthly cost stays the same at \u00a3{new_price:.2f}." if abs(diff) < 0.01 else
        f"Great news \u2014 your monthly cost decreases from \u00a3{old_price:.2f} to \u00a3{new_price:.2f}." if diff < 0 else
        f"Your monthly cost will change from \u00a3{old_price:.2f} to \u00a3{new_price:.2f}."
    )

    body = f"""{greet} {name},

We are writing to let you know about an exciting change. As part of the VodafoneThree merger, we are upgrading your mobile experience.

What is changing:
Your current plan ({old_plan}) will be migrated to {new_plan}. {price_msg}

What stays the same:
Your phone number, device, and contacts remain exactly the same. There is no action required on your part.

{changes}

Your migration is scheduled to complete automatically. If you have any questions, our dedicated migration support team is here to help at 0800 100 200.

{sign}"""

    return jsonify({
        "draft_email_subject": f"Your {brand} plan is being upgraded \u2014 here is what you need to know",
        "draft_email_body": body,
        "brand_voice_used": tone,
        "confidence_score": 0.92 if risk == "Low" else 0.85 if risk == "Medium" else 0.78,
        "generated_at": datetime.utcnow().isoformat() + "Z"
    })

@app.route("/api/genai/generate-offer", methods=["POST"])
def gen_offer():
    d = request.get_json() or {}
    arpu = d.get("current_arpu", 40)
    tenure = d.get("tenure_months", 12)
    risk_score = d.get("risk_score", 50)
    risk_cat = d.get("risk_category", "Medium")
    top_factor = d.get("top_risk_factor", "Unknown")
    name = d.get("subscriber_name", "Valued Customer")
    mocn = d.get("mocn_status", "Active")

    base = min(arpu * (0.35 if risk_cat == "Critical" else 0.25), 75 if risk_cat == "Critical" else 50)
    tenure_bonus = min(tenure / 12 * 5, 25)
    total = round(base + tenure_bonus, 2)
    needs_approval = total > 50

    comps = [{"component_type": "plan_discount", "component_value": round(base, 2), "component_description": f"Monthly plan discount for {risk_cat.lower()}-risk retention"}]
    if tenure >= 48:
        comps.append({"component_type": "loyalty_bonus", "component_value": round(tenure_bonus, 2), "component_description": f"Loyalty reward for {tenure // 12} years of service"})
    if mocn != "Active":
        comps.append({"component_type": "mocn_priority", "component_value": 0, "component_description": "Priority MOCN activation when available in your area"})
    if arpu > 80:
        comps.append({"component_type": "device_upgrade", "component_value": 0, "component_description": "Free device upgrade to latest model at next renewal"})
    if risk_score > 80:
        comps.append({"component_type": "data_boost", "component_value": 0, "component_description": "Complimentary unlimited data for 6 months"})

    desc = f"Personalized retention package for {name}: \u00a3{total:.2f}/month discount for 12 months"
    if tenure >= 48:
        desc += f", plus loyalty bonus recognizing {tenure // 12} years of service"
    if mocn != "Active":
        desc += ", with priority MOCN network activation"

    just = f"Subscriber has {tenure} months tenure with \u00a3{arpu:.2f} ARPU (annual value: \u00a3{arpu * 12:.2f}). Churn risk score is {risk_score}/100 ({risk_cat}), primarily driven by {top_factor}. Retention offer cost of \u00a3{total * 12:.2f}/year is justified against potential annual revenue loss of \u00a3{arpu * 12:.2f}. ROI: {((arpu * 12) / max(total * 12, 1)):.1f}x."

    return jsonify({
        "offer_description": desc, "offer_monthly_value": total, "offer_duration_months": 12,
        "offer_justification": just, "offer_components": comps, "requires_manager_approval": needs_approval,
        "estimated_retention_probability": min(0.95, 0.60 + (total / arpu) * 0.4) if arpu > 0 else 0.5
    })

@app.route("/api/migration/execute", methods=["POST"])
def execute_migration():
    d = request.get_json() or {}
    sid = d.get("subscriber_id", "UNKNOWN")
    return jsonify({
        "status": "SUCCESS", "confirmation_id": f"MIG-{sid}-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}",
        "subscriber_id": sid, "legacy_plan_deactivated": True, "legacy_plan_id": d.get("legacy_plan_id", ""),
        "unified_plan_activated": True, "unified_plan_id": d.get("unified_plan_id", ""),
        "new_plan_active_date": datetime.utcnow().isoformat() + "Z",
        "migration_cost_gbp": round(random.uniform(1.20, 2.80), 2),
        "provisioning_status": "COMPLETE", "sim_update_required": False, "mocn_handover_configured": True
    })

@app.route("/api/subscribers/list", methods=["GET"])
def list_subs():
    result = {"vodafone": {}, "three": {}}
    for sc in ["happy", "warning", "crisis"]:
        if sc in VODAFONE_SUBSCRIBERS:
            result["vodafone"][sc] = [{"id": k, "name": v["full_name"], "risk_profile": sc} for k, v in VODAFONE_SUBSCRIBERS[sc].items()]
        if sc in THREE_SUBSCRIBERS:
            result["three"][sc] = [{"id": k, "name": v["full_name"], "risk_profile": sc} for k, v in THREE_SUBSCRIBERS[sc].items()]
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
