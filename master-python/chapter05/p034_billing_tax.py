GST_RATE = 0.18

def add_gst(amount: float) -> float:
    return round(amount * (1 + GST_RATE), 2)

if __name__ == "__main__":          # only when run directly
    print("self-test:", add_gst(100))
