from ai_explainer import explain_log

test_log = """
ERROR: Database connection failed
ERROR: Connection refused on port 5432
"""

answer = explain_log(test_log)

print("\n--- AI EXPLANATION ---")
print(answer)