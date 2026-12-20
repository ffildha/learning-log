# Sentiment Analysis using DistilBERT

A Python command-line application that analyses English text and classifies its sentiment as positive or negative using a pretrained Hugging Face model.

## Features

- Positive and negative sentiment classification
- Confidence score as a percentage
- Interactive user input
- Multiple predictions without reloading the model
- Empty input validation
- Local model inference without a paid API

## Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- DistilBERT

## Installation

```bash
python -m pip install -r requirements.txt
```

## Usage

```bash
python sentiment_analyzer.py
```

## Example Output

```text
Enter a sentence: The movie was not bad at all.
Sentiment: POSITIVE
Confidence: 99.80%
```

## Model

[DistilBERT fine-tuned on SST-2](https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english)

## Limitations

- Supports English text.
- Classifies text as either positive or negative.
- Does not have a separate neutral sentiment class.
- Predictions may be inaccurate for sarcasm and mixed sentiments.

## Learning Outcomes

- Using pretrained AI models
- Working with Hugging Face pipelines
- Extracting data from lists and dictionaries
- Implementing loops and input validation
- Running AI models locally
