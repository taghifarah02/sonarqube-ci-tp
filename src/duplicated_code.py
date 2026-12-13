
def summarize_sales(sales):
    result = {}
    result["count"] = len(sales)
    result["total"] = sum(sales)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(sales) if sales else 0
    result["maximum"] = max(sales) if sales else 0
    result["positive"] = sum(1 for x in sales if x > 0)
    result["negative"] = sum(1 for x in sales if x < 0)
    result["zero"] = sum(1 for x in sales if x == 0)
    result["double_total"] = result["total"] * 2
    result["half_total"] = result["total"] / 2
    result["has_data"] = len(sales) > 0
    result["average_positive"] = (
        sum(x for x in sales if x > 0) /
        max(1, sum(1 for x in sales if x > 0))
    )
    return result


def summarize_purchases(purchases):
    result = {}
    result["count"] = len(purchases)
    result["total"] = sum(purchases)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(purchases) if purchases else 0
    result["maximum"] = max(purchases) if purchases else 0
    result["positive"] = sum(1 for x in purchases if x > 0)
    result["negative"] = sum(1 for x in purchases if x < 0)
    result["zero"] = sum(1 for x in purchases if x == 0)
    result["double_total"] = result["total"] * 2
    result["half_total"] = result["total"] / 2
    result["has_data"] = len(purchases) > 0
    result["average_positive"] = (
        sum(x for x in purchases if x > 0) /
        max(1, sum(1 for x in purchases if x > 0))
    )
    return result
