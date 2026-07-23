from pdf_report import generate_pdf

generate_pdf(
    "sample_report.pdf",
    85,
    72,
    "AI Engineer",
    ["Python", "Pandas", "Machine Learning"],
    ["SQL", "TensorFlow"],
    ["Add SQL projects", "Learn TensorFlow"]
)

print("PDF Generated Successfully!")