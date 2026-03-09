import matplotlib.pyplot as plt

def generate_schedule():
    print("Generating study schedule...")

def plot_score(df):

    subjects = df["Subject"]
    score = df["Currentscore"]

    plt.figure()

    plt.bar(subjects, score)
    plt.title("Student Performance by Subject")

    plt.xlabel("Subjects")
    plt.ylabel("Score")

    plt.show()