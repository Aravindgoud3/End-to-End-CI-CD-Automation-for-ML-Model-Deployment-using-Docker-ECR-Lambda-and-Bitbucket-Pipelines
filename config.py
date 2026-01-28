DATA_PATH = "dataset/student_placements.csv"
MODEL_DIR = "models/"

TARGET_COL = "Placement_Status"

CATEGORICAL_COLS = ["Gender", "Degree", "Branch"]

NUMERIC_COLS = [
    "Age", "CGPA", "Internships", "Projects",
    "Coding_Skills", "Communication_Skills",
    "Aptitude_Test_Score", "Soft_Skills_Rating",
    "Certifications", "Backlogs"
]

TEST_SIZE = 0.2
RANDOM_STATE = 42
