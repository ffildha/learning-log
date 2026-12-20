from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

print("Model loaded successfully!")

while True:
    text = input("\nEnter a sentence (or type exit): ").strip()

    if text.lower() == "exit":
        print("Goodbye!")
        break

    if not text:
        print("Please enter a valid sentence.")
        continue

    result = classifier(text, truncation=True)

    label = result[0]["label"]
    score = result[0]["score"]

    print("Sentiment:", label)
    print(f"Confidence: {score * 100:.2f}%")