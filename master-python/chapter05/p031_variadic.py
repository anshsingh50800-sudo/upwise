def log(level, *messages, sep=" | ", **ctx):
    line = sep.join(messages)
    extra = ", ".join(f"{k}={v}" for k, v in ctx.items())
    print(f"[{level}] {line} ({extra})")

log("INFO", "Server up", "port open", user="admin", pid=42)

def power(base, exp, /, *, verbose=False):
    if verbose:
        print(f"{base}^{exp}")
    return base ** exp

print(power(2, 10, verbose=True))
