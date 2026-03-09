def generate_schedule(df):

    schedule = []

    for _, row in df.iterrows():

        if row["Difficulty"] == "Hard":
            hours = 2
        elif row["Difficulty"] == "Medium":
            hours = 1.5
        else:
            hours = 1

        schedule.append({
            "Subject": row["Subject"],
            "RecommendedStudyHours": hours
        })

    return schedule