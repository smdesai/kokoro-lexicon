# Kokoro Lexicon Cache Generator

The Python script `generate-lexicon-cache.py` generates `us_lexicon_cache.json` from updated `us_gold.json` and `us_silver.json` files for [Kokoro](https://github.com/hexgrad/kokoro).

It uses `vocab_index.json` from [FluidInference/kokoro-82m-coreml](https://huggingface.co/FluidInference/kokoro-82m-coreml/tree/main) on Hugging Face.

The generated `us_lexicon_cache.json` file also resides in that same repository: [FluidInference/kokoro-82m-coreml](https://huggingface.co/FluidInference/kokoro-82m-coreml/tree/main).
