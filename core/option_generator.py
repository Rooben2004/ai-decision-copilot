class OptionGenerator:
    def generate(self, schema):
        options = []

        for factor in schema.factors:
            options.append(f"Increase {factor}")
            options.append(f"Decrease {factor}")

        schema.options = options
        return schema
