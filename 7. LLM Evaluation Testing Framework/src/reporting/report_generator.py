class ReportGenerator:
    def generate(self, results, format="html"):
        print(f"Generating {format} report...")
        return f"./reports/{format}/report.{format}"
