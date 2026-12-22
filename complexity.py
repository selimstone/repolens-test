def analyze_complexity(value, mode, enabled, retry):
    if value > 10:
        if mode == "fast":
            if enabled:
                if retry:
                    return "fast retry"
                else:
                    return "fast"
            elif value > 50:
                return "large"
            else:
                return "normal"
        elif mode == "safe":
            if enabled and retry:
                return "safe retry"
            elif value < 20 or not enabled:
                return "safe"
            else:
                return "fallback"
        else:
            return "unknown"
    elif value < 0:
        if retry:
            return "negative retry"
        else:
            return "negative"
    else:
        return "default"
