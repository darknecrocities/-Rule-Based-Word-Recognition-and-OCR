def explain(result):
    return (
        f"Token '{result['token']}' classified as "
        f"{result['class']} because rule(s) "
        f"{result['rules_fired']} fired."
    )
