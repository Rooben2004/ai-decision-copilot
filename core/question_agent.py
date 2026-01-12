class QuestionAgent:
    def generate_questions(self, ambiguities):
        questions = []

        for item in ambiguities:
            col = item["column"]
            reason = item["reason"]

            if "Missing values" in reason:
                questions.append(
                    f"The column '{col}' has missing values. "
                    f"How should these be handled (ignore, fill with average, treat as risk)?"
                )

            elif "High variability" in reason:
                questions.append(
                    f"The numeric column '{col}' varies widely. "
                    f"Is this a controllable factor or an outcome metric?"
                )

            elif "High-cardinality" in reason:
                questions.append(
                    f"The column '{col}' has many unique values. "
                    f"Is this an identifier or a decision-related category?"
                )

        return questions
