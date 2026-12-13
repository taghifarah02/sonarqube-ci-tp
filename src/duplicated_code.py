
def summarize_sales(sales):
    result = {}
    result["count"] = len(sales)
    result["total"] = sum(sales)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(sales) if sales else 0
    result["maximum"] = max(sales) if sales else 0
    result["positive"] = len([x for x in sales if x > 0])
    result["negative"] = len([x for x in sales if x < 0])
    result["zero"] = len([x for x in sales if x == 0])
    result["values"] = sorted(sales)
    result["description"] = "Sales summary"
    result["status"] = "completed"
    result["has_data"] = len(sales) > 0
    result["total_positive"] = sum(x for x in sales if x > 0)
    result["total_negative"] = sum(x for x in sales if x < 0)
    return result


def summarize_purchases(purchases):
    result = {}
    result["count"] = len(purchases)
    result["total"] = sum(purchases)
    result["average"] = result["total"] / max(1, len(purchases))
    result["minimum"] = min(purchases) if purchases else 0
    result["maximum"] = max(purchases) if purchases else 0
    result["positive"] = len([x for x in purchases if x > 0])
    result["negative"] = len([x for x in purchases if x < 0])
    result["zero"] = len([x for x in purchases if x == 0])
    result["values"] = sorted(purchases)
    result["description"] = "Purchases summary"
    result["status"] = "completed"
    result["has_data"] = len(purchases) > 0
    result["total_positive"] = sum(x for x in purchases if x > 0)
    result["total_negative"] = sum(x for x in purchases if x < 0)
    return result
