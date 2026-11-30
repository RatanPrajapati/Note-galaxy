def noteConvert(item) -> dict:
    return {
        "id" : item["_id"],
        "title": item["title"],
        "desc": item["desc"],
        "important": item["important"]
    }

def noteConverter(items) -> list :
    return [noteConvert(item) for item in items] 