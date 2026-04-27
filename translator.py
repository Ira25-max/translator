from transformers import MarianMTModel, MarianTokenizer
import torch

models = {}
tokenizers = {}

language_models = {
    "fr": "Helsinki-NLP/opus-mt-en-fr",
    "es": "Helsinki-NLP/opus-mt-en-es",
    "de": "Helsinki-NLP/opus-mt-en-de",
    "hi": "Helsinki-NLP/opus-mt-en-hi",
    "ja": "Helsinki-NLP/opus-mt-en-jap"
}

for lang, model_name in language_models.items():
    tokenizers[lang] = MarianTokenizer.from_pretrained(model_name)
    models[lang] = MarianMTModel.from_pretrained(model_name)


def translate_text(text, lang):
    tokenizer = tokenizers[lang]
    model = models[lang]

    inputs = tokenizer(text, return_tensors="pt")

    with torch.no_grad():
        outputs = model.generate(**inputs)

    return tokenizer.decode(outputs[0], skip_special_tokens=True)