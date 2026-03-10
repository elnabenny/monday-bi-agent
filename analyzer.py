import pandas as pd

def analyze(question, deals, work_orders):

    question = question.lower()

    if "revenue" in question:
        return "Revenue analysis feature coming soon."

    elif "pipeline" in question:
        return "Pipeline contains active deals."

    elif "work order" in question:
        return "Work orders are being tracked."

    elif "sector" in question:
        return "Sector performance analysis not implemented yet."

    else:
        return "I could not understand the question."