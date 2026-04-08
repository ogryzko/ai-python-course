def calculate_roi(investment: float, revenue: float) -> float:
    if investment == 0:
        raise ValueError("Investment must be greater than 0.")
    return ((revenue - investment) / investment) * 100


if __name__ == "__main__":
    investment = 1000
    revenue = 1300
    roi = calculate_roi(investment, revenue)
    print(f"ROI: {roi:.2f}%")
