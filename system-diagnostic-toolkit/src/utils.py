class Colors:
    RED = "\033[91m"
    YELLOW = "\033[93m"
    GREEN = "\033[92m"
    RESET = "\033[0m"

def color_text(text, severity):
    if severity == "HIGH":
        return f"{Colors.RED}{text}{Colors.RESET}"
    elif severity == "MEDIUM":
        return f"{Colors.YELLOW}{text}{Colors.RESET}"
    return f"{Colors.GREEN}{text}{Colors.RESET}"
