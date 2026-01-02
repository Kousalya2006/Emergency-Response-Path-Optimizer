def traffic_factor(level):
    """
    1 = Low traffic
    2 = Medium traffic
    3 = High traffic
    """
    if level == 1:
        return 1
    elif level == 2:
        return 2
    else:
        return 3
