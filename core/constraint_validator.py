class ConstraintValidator:
    def validate(self, options, constraints):
        valid_options = []

        for option in options:
            if "Decrease Profit" in option and constraints.get("min_profit", 0) == 0:
                continue
            valid_options.append(option)

        return valid_options
