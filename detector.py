import pandas as pd

def analyze_logs(df):

    required = ["timestamp", "ip_address", "status", "message"]

    for col in required:
        if col not in df.columns:
            raise ValueError("Missing column: " + col)

    df = df.copy()

    df["ip_address"] = df["ip_address"].fillna("UNKNOWN")
    df["message"] = df["message"].fillna("")

    df["timestamp"] = pd.to_datetime(
        df["timestamp"], errors="coerce"
    )

    df["status"] = pd.to_numeric(
        df["status"], errors="coerce"
    )

    df["ip_frequency"] = df["ip_address"].map(
        df["ip_address"].value_counts()
    )

    suspicious_paths = [
        "/admin",
        "/login",
        "/config",
        "/.env",
        "/phpmyadmin"
    ]

    def check_endpoint(message):
        message = str(message).lower()

        for path in suspicious_paths:
            if path in message:
                return True

        return False

    df["suspicious_endpoint"] = df["message"].apply(
        check_endpoint
    )

    def calculate_score(row):

        score = 0

        if pd.isna(row["timestamp"]):
            score += 0.3

        if pd.isna(row["status"]):
            score += 0.3

        elif row["status"] >= 500:
            score += 0.4

        elif row["status"] >= 400:
            score += 0.2

        if row["suspicious_endpoint"]:
            score += 0.2

        if row["ip_frequency"] >= 5:
            score += 0.2

        return min(score, 1.0)

    df["anomaly_score"] = df.apply(
        calculate_score, axis=1
    )

    df["flagged"] = df["anomaly_score"] >= 0.4

    def get_reason(row):

        reasons = []

        if pd.isna(row["timestamp"]):
            reasons.append("Invalid timestamp")

        if pd.isna(row["status"]):
            reasons.append("Invalid status")

        elif row["status"] >= 500:
            reasons.append("Server error")

        elif row["status"] >= 400:
            reasons.append("HTTP error")

        if row["suspicious_endpoint"]:
            reasons.append("Suspicious endpoint")

        if row["ip_frequency"] >= 5:
            reasons.append("High request frequency")

        if not reasons:
            reasons.append("Normal")

        return ", ".join(reasons)

    df["reason"] = df.apply(
        get_reason, axis=1
    )

    return df


if __name__ == "__main__":

    data = pd.read_csv("sample_logs.csv")

    result = analyze_logs(data)

    print("\nSMART LOG ANALYZER")
    print("=" * 60)

    print(
        result[
            [
                "timestamp",
                "ip_address",
                "status",
                "message",
                "anomaly_score",
                "flagged",
                "reason"
            ]
        ].to_string(index=False)
    )

    print("\nSUMMARY")
    print("=" * 60)

    print("Total Logs:", len(result))
    print("Flagged Logs:", result["flagged"].sum())
    print(
        "Normal Logs:",
        len(result) - result["flagged"].sum()
    )