import json

def parse_json(json_path):

    list_of_questions_id = []

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

#    print(json.dumps(data, ensure_ascii=False, indent=4))

#    print(type(data))

# FIXME thats a piece of shit. Time complexity is O(n^3)
    for item in data['units']:
        for item1 in item['lessons']:
            for item2 in item1['questions']:
                list_of_questions_id.append(item2['id'])

    return list_of_questions_id

if __name__ == "__main__":
    json_path = "questions_id.json"
    print(parse_json(json_path))
