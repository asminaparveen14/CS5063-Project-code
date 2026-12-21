import os
import pandas as pd

data = pd.read_csv("scores.csv")
os.makedirs("analysis_output", exist_ok=True)

model_condition = data.groupby(["generating_model", "condition"])["llm_judge_total_out_of_12"].mean().reset_index()
model_condition.to_csv("analysis_output/model_condition_averages.csv", index=False)

condition_avg = data.groupby("condition")["llm_judge_total_out_of_12"].mean().reset_index()
condition_avg.to_csv("analysis_output/condition_averages.csv", index=False)

criteria = ["hypothesis", "baselines", "data_metrics",
            "controls_ablations", "statistics", "reproducibility"]

names = []
averages = []
number = 1
for name in criteria:
    column = "llm_judge_q" + str(number) + "_" + name
    names.append(name)
    averages.append(data[column].mean())
    number = number + 1

criterion_avg = pd.DataFrame({"Criterion": names, "Average score": averages})
criterion_avg.to_csv("analysis_output/criterion_averages.csv", index=False)

overlap = data.groupby("condition")["claude_estimated_overlap_percent"].mean().reset_index()
overlap.to_csv("analysis_output/overlap_averages.csv", index=False)

human_rows = data.dropna(subset=["human_total_out_of_12"])
comparison = human_rows[["design_id", "llm_judge_total_out_of_12", "human_total_out_of_12"]]
comparison.to_csv("analysis_output/human_llm_comparison.csv", index=False)

judge_scores = []
human_scores = []

number = 1
for name in criteria:
    judge_column = "llm_judge_q" + str(number) + "_" + name
    human_column = "human_q" + str(number) + "_" + name
    for i in range(len(data)):
        judge_value = data.loc[i, judge_column]
        human_value = data.loc[i, human_column]
        if not pd.isna(human_value):
            judge_scores.append(int(judge_value))
            human_scores.append(int(human_value))
    number = number + 1

total = len(judge_scores)

matches = 0
for i in range(total):
    if judge_scores[i] == human_scores[i]:
        matches = matches + 1

observed = matches / total
expected = 0
for score in [0, 1, 2]:
    judge_share = judge_scores.count(score) / total
    human_share = human_scores.count(score) / total
    expected = expected + judge_share * human_share

kappa = (observed - expected) / (1 - expected)

agreement = pd.DataFrame([{
    "Ratings compared": total,
    "Exact matches": matches,
    "Agreement percentage": observed * 100,
    "Cohen's kappa": kappa
}])
agreement.to_csv("analysis_output/agreement_results.csv", index=False)

print("Analysis finished.")
print("Designs:", len(data))
print("Ratings compared:", total)
print("Exact matches:", matches, "(", round(observed * 100), "% )")
print("Cohen's kappa:", round(kappa, 2))
print("Results saved in the folder: analysis_output")