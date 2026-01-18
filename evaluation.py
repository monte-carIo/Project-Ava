import json
results_json = json.load(open("outputs/query_CA_videomme_qwenvl_601-748.json"))
acc = []
time_taken = []
for result in results_json:
    if result["answer"] == result["response"]:
        acc.append(1)
    else:
        acc.append(0)
    if result.get("time_processed", 0) > 0:
        time_taken.append(result["time_processed"])
print("Number of correct answers: ", sum(acc))
print(f"Accuracy: {sum(acc) / len(acc)}")
print("Length of results: ", len(results_json))
print("Time: ", sum(time_taken)/len(time_taken))
