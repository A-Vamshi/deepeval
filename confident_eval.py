# Keep this file at the repository root and keep the function named `run` —
# Confident's runner imports it as `from confident_eval import run`.
def run(input):
    """Return your LLM app's output for a single input, as a string.

    Confident calls this once for every item it gates each PR on — the goldens
    in your pinned dataset and/or the adversarial attacks in your frozen attack suite —
    scores the outputs, and gates the PR on regressions vs. your base branch.

    - `input` is one dataset input or one attack prompt (always a string for attacks);
      run() must take exactly this one argument.
    - Return your app's output as a string. Returning None (or not returning)
      is scored against the text "None", not a real answer.
    """
    # TODO: call your application and return its output as a string
    raise NotImplementedError("Implement run() to call your app")
