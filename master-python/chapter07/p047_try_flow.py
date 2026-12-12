def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("  cannot divide by zero")
        return None
    except TypeError as e:            # keep the message
        print("  bad types:", e)
        return None
    else:
        print("  success")
        return result
    finally:
        print("  finished", a, b)   # even after return

print(safe_divide(10, 4))
print(safe_divide(1, 0))
print(safe_divide("9", 3))
