from ai_explainer import explain_log

test_log = {
    "timestamp": "2026-08-20 09:15:10",
    "ip_address": "10.0.0.55",
    "status": 500,
    "message": "POST /api/payment - server error",
    "anomaly_score": 0.4,
    "reason": "Server error"
}

answer = explain_log(test_log)

print(answer)