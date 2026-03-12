import json

def load_questions():

    with open("questions.json","r") as file:
        data = json.load(file)

    return data["questions"]


def save_result(result):

    try:
        with open("results.json","r") as file:
            data = json.load(file)
    except:
        data = []

    data.append(result)

    with open("results.json","w") as file:
        json.dump(data,file,indent=4)